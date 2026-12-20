"""Builds every page of the VYFORO site in English (root) and Romanian (ro/).

All the text of the site lives in the T dictionary below, English first,
then Romanian. Change a text there, then run from the repository folder:

    python build/site_gen.py

and every HTML page is written again. Images live in assets/img/.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shop_fig import figure  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '')
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&amp;family=DM+Sans:wght@400;500;700&amp;display=swap">'

T = {
 'en': dict(
  nav=[('shop.html', 'Shop'), ('story.html', 'Story'), ('journal.html', 'Journal'), ('contact.html', 'Contact')],
  join_cta='Join the launch', menu='Menu', home_alt='VYFORO home', switch='RO', switch_label='Română', switch_lang='ro',
  foot_fine='Born in the Romanian mountains',
  tba='To be announced', specs=('Volume', 'Weight', 'Material', 'Price'),
  planned=['Rain and wind jackets', 'Trekking pants', 'Boots: low, mid and high', 'Trekking poles', 'Balaclava', 'Thermo socks'],
  quote=('Nothing to stop me, just nature and life itself pushing me further or breaking me down. One thing is certain: I always keep in motion.', 'Founder, VYFORO'),
  email_ph='Your email', email_label='Email address', notes_soon='Field notes coming soon', photo_soon='Product photo to come', photos_soon='Product photos to come',
  cards=[('journal-cairn-dusk.jpg', 'A small stack of stones on a rock in a mountain lake at dusk', 'Dusk at the lake'),
         ('journal-autumn-lake.jpg', 'Clear water over flat stones below a dark peak, with golden grass and morning sun', 'Autumn morning'),
         ('journal-first-snow.jpg', 'A forest road under fresh snow between tall snow-laden firs, opening to a pale sky', 'First snow'),
         ('journal-ridge-tower.jpg', 'A rock tower on a lichen-covered ridge under big clouds', 'The rock tower'),
         ('journal-stream.jpg', 'A mountain stream falling into a clear pool between granite boulders', 'Cold water'),
         ('journal-meadow.jpg', 'Low sun on an alpine meadow and boulders, a valley opening under heavy clouds', 'Evening light'),
         ('journal-fog-shore.jpg', 'Fog swallowing a rocky lake shore and a slope of dwarf pines', 'Into the fog'),
         ('journal-dusk-lake.jpg', 'Rippled water and dark peaks against a pale evening sky', 'Last light on the water'),
         ('journal-blue-sky.jpg', 'Dwarf pines and a grey peak under a blue sky with white clouds', 'Clear after the storm'),
         ('journal-herd.jpg', 'A flock of sheep grazing on a mountain slope under rays of light', 'The herd'),
         ('journal-camp.jpg', 'Tents beside a mountain lake under heavy clouds', 'Camp by the lake'),
         ('journal-ridge.jpg', 'View from a summit over a small mountain lake and ridges', 'Above the lake'),
         ('journal-sunset-camp.jpg', 'Tents by a mountain lake under dark clouds at sunset', 'Last light over camp'),
         ('journal-summit.jpg', 'A mountain cirque lit by the sun under storm clouds', 'Light on the cirque'),
         ('journal-still-water.jpg', 'A calm mountain lake reflecting clouds and a granite dome', 'Still water'),
         ('journal-lake-camp.jpg', 'A blue mountain lake with tents on its shore', 'The lake below the ridge'),
         ('journal-pines.jpg', 'Dwarf pines on a slope with a valley and peaks behind', 'Through the pines'),
         ('journal-above.jpg', 'A wide view over ridges and lakes from a summit under low clouds', 'Above the valley')],
  # home
  home_title='VYFORO · Beyond the elements', home_desc='VYFORO is an outdoor gear brand born in the Romanian mountains. The first product, a 20-liter backpack, is in development.',
  kicker='Born in the Romanian mountains', h1_hidden='VYFORO, beyond the elements', enter='Enter the shop', read_story='Read the story', cue='Scroll for the idea',
  idea='The idea', idea_h='The elements are the weather. And the limits inside you.',
  idea_p='Blizzard, wind and ice are the first elements. Doubt and the comfort zone are the second. VYFORO is for the people who go beyond both, and keep moving.',
  principles=[('Practical first', 'Gear that works on a real trail comes before any look.'), ('Strong and independent', 'Built to stand on its own in bad weather, like the people who wear it.'), ('Good looking', 'Minimal, modern lines. Nothing added for show.')],
  pano_alt='Black and white view over mountain ridges and lakes under a low cloud ceiling', pano_label='Beyond the elements',
  range='The range', range_h='One pack first. The rest follows.', tag_first='First product · In development', pack_name='The 20-liter backpack',
  pack_p='A medium-sized, practical pack with plenty of space. Materials, weight and price will be shared before launch.', see_pack='See the backpack', planned_h='Planned next',
  story='The story', story_h='From the ridge to the brand.', story_teaser='It started on the trails of the Romanian mountains: Retezat, Moldoveanu and others. I wanted to build a concept around hiking. I never asked for anything and made everything myself.', full_story='Read the full story',
  journal='Journal', journal_h='Field notes from the mountain.', open_journal='Open the journal',
  winter='Winter', winter_h='When the trail turns white.',
  winter_p='The same mountains, a harder season. Wind on the ridge, deep snow and short days. The VYFORO range is made for this too: ski touring, snowboarding and winter hikes are part of the plan from the start.',
  winter_alts=('A snow-covered plateau with fir trees under a high blue sky', 'A snow-laden fir in the foreground, the winter sun over a forested valley', 'A sea of clouds lit orange by the setting sun, above a snowy slope'),
  winter_video='Hikers climbing a white ridge in single file, footprints in the snow',
  join_h='Follow the launch.', join_p='Be the first to know when the first backpack is ready.', join_btn='Join the launch list',
  # backpack
  bp_title='The 20-liter backpack · VYFORO', bp_desc='The first VYFORO product: a practical, medium-sized 20-liter hiking backpack. In development.',
  bp_alt='A mountain cirque lit by the sun under storm clouds', bp_lead='Practical, plenty of space, medium-sized. Built for a full day on the ridge.',
  bp_h='Made to keep moving', bp_p='The first VYFORO pack is still being designed. It will be practical first: enough room for a day in the mountains, in a medium size that stays close to the body.',
  bp_fine='Specifications and price will be published once the manufacturer is confirmed.', notify_h='Get notified at launch.', notify_p='One email when the backpack is ready. No newsletter spam.', notify_btn='Notify me', rest_h='The rest of the range.',
  hiker_alt='A hiker with a dark daypack among granite boulders and dwarf pines, a sunlit peak ahead', hiker_cap='A day on the ridge: the kind of day the pack is made for.',
  # story
  st_title='Story · VYFORO', st_desc='How VYFORO started on the trails of Retezat and Moldoveanu, and what "beyond the elements" means.',
  st_alt='A stack of flat stones on the shore of a mountain lake in fog',
  st_p=['VYFORO started on the trails of the Romanian mountains: Retezat, Moldoveanu and others. Hiking there gave me the idea to build a concept around the mountains, and the name came with it.',
        'To me, VYFORO sounds like blizzards and storms. It feels strong, hard and imposing. That is the feeling the brand is built on.'],
  founder_alt='The founder on a muddy trail in fog, in an orange jacket and face mask, with a mountain hut behind', founder_cap='On the trail, in the fog.',
  st_h2a='Beyond the elements',
  st_p2=['The first elements are the weather: wind, rain, snow and ice. The second are inside you: doubt, habit and the comfort zone. VYFORO is for people who go beyond both.',
         'It is for people who live connected to technology and still need nature. People who disconnect to reconnect, and who choose the harder way up on purpose.'],
  pano2_alt='A wide view over ridges and lakes from a summit under low clouds', st_h2b='Made by hand, step by step',
  st_p3='I never asked for anything and made everything myself. VYFORO is the same: one person, one idea, a long way up. The first product is a 20-liter backpack. The rest of the range will follow one piece at a time.',
  follow='Follow the launch',
  # journal
  jr_title='Journal · VYFORO', jr_desc='Field notes and photos from the Romanian mountains.', jr_lead='Photos from the trail. The stories behind them are coming soon.',
  # contact
  ct_title='Contact · VYFORO', ct_desc='Write to VYFORO.', contact='Contact', ct_h='Write to us.', f_name='Name', f_email='Email', f_msg='Message', send='Send message',
  ct_lead='Questions about the brand, the first backpack or working together. We read every message.', ct_soon='Email address and social links coming soon.',
  # shop
  sh_title='Shop · VYFORO', sh_desc='Explore the VYFORO kit on the mannequin: jacket, pants, boots, gloves, balaclava and the 20-liter backpack.',
  sh_eyebrow='The kit', sh_h='Explore the gear.', women='Women', men='Men', mannequin='Mannequin', category='Category',
  cats=[('', 'Full kit'), ('jacket', 'Jacket'), ('pants', 'Pants'), ('boots', 'Boots'), ('gloves', 'Gloves'), ('bala', 'Balaclava'), ('pack', 'Backpack')],
  sh_note='Concept preview. The mannequins and gear are placeholders until the real products are photographed.',
  sh_status='Collection', sh_name='The full kit', sh_text='Pick a piece to look closer. Switch between the women’s and men’s mannequin at any time.',
  # 404
  nf_title='Page not found · VYFORO', nf_h='Off the trail.', nf_p='This page does not exist.', nf_btn='Back to the start',
 ),
 'ro': dict(
  nav=[('shop.html', 'Magazin'), ('story.html', 'Povestea'), ('journal.html', 'Jurnal'), ('contact.html', 'Contact')],
  join_cta='Fii la lansare', menu='Meniu', home_alt='VYFORO, prima pagină', switch='EN', switch_label='English', switch_lang='en',
  foot_fine='Născut în munții României',
  tba='În curând', specs=('Volum', 'Greutate', 'Material', 'Preț'),
  planned=['Geci de ploaie și vânt', 'Pantaloni de trekking', 'Bocanci: joși, medii și înalți', 'Bețe de trekking', 'Cagulă', 'Șosete termice'],
  quote=('Nimic nu mă oprește, doar natura și viața însăși, care mă împing mai departe sau mă doboară. Un lucru e sigur: rămân mereu în mișcare.', 'Fondator, VYFORO'),
  email_ph='Emailul tău', email_label='Adresa de email', notes_soon='Notițele de pe traseu vin în curând', photo_soon='Fotografia produsului vine în curând', photos_soon='Fotografiile produsului vin în curând',
  cards=[('journal-cairn-dusk.jpg', 'Un mic turn de pietre pe o stâncă într-un lac de munte, la apus', 'Apus la lac'),
         ('journal-autumn-lake.jpg', 'Apă limpede peste pietre plate, sub un vârf întunecat, cu iarbă aurie și soare de dimineață', 'Dimineață de toamnă'),
         ('journal-first-snow.jpg', 'Un drum de pădure sub zăpadă proaspătă, între brazi înalți încărcați de zăpadă, deschis spre un cer palid', 'Prima zăpadă'),
         ('journal-ridge-tower.jpg', 'Un turn de stâncă pe o creastă acoperită de licheni, sub nori mari', 'Turnul de stâncă'),
         ('journal-stream.jpg', 'Un pârâu de munte care cade într-un ochi de apă limpede, printre bolovani de granit', 'Apă rece'),
         ('journal-meadow.jpg', 'Soare jos pe o pajiște alpină cu bolovani, o vale care se deschide sub nori grei', 'Lumină de seară'),
         ('journal-fog-shore.jpg', 'Ceața acoperă un mal stâncos de lac și o pantă cu jnepeni', 'În ceață'),
         ('journal-dusk-lake.jpg', 'Apă încrețită și vârfuri întunecate pe un cer palid de seară', 'Ultima lumină pe apă'),
         ('journal-blue-sky.jpg', 'Jnepeni și un vârf gri sub cer albastru cu nori albi', 'Senin după furtună'),
         ('journal-herd.jpg', 'O turmă de oi pe o pantă de munte, sub raze de lumină', 'Turma'),
         ('journal-camp.jpg', 'Corturi lângă un lac de munte, sub nori grei', 'Tabăra de lângă lac'),
         ('journal-ridge.jpg', 'Priveliște de pe un vârf peste un lac mic și creste', 'Deasupra lacului'),
         ('journal-sunset-camp.jpg', 'Corturi lângă un lac de munte, sub nori întunecați, la apus', 'Ultima lumină peste tabără'),
         ('journal-summit.jpg', 'O căldare glaciară luminată de soare, sub nori de furtună', 'Lumină pe căldare'),
         ('journal-still-water.jpg', 'Un lac de munte liniștit în care se reflectă norii și o stâncă de granit', 'Apă liniștită'),
         ('journal-lake-camp.jpg', 'Un lac albastru de munte, cu corturi pe mal', 'Lacul de sub creastă'),
         ('journal-pines.jpg', 'Jnepeni pe o pantă, cu o vale și vârfuri în spate', 'Printre jnepeni'),
         ('journal-above.jpg', 'Priveliște largă peste creste și lacuri, de pe un vârf, sub nori joși', 'Deasupra văii')],
  home_title='VYFORO · Beyond the elements', home_desc='VYFORO este un brand de echipament outdoor născut în munții României. Primul produs, un rucsac de 20 de litri, este în dezvoltare.',
  kicker='Născut în munții României', h1_hidden='VYFORO, beyond the elements', enter='Intră în magazin', read_story='Citește povestea', cue='Derulează pentru idee',
  idea='Ideea', idea_h='Elementele sunt vremea. Și limitele din tine.',
  idea_p='Viscolul, vântul și gheața sunt primele elemente. Îndoiala și zona de confort sunt celelalte. VYFORO este pentru cei care trec dincolo de amândouă și merg mai departe.',
  principles=[('Practic, înainte de toate', 'Echipament care funcționează pe un traseu adevărat, înaintea oricărui look.'), ('Puternic și independent', 'Făcut să reziste singur pe vreme rea, ca oamenii care îl poartă.'), ('Arată bine', 'Linii minimaliste și moderne. Nimic adăugat de dragul aparenței.')],
  pano_alt='Priveliște alb-negru peste creste și lacuri de munte, sub un plafon jos de nori', pano_label='Beyond the elements',
  range='Gama', range_h='Întâi un rucsac. Restul urmează.', tag_first='Primul produs · În dezvoltare', pack_name='Rucsacul de 20 de litri',
  pack_p='Un rucsac practic, de mărime medie, cu mult spațiu. Materialele, greutatea și prețul vor fi anunțate înainte de lansare.', see_pack='Vezi rucsacul', planned_h='Urmează',
  story='Povestea', story_h='De pe creastă, până la brand.', story_teaser='Totul a început pe traseele din munții României: Retezat, Moldoveanu și alții. Am vrut să construiesc un concept în jurul drumețiilor. N-am cerut niciodată nimic și am făcut totul singur.', full_story='Citește toată povestea',
  journal='Jurnal', journal_h='Note de pe munte.', open_journal='Deschide jurnalul',
  winter='Iarna', winter_h='Când traseul devine alb.',
  winter_p='Aceiași munți, într-un anotimp mai greu. Vânt pe creastă, zăpadă mare și zile scurte. Gama VYFORO este gândită și pentru asta: turele de schi, snowboardul și drumețiile de iarnă fac parte din plan de la început.',
  winter_alts=('Un platou acoperit de zăpadă, cu brazi, sub un cer albastru și înalt', 'Un brad încărcat de zăpadă în prim-plan, soarele de iarnă deasupra unei văi împădurite', 'O mare de nori luminată portocaliu de apus, deasupra unei pante înzăpezite'),
  winter_video='Drumeți urcând în șir pe o creastă albă, urme de pași în zăpadă',
  join_h='Urmărește lansarea.', join_p='Află primul când este gata primul rucsac.', join_btn='Înscrie-mă',
  bp_title='Rucsacul de 20 de litri · VYFORO', bp_desc='Primul produs VYFORO: un rucsac de drumeție de 20 de litri, practic și de mărime medie. În dezvoltare.',
  bp_alt='O căldare glaciară luminată de soare, sub nori de furtună', bp_lead='Practic, cu mult spațiu, de mărime medie. Făcut pentru o zi întreagă pe creastă.',
  bp_h='Făcut să meargă mai departe', bp_p='Primul rucsac VYFORO este încă în lucru. Va fi practic înainte de toate: destul loc pentru o zi la munte, într-o mărime medie care stă aproape de corp.',
  bp_fine='Specificațiile și prețul vor fi publicate după ce producătorul este confirmat.', notify_h='Anunță-mă la lansare.', notify_p='Un singur email, când rucsacul e gata. Fără spam.', notify_btn='Anunță-mă', rest_h='Restul gamei.',
  hiker_alt='Un drumeț cu un rucsac închis la culoare printre bolovani de granit și jnepeni, cu un vârf luminat de soare în față', hiker_cap='O zi pe creastă: genul de zi pentru care e făcut rucsacul.',
  st_title='Povestea · VYFORO', st_desc='Cum a pornit VYFORO pe traseele din Retezat și Moldoveanu și ce înseamnă „beyond the elements”.',
  st_alt='Un turn de pietre plate pe malul unui lac de munte, în ceață',
  st_p=['VYFORO a pornit pe traseele din munții României: Retezat, Moldoveanu și alții. Drumețiile de acolo mi-au dat ideea unui concept construit în jurul muntelui, iar numele a venit odată cu ea.',
        'Pentru mine, VYFORO sună a viscol și furtună. Se simte puternic, dur și impunător. Pe acest sentiment este construit brandul.'],
  founder_alt='Fondatorul pe un traseu noroios, în ceață, cu geacă portocalie și cagulă, cu o cabană în spate', founder_cap='Pe traseu, prin ceață.',
  st_h2a='Dincolo de elemente',
  st_p2=['Primele elemente sunt vremea: vântul, ploaia, zăpada și gheața. Celelalte sunt în tine: îndoiala, obișnuința și zona de confort. VYFORO este pentru cei care trec dincolo de amândouă.',
         'Este pentru oamenii care trăiesc conectați la tehnologie, dar au nevoie de natură. Oameni care se deconectează ca să se reconecteze și care aleg cu bună știință drumul mai greu.'],
  pano2_alt='Priveliște largă peste creste și lacuri, de pe un vârf, sub nori joși', st_h2b='Făcut cu mâna mea, pas cu pas',
  st_p3='N-am cerut niciodată nimic și am făcut totul singur. VYFORO este la fel: un om, o idee, un drum lung în sus. Primul produs este un rucsac de 20 de litri. Restul gamei va urma, piesă cu piesă.',
  follow='Urmărește lansarea',
  jr_title='Jurnal · VYFORO', jr_desc='Note și fotografii din munții României.', jr_lead='Fotografii de pe traseu. Poveștile din spatele lor vin în curând.',
  ct_title='Contact · VYFORO', ct_desc='Scrie-i lui VYFORO.', contact='Contact', ct_h='Scrie-ne.', f_name='Nume', f_email='Email', f_msg='Mesaj', send='Trimite mesajul',
  ct_lead='Întrebări despre brand, despre primul rucsac sau despre o colaborare. Citim fiecare mesaj.', ct_soon='Adresa de email și rețelele sociale vin în curând.',
  sh_title='Magazin · VYFORO', sh_desc='Descoperă echipamentul VYFORO pe manechin: geacă, pantaloni, bocanci, mănuși, cagulă și rucsacul de 20 de litri.',
  sh_eyebrow='Echipamentul', sh_h='Descoperă echipamentul.', women='Femei', men='Bărbați', mannequin='Manechin', category='Categorie',
  cats=[('', 'Tot echipamentul'), ('jacket', 'Geacă'), ('pants', 'Pantaloni'), ('boots', 'Bocanci'), ('gloves', 'Mănuși'), ('bala', 'Cagulă'), ('pack', 'Rucsac')],
  sh_note='Previzualizare de concept. Manechinele și echipamentul sunt provizorii până când produsele reale vor fi fotografiate.',
  sh_status='Colecție', sh_name='Tot echipamentul', sh_text='Alege o piesă ca s-o vezi de aproape. Poți schimba oricând între manechinul de femeie și cel de bărbat.',
  nf_title='Pagina nu există · VYFORO', nf_h='Off the trail.', nf_p='This page does not exist. · Pagina aceasta nu există.', nf_btn='Back to the start · Înapoi la început',
 ),
}

def has(path):
    """True when a media file exists in the repo: the page then uses it, else the fallback."""
    return os.path.exists(os.path.join(OUT, path))


_VERSIONS = {}


def version(path):
    """?v=<8 hex of the file's content> for files under assets/, so a changed file gets a new address."""
    if not path.startswith('assets/'):
        return ''
    if path not in _VERSIONS:
        import hashlib
        full = os.path.join(OUT, path)
        _VERSIONS[path] = ('?v=' + hashlib.sha1(open(full, 'rb').read()).hexdigest()[:8]) if os.path.isfile(full) else ''
    return _VERSIONS[path]


def shop_photo():
    """Mannequin photos for the shop, when all four exist (see build/shop_photo.json)."""
    need = [f'assets/img/mannequin-{g}-{v}.jpg' for g in 'fm' for v in ('front', 'back')]
    if not all(has(n) for n in need):
        return None
    import json
    return json.load(open(os.path.join(OUT, 'build', 'shop_photo.json'), encoding='utf-8'))


PACK_SVG = '<svg aria-hidden="true" viewBox="0 0 200 240" width="180" height="216" fill="none" stroke="#A9B0B6" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"><path d="M80 56 V40 Q80 28 92 28 H108 Q120 28 120 40 V56"/><rect x="45" y="56" width="110" height="150" rx="34"/><path d="M45 108 Q100 134 155 108"/><rect x="70" y="140" width="60" height="46" rx="14"/><path d="M45 120 H30 M155 120 H170"/></svg>'


class Page:
    def __init__(self, lang):
        self.lang = lang
        self.t = T[lang]
        self.up = '' if lang == 'en' else '../'          # path back to the site root

    def a(self, path):  # asset path, with a content version so browsers never mix old and new files
        return self.up + path + version(path)

    def other(self, page):  # same page in the other language
        return ('ro/' + page) if self.lang == 'en' else ('../' + page)

    def head(self, page, title, desc, og='assets/img/peaks-sky.jpg'):
        en = page if self.lang == 'en' else '../' + page
        ro = 'ro/' + page if self.lang == 'en' else page
        return f'''<!doctype html>
<html lang="{self.lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{self.a(og)}">
<meta name="theme-color" content="#13161A">
<link rel="alternate" hreflang="en" href="{en}">
<link rel="alternate" hreflang="ro" href="{ro}">
<link rel="icon" href="{self.a('favicon.svg')}" type="image/svg+xml">
{FONTS}
<link rel="stylesheet" href="{self.a('assets/css/site.css')}">
</head>
<body>
'''

    def header(self, page, cur='', solid=True):
        t = self.t
        links = ''.join(f'<a href="{h}"{" aria-current=\"page\"" if h == cur else ""}>{n}</a>' for h, n in t['nav'])
        lang_link = f'<a class="lang" href="{self.other(page)}" hreflang="{t["switch_lang"]}" lang="{t["switch_lang"]}" data-lang="{t["switch_lang"]}" aria-label="{t["switch_label"]}">{t["switch"]}</a>'
        return f'''<header class="site-header{' solid' if solid else ''}">
<div class="wrap">
<a class="brand" href="index.html"><img src="{self.a('assets/img/vyforo-wordmark-white.svg')}" alt="{t['home_alt']}" width="119" height="32"></a>
<div class="head-right">{lang_link}<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">{t['menu']}</button></div>
<nav class="nav" id="nav" aria-label="Main">{links}<a class="btn" href="index.html#join">{t['join_cta']}</a></nav>
</div>
</header>
'''

    def foot(self, extra=''):
        t = self.t
        links = ''.join(f'<a href="{h}">{n}</a>' for h, n in t['nav'])
        return f'''<footer class="site-footer">
<div class="wrap">
<div class="row">
<div><a class="brand" href="index.html"><img src="{self.a('assets/img/vyforo-wordmark-white.svg')}" alt="{t['home_alt']}" width="119" height="32"></a><p class="tagline">Beyond the elements.</p></div>
<nav aria-label="Footer">{links}</nav>
</div>
<p class="fine">© <span data-year>2026</span> VYFORO · {t['foot_fine']}</p>
</div>
</footer>
<div class="mist-veil" aria-hidden="true">{self.mist()}</div>
<script src="{self.a('assets/js/site.js')}" defer></script>{extra}
</body>
</html>
'''

    def mist(self):
        if has('assets/video/mist.mp4'):
            return f'<video src="{self.a("assets/video/mist.mp4")}" muted playsinline preload="auto"></video>'
        return '<span></span><span></span><span></span>'

    def signup(self, btn, tag):
        t = self.t
        return f'''<form class="signup" data-form="launch" novalidate>
<label class="sr-only" for="email-{tag}">{t['email_label']}</label>
<input id="email-{tag}" name="email" type="email" placeholder="{t['email_ph']}" autocomplete="email" required>
<input type="hidden" name="list" value="{tag}">
<input type="hidden" name="language" value="{self.lang}">
<input class="hp" type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true">
<button class="btn" type="submit">{btn}</button>
</form>
<p class="form-msg" role="status"></p>'''

    def specs(self):
        t = self.t
        v = ['20 L', t['tba'], t['tba'], t['tba']]
        return '<dl class="specs">' + ''.join(f'<div><dt>{k}</dt><dd>{x}</dd></div>' for k, x in zip(t['specs'], v)) + '</dl>'

    def planned(self):
        return '<ul class="pills">' + ''.join(f'<li>{p}</li>' for p in self.t['planned']) + '</ul>'

    def quote(self):
        q, who = self.t['quote']
        return f'<blockquote class="quote"><p>{q}</p><footer>{who}</footer></blockquote>'

    def cards(self, n=None):
        items = self.t['cards'][:n] if n else self.t['cards']
        return '<div class="cards">' + ''.join(f'<article class="card"><img src="{self.a("assets/img/" + i)}" alt="{al}" width="840" height="680" loading="lazy"><div class="body"><h3>{ti}</h3><p>{self.t["notes_soon"]}</p></div></article>' for i, al, ti in items) + '</div>'

    def write(self, name, html):
        d = OUT if self.lang == 'en' else OUT + 'ro/'
        os.makedirs(d, exist_ok=True)
        open(d + name, 'w', encoding='utf-8').write(html)

    # ---------------- pages ----------------
    def index(self):
        t, a = self.t, self.a
        html = self.head('index.html', t['home_title'], t['home_desc']) + self.header('index.html', solid=False) + f'''<main>
<section class="gate{' has-intro' if has('assets/video/intro.mp4') else ''}{' has-pass' if has('assets/video/pass.mp4') else ''}" aria-label="VYFORO">
<img class="dest" src="{a('assets/img/lake-mirror.jpg')}" alt="" width="1920" height="1200">
<img class="sky" src="{a('assets/img/peaks-sky.jpg')}" alt="" width="1440" height="900">
<img class="half l" src="{a('assets/img/peaks-left.webp')}" alt="" width="720" height="900">
<img class="half r" src="{a('assets/img/peaks-right.webp')}" alt="" width="720" height="900">
<img class="near l" src="{a('assets/img/peaks-near-left.webp')}" alt="" width="720" height="330">
<img class="near r" src="{a('assets/img/peaks-near-right.webp')}" alt="" width="720" height="330">
{self.gate_media()}
<div class="veil"></div>
<div class="inner">
<p class="kicker">{t['kicker']}</p>
<h1 class="sr-only">{t['h1_hidden']}</h1>
<img class="lockup" src="{a('assets/img/vyforo-lockup-white.svg')}" alt="" width="826" height="288">
<div class="actions">
<a class="btn" href="shop.html" data-gate>{t['enter']} <span class="arrow" aria-hidden="true"></span></a>
<a class="btn ghost" href="story.html">{t['read_story']}</a>
</div>
</div>
<a class="cue" href="#concept">{t['cue']}</a>
</section>

<section class="band" id="concept">
<div class="wrap">
<p class="eyebrow">{t['idea']}</p>
<h2 style="margin-top:24px; max-width:900px">{t['idea_h']}</h2>
<p class="lead" style="margin-top:28px">{t['idea_p']}</p>
<ul class="principles">{''.join(f'<li><h3>{h}</h3><p>{p}</p></li>' for h, p in t['principles'])}</ul>
</div>
</section>

<section class="pano" aria-label="{t['pano_label']}">
<img src="{a('assets/img/panorama-bw.jpg')}" alt="{t['pano_alt']}" width="1920" height="820" loading="lazy">
<div class="wrap"><p class="display" lang="en">Beyond the elements.</p></div>
</section>

<section class="band winter" id="winter">
<div class="wrap">
<div class="winter-head">
<p class="eyebrow">{t['winter']}</p>
<h2 style="margin-top:24px">{t['winter_h']}</h2>
<p class="lead" style="margin-top:24px">{t['winter_p']}</p>
</div>
<div class="winter-grid">
<img class="big" src="{a('assets/img/winter-plateau.jpg')}" alt="{t['winter_alts'][0]}" width="1600" height="1200" loading="lazy">
<img src="{a('assets/img/winter-sun.jpg')}" alt="{t['winter_alts'][1]}" width="1200" height="900" loading="lazy">
<img src="{a('assets/img/winter-clouds.jpg')}" alt="{t['winter_alts'][2]}" width="1200" height="900" loading="lazy">
{self.winter_video()}</div>
</div>
</section>

<section class="band alt" id="range">
<div class="wrap">
<p class="eyebrow">{t['range']}</p>
<h2 style="margin-top:24px">{t['range_h']}</h2>
<div class="product">
<div class="ph">{PACK_SVG}<p>{t['photo_soon']}</p></div>
<div class="tx">
<p class="tag">{t['tag_first']}</p>
<h3>{t['pack_name']}</h3>
<p>{t['pack_p']}</p>
{self.specs()}
<a class="btn" href="backpack.html" style="align-self:flex-start">{t['see_pack']} <span class="arrow" aria-hidden="true"></span></a>
</div>
</div>
<h3 style="margin-top:56px; font-size:22px; letter-spacing:.08em; color:var(--mist)">{t['planned_h']}</h3>
{self.planned()}
</div>
</section>

<section class="story-band" id="story">
<img src="{a('assets/img/story-cairn.jpg')}" alt="" width="1440" height="900" loading="lazy">
<div class="wrap"><div class="col stack">
<p class="eyebrow">{t['story']}</p>
<h2>{t['story_h']}</h2>
<p class="lead">{t['story_teaser']}</p>
{self.quote()}
<a class="btn ghost" href="story.html" style="align-self:flex-start">{t['full_story']}</a>
</div></div>
</section>

<section class="band alt" id="journal">
<div class="wrap">
<p class="eyebrow">{t['journal']}</p>
<h2 style="margin-top:24px">{t['journal_h']}</h2>
{self.cards(3)}
<a class="btn ghost" href="journal.html" style="margin-top:40px">{t['open_journal']}</a>
</div>
</section>

<section class="band center" id="join">
<div class="wrap" style="max-width:760px">
<h2>{t['join_h']}</h2>
<p class="lead" style="margin-top:24px">{t['join_p']}</p>
{self.signup(t['join_btn'], 'launch')}
</div>
</section>
</main>
''' + self.foot()
        self.write('index.html', html)

    def loop(self, video, poster, cls='loop'):
        """A muted background loop over a still photo, only when the clip exists."""
        if not has(video):
            return ''
        return f'<video class="{cls}" src="{self.a(video)}" poster="{self.a(poster)}" muted loop playsinline autoplay preload="metadata" data-ambient aria-hidden="true"></video>'

    def winter_video(self):
        if not has('assets/video/winter.mp4'):
            return ''
        return f'<video class="strip" src="{self.a("assets/video/winter.mp4")}" poster="{self.a("assets/img/winter-poster.jpg")}" muted loop playsinline autoplay preload="metadata" aria-label="{self.t["winter_video"]}" data-ambient></video>\n'

    def gate_media(self):
        a, out = self.a, ''
        if has('assets/video/intro.mp4'):
            out += f'<video class="intro" src="{a("assets/video/intro.mp4")}" poster="{a("assets/img/intro-poster.jpg")}" muted loop playsinline autoplay preload="auto" data-ambient aria-hidden="true"></video>\n'
        if has('assets/video/pass.mp4'):
            out += f'<video class="pass" src="{a("assets/video/pass.mp4")}" muted playsinline preload="auto" aria-hidden="true"></video>\n'
        return out

    def backpack(self):
        t, a = self.t, self.a
        html = self.head('backpack.html', t['bp_title'], t['bp_desc'], 'assets/img/summit-light.jpg') + self.header('backpack.html', solid=False) + f'''<main>
<section class="page-hero">
<img src="{a('assets/img/summit-light.jpg')}" alt="{t['bp_alt']}" width="1600" height="1000">
{self.loop('assets/video/hero-backpack.mp4', 'assets/img/summit-light.jpg')}
<div class="wrap">
<p class="eyebrow">{t['tag_first']}</p>
<h1>{t['pack_name']}</h1>
<p class="lead">{t['bp_lead']}</p>
</div>
</section>

<section class="band">
<div class="wrap">
<div class="product" style="margin-top:0">
<div class="ph">{PACK_SVG}<p>{t['photos_soon']}</p></div>
<div class="tx">
<h2 style="font-size:clamp(36px,4.6vw,54px)">{t['bp_h']}</h2>
<p>{t['bp_p']}</p>
{self.specs()}
<p style="font-size:15px">{t['bp_fine']}</p>
</div>
</div>
</div>
</section>

<section class="trail-photo">
<figure class="wrap"><img src="{a('assets/img/trail-hiker.jpg')}" alt="{t['hiker_alt']}" width="1600" height="1000" loading="lazy"><figcaption>{t['hiker_cap']}</figcaption></figure>
</section>

<section class="band alt center" id="notify">
<div class="wrap" style="max-width:760px">
<h2>{t['notify_h']}</h2>
<p class="lead" style="margin-top:24px">{t['notify_p']}</p>
{self.signup(t['notify_btn'], 'backpack')}
</div>
</section>

<section class="band">
<div class="wrap">
<p class="eyebrow">{t['planned_h']}</p>
<h2 style="margin-top:24px">{t['rest_h']}</h2>
{self.planned()}
</div>
</section>
</main>
''' + self.foot()
        self.write('backpack.html', html)

    def story(self):
        t, a = self.t, self.a
        html = self.head('story.html', t['st_title'], t['st_desc'], 'assets/img/story-cairn.jpg') + self.header('story.html', 'story.html', solid=False) + f'''<main>
<section class="page-hero">
<img src="{a('assets/img/story-cairn.jpg')}" alt="{t['st_alt']}" width="1440" height="900">
{self.loop('assets/video/hero-story.mp4', 'assets/img/story-cairn.jpg')}
<div class="wrap">
<p class="eyebrow">{t['story']}</p>
<h1>{t['story_h']}</h1>
</div>
</section>

<section class="band">
<div class="wrap">
<div class="article">
{''.join(f'<p>{p}</p>' for p in t['st_p'])}
<figure class="photo tall"><img src="{a('assets/img/founder-trail.jpg')}" alt="{t['founder_alt']}" width="900" height="1200" loading="lazy"><figcaption>{t['founder_cap']}</figcaption></figure>
{self.quote()}
<h2>{t['st_h2a']}</h2>
{''.join(f'<p>{p}</p>' for p in t['st_p2'])}
<figure class="photo wide"><img src="{a('assets/img/panorama.jpg')}" alt="{t['pano2_alt']}" width="1600" height="900" loading="lazy"></figure>
<h2>{t['st_h2b']}</h2>
<p>{t['st_p3']}</p>
<p style="margin-top:40px"><a class="btn" href="index.html#join">{t['follow']}</a></p>
</div>
</div>
</section>
</main>
''' + self.foot()
        self.write('story.html', html)

    def journal(self):
        t = self.t
        html = self.head('journal.html', t['jr_title'], t['jr_desc'], 'assets/img/journal-herd.jpg') + self.header('journal.html', 'journal.html') + f'''<main>
<section class="band">
<div class="wrap">
<p class="eyebrow">{t['journal']}</p>
<h1 style="margin-top:24px; font-size:clamp(52px,9vw,110px); line-height:.94">{t['journal_h']}</h1>
<p class="lead" style="margin-top:28px">{t['jr_lead']}</p>
{self.cards()}
</div>
</section>
</main>
''' + self.foot()
        self.write('journal.html', html)

    def contact(self):
        t = self.t
        html = self.head('contact.html', t['ct_title'], t['ct_desc']) + self.header('contact.html', 'contact.html') + f'''<main>
<section class="band">
<div class="wrap">
<p class="eyebrow">{t['contact']}</p>
<h1 style="margin-top:24px; font-size:clamp(52px,9vw,110px); line-height:.94">{t['ct_h']}</h1>
<div class="contact-grid">
<div>
<form class="contact-form" data-form="contact" novalidate>
<div class="field"><label for="c-name">{t['f_name']}</label><input id="c-name" name="name" type="text" autocomplete="name"></div>
<div class="field"><label for="c-email">{t['f_email']}</label><input id="c-email" name="email" type="email" autocomplete="email" required></div>
<div class="field"><label for="c-msg">{t['f_msg']}</label><textarea id="c-msg" name="message"></textarea></div>
<input type="hidden" name="list" value="contact">
<input type="hidden" name="language" value="{self.lang}">
<input class="hp" type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true">
<button class="btn" type="submit" style="align-self:flex-start">{t['send']}</button>
</form>
<p class="form-msg" role="status"></p>
</div>
<div class="stack">
<p class="lead">{t['ct_lead']}</p>
<p style="color:var(--mist)">{t['ct_soon']}</p>
</div>
</div>
</div>
</section>
</main>
''' + self.foot()
        self.write('contact.html', html)

    def shop(self):
        t, a = self.t, self.a
        chips = ''.join(f'<button type="button" class="chip" data-cat="{k}" aria-pressed="{"true" if k == "" else "false"}">{n}</button>' for k, n in t['cats'])
        html = self.head('shop.html', t['sh_title'], t['sh_desc']) + self.header('shop.html', 'shop.html') + f'''<main>
<section class="shop" data-arrive>
<img class="bg" src="{a('assets/img/lake-mirror.jpg')}" alt="" width="1920" height="1200">
{self.loop('assets/video/shop-bg.mp4', 'assets/img/lake-mirror.jpg', 'bg')}
<div class="wrap shop-grid">
<div class="shop-controls">
<p class="eyebrow">{t['sh_eyebrow']}</p>
<h1>{t['sh_h']}</h1>
<div class="seg" role="group" aria-label="{t['mannequin']}">
<button type="button" data-gender="f" aria-pressed="true">{t['women']}</button>
<button type="button" data-gender="m" aria-pressed="false">{t['men']}</button>
</div>
<div class="chips" role="group" aria-label="{t['category']}">{chips}</div>
<p class="note">{t['sh_note']}</p>
</div>
<div class="viewer" id="viewer" data-gender="f" data-cat="">
<div class="cam" id="cam">{self.mannequins()}</div>
</div>
<aside class="shop-panel" aria-live="polite">
<p class="tag" id="pStatus">{t['sh_status']}</p>
<h2 id="pName">{t['sh_name']}</h2>
<p id="pText">{t['sh_text']}</p>
<div id="pAction"><a class="btn" href="index.html#join">{t['follow']}</a></div>
</aside>
</div>
</section>
</main>
''' + self.foot(f'\n<script src="{a("assets/js/shop.js")}" defer></script>')
        self.write('shop.html', html)

    def mannequins(self):
        sp = shop_photo()
        if not sp:
            return figure('f', self.lang) + figure('m', self.lang)
        import json
        names = dict(self.t['cats'])
        out = ''
        for g in 'fm':
            w, h = sp[g]['size']
            hits = ''.join(f'<button type="button" class="hit" data-part="{k}" aria-label="{names[k]}" style="left:{x}px;top:{y}px;width:{bw}px;height:{bh}px"></button>' for k, (x, y, bw, bh) in sp[g]['boxes'].items())
            turn = f'<video class="turn" src="{self.a(f"assets/video/turn-{g}.mp4")}" muted playsinline preload="metadata" aria-hidden="true"></video>' if has(f'assets/video/turn-{g}.mp4') else ''
            out += (f'<div class="pfig figure" data-g="{g}" style="width:{w}px;height:{h}px">'
                    f'<img class="front" src="{self.a(f"assets/img/mannequin-{g}-front.jpg")}" alt="" width="{w}" height="{h}">'
                    f'<img class="back" src="{self.a(f"assets/img/mannequin-{g}-back.jpg")}" alt="" width="{w}" height="{h}" loading="lazy">'
                    f'{turn}<div class="spot"></div><div class="lit"></div><div class="lit"></div>{hits}</div>')
        if has('assets/img/masks/f-front-jacket.png'):
            # one grayscale mask per piece and view, for the outline highlight (?highlight=contour)
            import glob, hashlib
            h = hashlib.sha1(b''.join(open(f, 'rb').read() for f in sorted(glob.glob(os.path.join(OUT, 'assets/img/masks/*.png'))))).hexdigest()[:8]
            sp = dict(sp, masks=self.a('assets/img/masks/'), masks_v='?v=' + h)
        return out + f'<script>window.SHOP_PHOTO={json.dumps(sp)};</script>'

    def notfound(self):
        # GitHub Pages serves this one file for every missing address, so it is bilingual
        # and uses links from the site root.
        t = self.t
        html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t['nf_title']}</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/vyforo-site/favicon.svg" type="image/svg+xml">
{FONTS}
<link rel="stylesheet" href="/vyforo-site/assets/css/site.css{version('assets/css/site.css')}">
</head>
<body>
<main><section class="band center"><div class="wrap">
<img src="/vyforo-site/assets/img/vyforo-wordmark-white.svg" alt="VYFORO" width="160" height="43" style="margin:0 auto 48px">
<h1 style="font-size:clamp(52px,9vw,110px); line-height:.94">{t['nf_h']}</h1>
<p class="lead" style="margin-top:24px">{t['nf_p']}</p>
<p style="margin-top:32px; display:flex; flex-wrap:wrap; gap:12px; justify-content:center"><a class="btn" href="/vyforo-site/">Back to the start</a><a class="btn ghost" href="/vyforo-site/ro/" lang="ro">Înapoi la început</a></p>
</div></section></main>
</body>
</html>
'''
        open(OUT + '404.html', 'w', encoding='utf-8').write(html)


for lang in ('en', 'ro'):
    p = Page(lang)
    p.index(); p.backpack(); p.story(); p.journal(); p.contact(); p.shop()
Page('ro').notfound()
print('Site built: 12 pages in English and Romanian.')
