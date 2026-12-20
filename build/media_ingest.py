"""Brings the Higgsfield results into the site (v2.0).

Reads build/higgsfield_jobs.json. For every job marked "pick": true it downloads the
result URL, converts it for the web and saves it where "use" says. Then it measures the
mannequin photos to place the shop's zoom boxes (build/shop_photo.json) and rebuilds
the pages. Run from the repository folder:

    python build/media_ingest.py

Needs ffmpeg and Pillow. A job with no "url" yet is skipped.
"""
import json
import os
import subprocess
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TMP = os.path.join(ROOT, 'build', '.downloads')

# output size and quality per destination
VIDEO = {
    'assets/video/intro.mp4': dict(w=1920, crf=24),
    'assets/video/pass.mp4': dict(w=1920, crf=26),
    'assets/video/winter.mp4': dict(w=1600, crf=25),
    'assets/video/mist.mp4': dict(w=1280, crf=28),
    'assets/video/turn-f.mp4': dict(w=900, crf=24),
    'assets/video/turn-m.mp4': dict(w=900, crf=24),
    'assets/video/hero-story.mp4': dict(w=1600, crf=25),
    'assets/video/hero-backpack.mp4': dict(w=1600, crf=25),
    # crop = (scale, left, top): zoom in so the shop's lake lines up with the last frame of pass.mp4
    'assets/video/shop-bg.mp4': dict(w=1280, crf=28, crop=(1.06, 0.0295, 0.0314)),
}
POSTER = {
    'assets/video/intro.mp4': 'assets/img/intro-poster.jpg',
    'assets/video/winter.mp4': 'assets/img/winter-poster.jpg',
}


def fetch(url, name):
    os.makedirs(TMP, exist_ok=True)
    path = os.path.join(TMP, name)
    if not os.path.exists(path):
        urllib.request.urlretrieve(url, path)
    return path


# loops get their end crossfaded into their start (seconds), so the repeat has no jump
LOOP = {
    'assets/video/intro.mp4': 1.6,
    'assets/video/winter.mp4': 1.2,
    'assets/video/hero-story.mp4': 1.2,
    'assets/video/hero-backpack.mp4': 1.2,
    'assets/video/shop-bg.mp4': 1.2,
}


def duration(src):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def video_filter(use, src):
    cfg = VIDEO[use]
    scale = f"scale='min({cfg['w']},iw)':-2"
    if 'crop' in cfg:
        z, x, y = cfg['crop']
        scale = f"crop=iw/{z}:ih/{z}:iw*{x}:ih*{y}," + scale
    if use not in LOOP:
        return ['-vf', scale]
    f, d = LOOP[use], duration(src)
    # tail [d-f, d] fades into head [0, f]; then the middle [f, d-f]. Output ends where the tail began.
    g = (f"[0:v]{scale},format=yuv420p,split=3[a][b][c];"
         f"[a]trim=0:{f},setpts=PTS-STARTPTS[head];"
         f"[b]trim={d - f}:{d},setpts=PTS-STARTPTS[tail];"
         f"[c]trim={f}:{d - f},setpts=PTS-STARTPTS[mid];"
         f"[tail][head]blend=all_expr='A*(1-T/{f})+B*(T/{f})',format=yuv420p[x];"
         f"[x][mid]concat=n=2:v=1[v]")
    return ['-filter_complex', g, '-map', '[v]']


def video(src, use):
    cfg = VIDEO[use]
    out = os.path.join(ROOT, use)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-an', *video_filter(use, src),
                    '-c:v', 'libx264', '-preset', 'slow', '-crf', str(cfg['crf']), '-pix_fmt', 'yuv420p',
                    '-movflags', '+faststart', out], check=True)
    if use in POSTER:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out, '-frames:v', '1', '-q:v', '3',
                        os.path.join(ROOT, POSTER[use])], check=True)


def image(src, use):
    from PIL import Image
    im = Image.open(src).convert('RGB')
    w = 1200
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(os.path.join(ROOT, use), quality=84, progressive=True)


def figure_box(path):
    """Bounding box of the mannequin: pixels that differ from the background corners."""
    from PIL import Image, ImageChops, ImageFilter
    im = Image.open(path).convert('RGB')
    bg = Image.new('RGB', im.size, im.getpixel((8, 8)))
    diff = ImageChops.difference(im, bg).convert('L').filter(ImageFilter.MedianFilter(5))
    mask = diff.point(lambda v: 255 if v > 28 else 0)
    return im.size, mask.getbbox()


def shop_boxes():
    """Zoom boxes from body proportions of the measured figure. Fine-tune by eye in shop_photo.json."""
    out = {}
    for g in 'fm':
        path = os.path.join(ROOT, f'assets/img/mannequin-{g}-front.jpg')
        if not os.path.exists(path):
            return None
        (W, H), (x0, y0, x1, y1) = figure_box(path)
        fh, fw, cx = y1 - y0, x1 - x0, (x0 + x1) / 2

        def box(top, bottom, width):
            bw = fw * width
            return [round(cx - bw / 2), round(y0 + fh * top), round(bw), round(fh * (bottom - top))]
        out[g] = {'size': [W, H], 'boxes': {
            'bala': box(0.00, 0.14, 0.30),
            'jacket': box(0.12, 0.50, 0.80),
            'gloves': box(0.44, 0.56, 1.00),
            'pants': box(0.46, 0.88, 0.50),
            'boots': box(0.86, 0.97, 0.50),
            'pack': box(0.13, 0.45, 0.62),
        }}
    return out


def main():
    jobs = json.load(open(os.path.join(ROOT, 'build', 'higgsfield_jobs.json'), encoding='utf-8'))['jobs']
    for j in jobs:
        if not j.get('pick') or not j.get('url'):
            continue
        ext = os.path.splitext(j['url'].split('?')[0])[1]
        src = fetch(j['url'], j['job'] + ext)
        print('->', j['use'])
        (video if j['kind'] == 'video' else image)(src, j['use'])
    boxes = shop_boxes()
    if boxes:
        dst = os.path.join(ROOT, 'build', 'shop_photo.json')
        old = json.load(open(dst, encoding='utf-8')) if os.path.exists(dst) else {}
        if not old.get('tuned'):  # keep boxes someone already adjusted by eye
            json.dump(boxes, open(dst, 'w', encoding='utf-8'), indent=1)
    subprocess.run([sys.executable, os.path.join(ROOT, 'build', 'site_gen.py')], check=True)


if __name__ == '__main__':
    main()
