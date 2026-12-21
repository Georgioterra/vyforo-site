"""Masks for the shop's outline highlight.

One mask per piece and view: assets/img/masks/{f,m}-{front,back}-{piece}.png, half the photo size,
white with alpha = the piece. Made from the mannequin photos by:
  1. a silhouette from rembg's isnet-general-use model (pip install rembg onnxruntime);
  2. the orange of the jacket by colour; the pack, balaclava and pants from that silhouette inside
     hand-placed regions (build/shop_masks.json), refined with GrabCut; the stand's pole removed;
  3. the boots and gloves traced by hand as polygons (too close in tone to what is behind them),
     plus small hand corrections ("fix" in the json) for buckles, strap ends and the pole.
Run: python build/shop_masks.py   (re-check the overlays in build/_mask_check/ after any photo change)
"""
import cv2, numpy as np, json, sys
from scipy import ndimage as ndi
import os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')+'/'
TMP=R+'build/_mask_check/'
def fill(m): return ndi.binary_fill_holes(m)
def close(m,k): return cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)))>0
def opn(m,k,kh=None): 
    K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,kh or k)); return cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,K)>0
def dil(m,k): return cv2.dilate(m.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)))>0
def keep(m,n=1,minsize=0):
    lab,c=ndi.label(m)
    if c==0: return m
    s=ndi.sum(m,lab,range(1,c+1)); idx=np.argsort(s)[::-1][:n]
    return np.isin(lab,[i+1 for i in idx if s[i]>=minsize])
def poly(shape,pts):
    m=np.zeros(shape,np.uint8); cv2.fillPoly(m,[np.array(pts,np.int32)],1); return m>0
def photo(n):
    # all coordinates in shop_masks.json are in this 1200 px wide space
    from PIL import Image
    return Image.open(R+'assets/img/mannequin-%s.webp'%n).convert('RGB').resize((1200,1604),Image.LANCZOS)
def silhouette(n):
    f=TMP+'sil-%s.png'%n
    if not os.path.exists(f):
        from rembg import remove, new_session
        from PIL import Image
        os.makedirs(TMP,exist_ok=True)
        remove(photo(n),session=new_session('isnet-general-use'),only_mask=True).save(f)
    return cv2.imread(f,0)
def grab(bgr,prob,sure_fg,sure_bg,it=4):
    M=np.full(bgr.shape[:2],cv2.GC_BGD,np.uint8)
    M[prob]=cv2.GC_PR_FGD; M[sure_fg]=cv2.GC_FGD; M[sure_bg&~sure_fg]=cv2.GC_BGD
    b=np.zeros((1,65)); f=np.zeros((1,65))
    cv2.grabCut(bgr,M,None,b,f,it,cv2.GC_INIT_WITH_MASK)
    return (M==cv2.GC_FGD)|(M==cv2.GC_PR_FGD)

P=json.load(open(R+'build/shop_masks.json'))
def run(n):
    p=P[n]; front=n.endswith('front')
    bgr=np.asarray(photo(n))[...,::-1].copy(); H,W=bgr.shape[:2]
    hsv=cv2.cvtColor(bgr,cv2.COLOR_BGR2HSV).astype(int); L=cv2.cvtColor(bgr,cv2.COLOR_BGR2GRAY).astype(int)
    sil=silhouette(n)>110
    Y,X=np.mgrid[0:H,0:W]
    hue,sat,val=hsv[...,0],hsv[...,1],hsv[...,2]
    orange=(sat>70)&((hue<24)|(hue>168))&(val>35)&sil
    orange=keep(close(orange,7),3,3000)&sil
    orange=fill(orange)&sil if not front else orange
    gray=sil&~orange
    # head / balaclava
    head=poly((H,W),p['head'])&gray
    face=np.zeros((H,W),bool)
    if front:
        cx,cy,ax,ay=p['face']; face=((X-cx)/ax)**2+((Y-cy)/ay)**2<=1
    bala=head&~face
    # pack
    if front:
        pk=gray&poly((H,W),p['pack'])&~head&(sat<75)
        pk=opn(pk,5); pk=keep(pk,6,400)
        pk=close(pk,9)&sil&~orange
    else:
        pk=gray&poly((H,W),p['pack'])&~head
        pk=fill(close(keep(pk,1),15))&sil
        pk=grab(bgr,dil(pk,9)&sil,opn(pk,25)&~dil(~pk,15),~dil(pk,21)|orange)&sil&~head
        pk=keep(fill(close(pk,7)),1)
    pk&=~orange|(poly((H,W),p['pack'])&~dil(~pk,3))  # orange zip pulls on the pack stay
    # jacket = orange plus enclosed dark folds, minus pack
    torso=fill(close(orange|pk,21))&sil&(Y<p['hem']+40)
    jacket=(orange|(torso&~pk&~bala&~face&(Y<p['hem'])))&~pk
    jacket=keep(opn(jacket,3),3,2000)
    # gloves
    gl=np.zeros((H,W),bool)
    for side in p['gloves']: gl|=poly((H,W),side)
    gl=(cv2.GaussianBlur(gl.astype(np.float32),(0,0),1.2)>0.5)&~orange
    # boots
    BP=np.zeros((H,W),bool)
    for q in p['boot_polys']: BP|=poly((H,W),q)
    bt=cv2.GaussianBlur(BP.astype(np.float32),(0,0),1.5)>0.5
    # pants
    pole=poly((H,W),p['pole']) if p.get('pole') else np.zeros((H,W),bool)
    pa=gray&(Y>p['hem']-60)&~jacket&~pk&~gl&~bt&~dil(bt,3)&(Y<max(q[0][1] for q in p['boot_polys'])+6)
    pa&=~pole
    pa=opn(pa,9)
    pa=keep(close(pa,5),1)&~pole&sil
    pa&=~bt
    out={'bala':bala,'jacket':jacket,'gloves':gl,'pants':pa,'boots':bt,'pack':pk}
    # small hand corrections (build/shop_masks.json -> fix): buckles and strap ends added, stand's pole cut
    for k,f in p.get('fix',{}).items():
        for q in f.get('add',[]):
            a=poly((H,W),q)
            if k=='pack': out['jacket']=out['jacket']&~a
            out[k]=out[k]|a
        for q in f.get('cut',[]): out[k]=out[k]&~poly((H,W),q)
        for q in f.get('cut_orange',[]):
            c=poly((H,W),q)&(sat>70)&((hue<24)|(hue>168))
            out[k]=out[k]&~c; out['jacket']=out['jacket']|c
    return bgr,out
if __name__=='__main__':
    from PIL import Image
    os.makedirs(TMP,exist_ok=True); D=R+'assets/img/masks/'; os.makedirs(D,exist_ok=True)
    cols={'bala':(255,60,200),'jacket':(255,200,0),'gloves':(0,255,255),'pants':(60,120,255),'boots':(0,255,80),'pack':(255,60,60)}
    for n in sys.argv[1:] or ['f-front','m-front','f-back','m-back']:
        bgr,out=run(n)
        o=(bgr[...,::-1]*0.45).astype(float)
        for k,mk in out.items():
            o[mk]=o[mk]*0.35+np.array(cols[k])*0.65
            h=cv2.resize(cv2.GaussianBlur(mk.astype(np.float32),(0,0),0.8),(bgr.shape[1]//2,bgr.shape[0]//2),interpolation=cv2.INTER_AREA)
            h=(np.clip(h,0,1)*255).round().astype(np.uint8); h[h<8]=0; h[h>247]=255
            Image.merge('LA',(Image.fromarray(h),Image.fromarray(h))).save(D+f'{n}-{k}.png',optimize=True)
        cv2.imwrite(TMP+f'overlay-{n}.jpg',o[...,::-1].astype(np.uint8))
        print(n,'masks written')
