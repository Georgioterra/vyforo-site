"""Builds every page of the VYFORO site in English (root) and Romanian (ro/).

All the text of the site lives in the T dictionary below, English first,
then Romanian. Change a text there, then run from the repository folder:

    python build/site_gen.py

and every HTML page is written again. Images live in assets/img/.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# the Google Apps Script web app that receives the questionnaire (build/survey_sheet.gs); empty until it is set up
SURVEY_ENDPOINT = ''

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '')

T = {
 'en': dict(
  nav=[('shop.html', 'Shop'), ('expeditions.html', 'Expeditions'), ('about.html', 'About us'), ('contact.html', 'Contact')],
  join_cta='Join the launch', menu='Menu', home_alt='VYFORO home', switch='RO', switch_label='Română', switch_lang='ro',
  foot_fine='Born in the Romanian mountains',
  tba='To be announced', specs=('Volume', 'Weight', 'Material', 'Price'),
  planned=['Rain and wind jackets', 'Trekking pants', 'Boots: low, mid and high', 'Trekking poles', 'Balaclava', 'Thermo socks'],
  quote=('Nothing in life is truly hard, only the first step to begin. And once you begin, you can’t stop. There is only one way, and that is forward.', 'Founder, VYFORO'),
  email_ph='Your email', email_label='Email address', notes_soon='Field notes coming soon', photo_soon='Concept · Product photo to come', photos_soon='Concept · Product photos to come',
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
  motto='Only forward.', count='of 12 peaks', home_title='VYFORO · Only forward', home_desc='VYFORO is an outdoor gear brand born in the Romanian mountains. The first product, a 20-liter backpack, is in development.',
  kicker='Born in the Romanian mountains', h1_hidden='VYFORO. Only forward.', enter='Enter the shop', read_story='About us', cue='Scroll for the idea', tab_ex='Expeditions', tab_about='About us',
  idea='The idea', idea_h='The elements are the weather. And the limits inside you.',
  idea_p='Blizzard, wind and ice are the first elements. Doubt and the comfort zone are the second. VYFORO is for the people who go beyond both, and keep moving.',
  principles=[('Practical first', 'Gear that works on a real trail comes before any look.'), ('Tested on the ridge', 'Every prototype climbs before it reaches you.'), ('Good looking', 'Minimal, modern lines. Nothing added for show.')],
  pano_alt='Black and white view over mountain ridges and lakes under a low cloud ceiling', pano_label='Only forward',
  range='The range', range_h='One pack first. The rest follows.', tag_first='First product · In development', pack_name='The 20-liter backpack',
  pack_p='A medium-sized, practical pack with plenty of space. Materials, weight and price will be shared before launch.', see_pack='See the backpack', planned_h='Planned next',
  story='The founder', story_h='From the ridge to the brand.', story_teaser='VYFORO started on the trails of Retezat, with George. His story, from the first idea to the first backpack.', full_story='The founder’s story',
  journal='Expeditions', journal_h='We climb to test.', open_journal='See the expeditions',
  ex_p='We have set out to climb 12 of the best-known peaks in Romania, then in Europe. Every expedition tests the gear and ends up here: the route, the weather and what worked.',
  ex_first='The first report goes up after the first expedition.', ex_photos='On the trail so far',
  winter='Winter', winter_h='When the trail turns white.',
  winter_p='The same mountains, a harder season. Wind on the ridge, deep snow and short days. We are preparing gear for winter too: ski touring, snowboarding and winter hikes are in the plan from the start.',
  winter_alts=('A snow-covered plateau with fir trees under a high blue sky', 'A snow-laden fir in the foreground, the winter sun over a forested valley', 'A sea of clouds lit orange by the setting sun, above a snowy slope'),
  winter_video='Hikers climbing a white ridge in single file, footprints in the snow',
  join_h='Follow the launch.', join_p='We will write when the first backpack is ready, and when we set off for the next peak.', join_btn='Join the launch list',
  # backpack
  bp_title='The 20-liter backpack · VYFORO', bp_desc='The first VYFORO product: a practical, medium-sized 20-liter hiking backpack. In development.',
  bp_alt='A mountain cirque lit by the sun under storm clouds', bp_lead='Practical, plenty of space, medium-sized. We are designing it for a full day on the ridge.',
  bp_h='Made to keep moving', bp_p='We are still working on the first VYFORO pack. We are making it practical first: enough room for a day in the mountains, in a medium size that stays close to the body.',
  bp_fine='Specifications and price will be published once the manufacturer is confirmed.', notify_h='Get notified at launch.', notify_p='One email when the backpack is ready. No newsletter spam.', notify_btn='Notify me', rest_h='The rest of the range.',
  hiker_alt='A hiker with a dark daypack among granite boulders and dwarf pines, a sunlit peak ahead', hiker_cap='A day on the ridge: the kind of day the pack is made for.',
  # story
  st_title='The founder · VYFORO', st_desc='George, the founder of VYFORO: the first hike, in Retezat, in sneakers, and the idea that came out of it.',
  st_h1='First I climbed. Then I understood the gear.', st_hero_alt='George on the Peleaga summit, beside the marker and the Romanian flag, looking out over the ridges',
  st_p=['I’m George, from Transylvania. I set off on my first hike, in Retezat, without proper gear, in a pair of sneakers and without expecting much. In the end it gave me the most beautiful and satisfying experience.',
        'Up there I understood two things. Gear matters far more than I thought. And you don’t need the perfect kit to set out for what you want to do.'],
  st_portrait_alt='George smiling on a rocky slope in Retezat, with a mountain lake below', st_portrait_cap='Retezat, 14 August 2026.',
  st_pack_h='Then came the backpack', st_pack='My backpack taught me how much its position on your back matters, and how much comfort counts. The compartments could have been different too, and more useful. From the experience I gathered, I decided to create the first backpack: compact, with compartments made for what you need in the mountains.',
  st_work_h='Endurance in the mountains', st_work='Back when I did field work in hard-to-reach mountain areas, covering about 20 km a day, I didn’t feel what distances like that mean. I expected my first hike to be much harder, but it proved me wrong.',
  st_trail_alt='George above a lake in Retezat, with dwarf pines and a sunlit ridge behind him', st_trail_cap='The first evening in Retezat, 13 August 2026.',
  st_ret_h='August, in Retezat', st_ret='In August 2026 I went to Retezat with a friend. On the trail we met a group from another town and carried on together. We climbed Peleaga, Judele and Retezat.',
  st_peaks=[('peleaga.jpg', 'George next to the Peleaga summit sign, in black and white', 'Peleaga, 2509 m · 14 August 2026'), ('judele.jpg', 'George saluting beside the Judele summit marker and the Romanian flag', 'Judele, 2398 m · 15 August 2026')],
  st_before='After VYFORO', st_before_p=', also on foot: Piatra Craivii, Piatra Secuiului and the Mălăiești hut.',
  st_name_h='The name', st_name='The name was born on the coldest evening I have spent in a tent in the mountains. The question is: is it worth sleeping in the cold? Warming up in the evening with tea and soup? Tasting food as if you had never tasted it before? Yes! That was when I felt how much the small things can mean. Every moment of cold was worth it, and so was stocking up on food to make it last. That is when you feel truly alive!',
  st_next_h='What comes next', st_next='The Moldoveanu and Negoiu peaks, in winter, to capture the sunrise, which is spectacular.',
  follow='Follow the launch',
  # journal
  jr_title='Expeditions · VYFORO', jr_desc='VYFORO 12, the peaks project: expeditions that test the gear, in Romania and then in Europe.', jr_lead='We have set out to climb 12 of the best-known peaks in Romania, then in Europe. Every expedition tests the gear and ends up here.',
  rp_h='What a report holds', rp_items=[('Date and route', 'Where we went, when, and how long it took.'), ('Weather', 'Wind, temperature, rain or snow on the way up.'), ('Gear', 'What we carried and wore.'), ('How it held up', 'What worked, what did not, and what we change.')],
  rp_sig='Reports are signed by the founder, who leads the expeditions.',
  # about
  ab_title='About us · VYFORO', ab_desc='VYFORO makes outdoor gear and tests it where it was designed: on the ridge.', ab_eyebrow='About us', ab_h='Gear tested where it was designed.',
  ab_alt='Morning light on a granite summit above a valley',
  ab_mission='We make gear for people who go further than the weather and their own limits. We test it where it was designed: on the ridge.',
  ab_how='How we work', ab_steps=[('We sketch', 'Each piece starts from a problem met on the trail.'), ('We make a prototype', 'The first version is made to be tested, not to be sold.'), ('We test it on the ridge', 'On real routes, in real weather, on our expeditions.'), ('We make small batches', 'Only once the prototype has passed the test.')],
  ab_quality='Quality', ab_quality_p='What we look for in materials, stitching and weight. We publish it once we have chosen the manufacturer.',
  ab_now='Where we are now', ab_now_p='We are at the start: one backpack in development and a manufacturer we are still choosing. We show you every step.',
  ab_founder='The founder', ab_founder_p='VYFORO started on the trails of the Romanian mountains, with George.', ab_founder_btn='The founder’s story',
  moved='This page has moved.',
  # v3: backpack tour, tags, tab bar, gallery
  tour_concept='Concept. The final design may differ.', tour_label='A closer look at the backpack',
  tour=[('Front', 'One day, one pack.', '20 liters: room for what a full day on the mountain asks for, in a medium size.', [(40, 26, 'l', 'Top lid'), (36, 56, 'l', 'Front pocket'), (62, 65, 'r', 'Side pocket')]),
        ('Side', 'Close to the body.', 'A slim profile that moves with you on narrow paths and steep ground.', [(44, 43, 'l', 'Compression strap'), (80, 80, 'r', 'Hip belt pocket')]),
        ('Back', 'The weight sits where it should.', 'Padded shoulder straps, a chest strap and a hip belt keep the load steady.', [(73, 38, 'r', 'Shoulder straps'), (69, 50, 'r', 'Chest strap'), (80, 80, 'r', 'Hip belt')]),
        ('Open', 'Everything within reach.', 'It opens from the top: rain jacket, water and a warm layer, without digging for them.', []),
        ('Detail', 'One spark of orange.', 'A small accent you can find with cold hands and in low light.', [])],
  swipe='Swipe', motion_on='Turn on motion', spin='Drag to turn', prev='Previous piece', next='Next piece', tab_home='Home', tab_pack='Backpack', where='Where you are on the page',
  jr_all='All the photos', jr_scroll='Scroll to walk through them',
  # contact
  ct_title='Contact · VYFORO', ct_desc='Write to us.', contact='Contact', ct_h='Write to us.', f_name='Name', f_email='Email', f_msg='Message', send='Send message',
  ct_lead='Questions about the brand, the first backpack or working together. We read every message.', ct_soon='Email address and social links coming soon.',
  # shop
  sh_title='Shop · VYFORO', sh_desc='Explore the VYFORO kit on the mannequin: jacket, pants, boots, gloves, balaclava and the 20-liter backpack.',
  sh_eyebrow='The kit', sh_h='Explore the gear.', women='Women', men='Men', both='Both mannequins', mannequin='Mannequin', category='Category',
  cats=[('', 'Full kit'), ('jacket', 'Jacket'), ('pants', 'Pants'), ('boots', 'Boots'), ('gloves', 'Gloves'), ('bala', 'Balaclava'), ('pack', 'Backpack')],
  shots_h='Where the logo sits', shots_open='Open picture', viewer='Close-ups', close='Close', shot_prev='Previous picture', shot_next='Next picture',
  sh_note='Concept preview. The mannequins and gear are placeholders until the real products are photographed.',
  sh_status='Collection', sh_name='The full kit', sh_text='Pick a piece to look closer. Switch between the women’s and men’s mannequin at any time.',
  # 404
  nf_title='Page not found · VYFORO', nf_h='Off the trail.', nf_p='This page does not exist.', nf_btn='Back to the start',
 ),
 'ro': dict(
  nav=[('shop.html', 'Magazin'), ('expeditions.html', 'Expediții'), ('about.html', 'Despre noi'), ('contact.html', 'Contact')],
  join_cta='Fii la lansare', menu='Meniu', home_alt='VYFORO, prima pagină', switch='EN', switch_label='English', switch_lang='en',
  foot_fine='Născut în munții României',
  tba='În curând', specs=('Volum', 'Greutate', 'Material', 'Preț'),
  planned=['Geci de ploaie și vânt', 'Pantaloni de trekking', 'Bocanci: joși, medii și înalți', 'Bețe de trekking', 'Cagulă', 'Șosete termice'],
  quote=('Nimic nu e cu adevărat greu în viață, doar primul pas spre a începe. Și odată ce începi, nu te mai poți opri. Nu este decât o cale, și aceea e doar înainte.', 'Fondator, VYFORO'),
  email_ph='Emailul tău', email_label='Adresa de email', notes_soon='Notițele de pe traseu vin în curând', photo_soon='Concept · Fotografia produsului vine în curând', photos_soon='Concept · Fotografiile produsului vin în curând',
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
  motto='Doar înainte.', count='din 12 vârfuri', home_title='VYFORO · Doar înainte', home_desc='VYFORO este un brand de echipament outdoor născut în munții României. Primul produs, un rucsac de 20 de litri, este în dezvoltare.',
  kicker='Născut în munții României', h1_hidden='VYFORO. Doar înainte.', enter='Intră în magazin', read_story='Despre noi', cue='Derulează pentru idee', tab_ex='Expediții', tab_about='Despre noi',
  idea='Ideea', idea_h='Elementele sunt vremea. Și limitele din tine.',
  idea_p='Viscolul, vântul și gheața sunt primele elemente. Îndoiala și zona de confort sunt celelalte. VYFORO este pentru cei care trec dincolo de amândouă și merg mai departe.',
  principles=[('Practic, înainte de toate', 'Echipament care funcționează pe un traseu adevărat, înaintea oricărui look.'), ('Testat pe creste', 'Fiecare prototip urcă înainte să ajungă la tine.'), ('Arată bine', 'Linii minimaliste și moderne. Nimic adăugat de dragul aparenței.')],
  pano_alt='Priveliște alb-negru peste creste și lacuri de munte, sub un plafon jos de nori', pano_label='Doar înainte',
  range='Gama', range_h='Întâi un rucsac. Restul urmează.', tag_first='Primul produs · În dezvoltare', pack_name='Rucsacul de 20 de litri',
  pack_p='Un rucsac practic, de mărime medie, cu mult spațiu. Materialele, greutatea și prețul vor fi anunțate înainte de lansare.', see_pack='Vezi rucsacul', planned_h='Urmează',
  story='Fondatorul', story_h='De pe creastă, până la brand.', story_teaser='VYFORO a pornit pe traseele din Retezat, cu George. Povestea lui, de la prima idee la primul rucsac.', full_story='Povestea fondatorului',
  journal='Expediții', journal_h='Urcăm ca să testăm.', open_journal='Vezi expedițiile',
  ex_p='Ne-am propus să urcăm 12 dintre cele mai cunoscute vârfuri din România și din Europa. Fiecare expediție testează echipamentul și ajunge aici: traseul, vremea și ce a funcționat.',
  ex_first='Primul raport apare după prima expediție.', ex_photos='Pe trasee, până acum',
  winter='Iarna', winter_h='Când traseul devine alb.',
  winter_p='Aceiași munți, într-un anotimp mai greu. Vânt pe creastă, zăpadă mare și zile scurte. Pregătim echipament și pentru iarnă: ture de schi, snowboard și drumeții pe zăpadă sunt în plan de la început.',
  winter_alts=('Un platou acoperit de zăpadă, cu brazi, sub un cer albastru și înalt', 'Un brad încărcat de zăpadă în prim-plan, soarele de iarnă deasupra unei văi împădurite', 'O mare de nori luminată portocaliu de apus, deasupra unei pante înzăpezite'),
  winter_video='Drumeți urcând în șir pe o creastă albă, urme de pași în zăpadă',
  join_h='Urmărește lansarea.', join_p='Îți scriem când primul rucsac e gata și când pornim spre următorul vârf.', join_btn='Înscrie-mă',
  bp_title='Rucsacul de 20 de litri · VYFORO', bp_desc='Primul produs VYFORO: un rucsac de drumeție de 20 de litri, practic și de mărime medie. În dezvoltare.',
  bp_alt='O căldare glaciară luminată de soare, sub nori de furtună', bp_lead='Practic, cu mult spațiu, de mărime medie. Îl gândim pentru o zi întreagă pe creastă.',
  bp_h='Făcut să meargă mai departe', bp_p='Lucrăm încă la primul rucsac VYFORO. Îl facem practic înainte de toate: destul loc pentru o zi la munte, într-o mărime medie care stă aproape de corp.',
  bp_fine='Specificațiile și prețul vor fi publicate după ce producătorul este confirmat.', notify_h='Anunță-mă la lansare.', notify_p='Un singur email, când rucsacul e gata. Fără spam.', notify_btn='Anunță-mă', rest_h='Restul gamei.',
  hiker_alt='Un drumeț cu un rucsac închis la culoare printre bolovani de granit și jnepeni, cu un vârf luminat de soare în față', hiker_cap='O zi pe creastă: genul de zi pentru care e făcut rucsacul.',
  st_title='Fondatorul · VYFORO', st_desc='George, fondatorul VYFORO: prima drumeție, pe Retezat, în adidași, și ideea care a pornit de acolo.',
  st_h1='Întâi am urcat. Apoi am înțeles echipamentul.', st_hero_alt='George pe vârful Peleaga, lângă stâlpul cu plăcuță și steagul României, privind peste creste',
  st_p=['Sunt George, din Transilvania. Am pornit la prima drumeție, pe Retezat, neechipat, cu o pereche de adidași, fără prea multe așteptări, dar într-un final mi-a oferit cea mai frumoasă și satisfăcătoare experiență.',
        'Acolo am înțeles două lucruri. Echipamentul contează mult mai mult decât credeam. Și nu trebuie să-l ai pe cel perfect ca să pornești spre ce ți-ai propus.'],
  st_portrait_alt='George zâmbind pe o pantă stâncoasă din Retezat, cu un lac de munte mai jos', st_portrait_cap='Retezat, 14 august 2026.',
  st_pack_h='Apoi, rucsacul', st_pack='Rucsacul m-a învățat cât de importantă e poziția lui în spate și cât contează să fie comod. De asemenea, compartimentările puteau fi diferite și mai folositoare. Din experiențele pe care le-am acumulat, am luat decizia de a crea primul rucsac: compact, compartimentat special pentru nevoile care apar pe munte.',
  st_work_h='Anduranța pe munte', st_work='Inițial, când făceam muncă de teren în diferite zone montane cu acces greu, unde parcurgeam aproximativ 20 de km pe zi, nu simțeam ce înseamnă asemenea distanțe. Aveam așteptări ca prima drumeție să fie mult mai grea, dar m-am înșelat.',
  st_trail_alt='George deasupra unui lac din Retezat, cu jnepeni și o creastă luminată în spate', st_trail_cap='Prima seară în Retezat, 13 august 2026.',
  st_ret_h='August, în Retezat', st_ret='În august 2026 am mers în Retezat cu un prieten. Pe traseu am cunoscut o gașcă din alt oraș și am continuat împreună. Am urcat Peleaga, Judele și Retezat.',
  st_peaks=[('peleaga.jpg', 'George lângă plăcuța de pe vârful Peleaga, în alb-negru', 'Peleaga, 2509 m · 14 august 2026'), ('judele.jpg', 'George salutând lângă stâlpul de pe vârful Judele și steagul României', 'Judele, 2398 m · 15 august 2026')],
  st_before='După VYFORO', st_before_p=', tot la pas: Piatra Craivii, Piatra Secuiului și Cabana Mălăiești.',
  st_name_h='Numele', st_name='Numele s-a născut în cea mai friguroasă seară petrecută pe munte cu cortul. Întrebarea este: merită să dormi în frig? Să te încălzești seara la un ceai și o supă? Să simți gustul mâncării ca și cum nu l-ai mai simțit vreodată? Da! A fost momentul când am simțit că lucrurile mărunte pot fi atât de însemnate. A meritat fiecare moment de frig, de stocat provizii de mâncare ca să ajungă. Atunci simți că trăiești cu adevărat!',
  st_next_h='Ce urmează', st_next='Vârfurile Moldoveanu și Negoiu, în perioada de iarnă, pentru a surprinde răsăritul, care este spectaculos.',
  follow='Urmărește lansarea',
  jr_title='Expediții · VYFORO', jr_desc='VYFORO 12, proiectul vârfurilor: expediții care testează echipamentul, în România și apoi în Europa.', jr_lead='Ne-am propus să urcăm 12 dintre cele mai cunoscute vârfuri din România și din Europa. Fiecare expediție testează echipamentul și ajunge aici.',
  rp_h='Ce cuprinde un raport', rp_items=[('Data și traseul', 'Unde am mers, când și cât ne-a luat.'), ('Vremea', 'Vântul, temperatura, ploaia sau zăpada pe drum.'), ('Echipamentul', 'Ce am purtat și ce am avut în rucsac.'), ('Cum a rezistat', 'Ce a funcționat, ce nu și ce schimbăm.')],
  rp_sig='Rapoartele sunt semnate de fondator, care conduce expedițiile.',
  ab_title='Despre noi · VYFORO', ab_desc='VYFORO face echipament outdoor și îl testează acolo unde a fost gândit: pe creste.', ab_eyebrow='Despre noi', ab_h='Echipament testat acolo unde a fost gândit.',
  ab_alt='Lumină de dimineață pe un vârf de granit, deasupra unei văi',
  ab_mission='Facem echipament pentru oamenii care merg mai departe decât vremea și decât propriile limite. Îl testăm acolo unde a fost gândit: pe creste.',
  ab_how='Cum lucrăm', ab_steps=[('Schițăm', 'Fiecare piesă pornește de la o problemă întâlnită pe traseu.'), ('Facem un prototip', 'Prima variantă e făcută ca să fie testată, nu ca să fie vândută.'), ('Îl testăm pe creste', 'Pe trasee adevărate, pe vreme adevărată, în expedițiile noastre.'), ('Producem în cantități mici', 'Doar după ce prototipul a trecut testul.')],
  ab_quality='Calitatea', ab_quality_p='Ce urmărim la materiale, cusături și greutate. Le publicăm după ce alegem producătorul.',
  ab_now='Unde suntem acum', ab_now_p='Suntem la început: un rucsac în dezvoltare și un producător pe care încă îl alegem. Îți arătăm fiecare pas.',
  ab_founder='Fondatorul', ab_founder_p='VYFORO a pornit pe traseele din munții României, cu George.', ab_founder_btn='Povestea fondatorului',
  moved='Pagina s-a mutat.',
  # v3: turul rucsacului, etichete, bara de jos, galerie
  tour_concept='Concept. Designul final poate diferi.', tour_label='Rucsacul, văzut de aproape',
  tour=[('Față', 'O zi, un rucsac.', '20 de litri: loc pentru tot ce cere o zi întreagă pe munte, într-o mărime medie.', [(40, 26, 'l', 'Capac'), (36, 56, 'l', 'Buzunar frontal'), (62, 65, 'r', 'Buzunar lateral')]),
        ('Profil', 'Aproape de corp.', 'Un profil subțire, care se mișcă odată cu tine pe poteci înguste și pe pante abrupte.', [(44, 43, 'l', 'Curea de compresie'), (74, 77, 'r', 'Buzunar pe centură')]),
        ('Spate', 'Greutatea stă unde trebuie.', 'Bretele căptușite, o curea pe piept și o centură pe șold țin greutatea stabilă.', [(73, 38, 'r', 'Bretele'), (69, 50, 'r', 'Curea pe piept'), (80, 80, 'r', 'Centură')]),
        ('Deschis', 'Totul la îndemână.', 'Se deschide de sus: geaca de ploaie, apa și un strat cald, fără să scotocești după ele.', []),
        ('Detaliu', 'O scânteie de portocaliu.', 'Un accent mic, ușor de găsit cu mâinile reci și pe lumină slabă.', [])],
  swipe='Glisează', motion_on='Pornește mișcarea', spin='Trage ca să-l rotești', prev='Piesa anterioară', next='Piesa următoare', tab_home='Acasă', tab_pack='Rucsac', where='Unde ești în pagină',
  jr_all='Toate fotografiile', jr_scroll='Derulează ca să mergi printre ele',
  ct_title='Contact · VYFORO', ct_desc='Scrie-ne.', contact='Contact', ct_h='Scrie-ne.', f_name='Nume', f_email='Email', f_msg='Mesaj', send='Trimite mesajul',
  ct_lead='Întrebări despre brand, despre primul rucsac sau despre o colaborare. Citim fiecare mesaj.', ct_soon='Adresa de email și rețelele sociale vin în curând.',
  sh_title='Magazin · VYFORO', sh_desc='Descoperă echipamentul VYFORO pe manechin: geacă, pantaloni, bocanci, mănuși, cagulă și rucsacul de 20 de litri.',
  sh_eyebrow='Echipamentul', sh_h='Descoperă echipamentul.', women='Femei', men='Bărbați', both='Ambele manechine', mannequin='Manechin', category='Categorie',
  cats=[('', 'Tot echipamentul'), ('jacket', 'Geacă'), ('pants', 'Pantaloni'), ('boots', 'Bocanci'), ('gloves', 'Mănuși'), ('bala', 'Cagulă'), ('pack', 'Rucsac')],
  shots_h='Unde apare logo-ul', shots_open='Deschide imaginea', viewer='Detalii', close='Închide', shot_prev='Imaginea anterioară', shot_next='Imaginea următoare',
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


def font_links(up):
    return ''.join(f'<link rel="preload" href="{up}assets/fonts/{f}" as="font" type="font/woff2" crossorigin>'
                   for f in ('archivo-latin-standard-normal.woff2', 'dm-sans-latin-wght-normal.woff2'))


class Page:
    def __init__(self, lang):
        self.lang = lang
        self.t = T[lang]
        self.up = '' if lang == 'en' else '../'          # path back to the site root

    def a(self, path):  # asset path, with a content version so browsers never mix old and new files
        return self.up + path + version(path)

    def other(self, page):  # same page in the other language
        return ('ro/' + page) if self.lang == 'en' else ('../' + page)

    def head(self, page, title, desc, og='assets/img/panorama.jpg', still=''):
        en = page if self.lang == 'en' else '../' + page
        ro = 'ro/' + page if self.lang == 'en' else page
        preload = ''
        if still:  # the first picture a visitor sees starts loading before anything else
            m, d = self.a(f'assets/img/{still}-m-poster.webp'), self.a(f'assets/img/{still}-poster.webp')
            preload = (f'<link rel="preload" as="image" href="{m}" media="(max-width: 760px)" fetchpriority="high">'
                       f'<link rel="preload" as="image" href="{d}" media="(min-width: 761px)" fetchpriority="high">')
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
<script>(function(){{var h=document.documentElement,on='';h.classList.add('js');try{{on=localStorage.getItem('vyforo-motion')}}catch(e){{}}if(matchMedia('(prefers-reduced-motion: reduce)').matches&&on!=='on')h.classList.add('still')}})()</script>
<link rel="alternate" hreflang="en" href="{en}">
<link rel="alternate" hreflang="ro" href="{ro}">
<link rel="icon" href="{self.a('favicon.svg')}" type="image/svg+xml">
<link rel="apple-touch-icon" href="{self.a('apple-touch-icon.png')}">
{font_links(self.up)}{preload}
<link rel="stylesheet" href="{self.a('assets/css/site.css')}">
</head>
<body>
'''

    def header(self, page, cur='', solid=True):
        self.page = page
        t = self.t
        links = ''.join(f'<a href="{h}"{" aria-current=\"page\"" if h == cur else ""}>{n}</a>' for h, n in t['nav'])
        lang_link = f'<a class="lang" href="{self.other(page)}" hreflang="{t["switch_lang"]}" lang="{t["switch_lang"]}" data-lang="{t["switch_lang"]}" aria-label="{t["switch_label"]}">{t["switch"]}</a>'
        return f'''<header class="site-header{' solid' if solid else ''}">
<div class="wrap">
<a class="brand" href="index.html"><img src="{self.a('assets/img/vyforo-logo-white.svg')}" alt="{t['home_alt']}" width="178" height="26"></a>
<div class="head-right">{lang_link}<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">{t['menu']}</button></div>
<nav class="nav" id="nav" aria-label="Main">{links}<a class="btn" href="index.html#join">{t['join_cta']}</a></nav>
</div>
</header>
'''

    def foot(self, extra='', motion=False):
        t = self.t
        if motion:  # GSAP, for the parts tied to scrolling
            extra = ''.join(f'\n<script src="{self.a(f)}" defer></script>' for f in ('assets/js/vendor/gsap.min.js', 'assets/js/vendor/ScrollTrigger.min.js', 'assets/js/motion.js')) + extra
        links = ''.join(f'<a href="{h}">{n}</a>' for h, n in t['nav'])
        return f'''<footer class="site-footer">
<div class="wrap">
<div class="row">
<div><a class="brand" href="index.html"><img src="{self.a('assets/img/vyforo-logo-white.svg')}" alt="{t['home_alt']}" width="178" height="26"></a><p class="tagline">{t['motto']}</p></div>
<nav aria-label="Footer">{links}</nav>
</div>
<p class="fine">© <span data-year>2026</span> VYFORO · {t['foot_fine']}</p>
</div>
</footer>
{self.tabbar()}<div class="mist-veil" aria-hidden="true">{self.mist()}</div>
<script src="{self.a('assets/js/site.js')}" defer></script>{extra}
</body>
</html>
'''

    def tabbar(self):
        """Phones: the main places, always at the thumb."""
        t = self.t
        ic = {'index.html': '<path d="M3 11.5 12 4l9 7.5M6 10v9h12v-9"/>',
              'shop.html': '<path d="M9 4 4 6.5 6 11l2-1v10h8V10l2 1 2-4.500L15 4a3 3 0 0 1-6 0Z"/>',
              'backpack.html': '<path d="M9 6V5a3 3 0 0 1 6 0v1M6 11a5 5 0 0 1 5-5h2a5 5 0 0 1 5 5v9H6ZM9 20v-6h6v6"/>',
              'expeditions.html': '<path d="m3 19 6-11 4 7 2.500-4L21 19Z"/>',
              'about.html': '<path d="M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18ZM12 11v5M12 7.5v.5"/>'}
        names = {'index.html': t['tab_home'], 'backpack.html': t['tab_pack'], **dict(t['nav'])}
        here = 'about.html' if self.page == 'founder.html' else self.page  # the founder opens from About us
        return '<nav class="tabbar" aria-label="' + t['menu'] + '">' + ''.join(
            f'<a href="{h}"{" aria-current=\"page\"" if h == here else ""}><svg viewBox="0 0 24 24" aria-hidden="true">{p}</svg><span>{names[h]}</span></a>' for h, p in ic.items()) + '</nav>\n'

    def mist(self):
        return f'<img src="{self.a("assets/img/mist.webp")}" alt="" loading="lazy">'

    def clip(self, name, cls='', attrs='data-loop', phone=True, label='', w=1920, h=1080, lazy=True, still=True):
        """A still picture with a clip on top. site.js loads the clip only when it is close to the screen,
        the portrait version on phones; until it plays (or if it never does) the picture stays."""
        if not has(f'assets/video/{name}.mp4'):
            return ''
        v, vm = self.a(f'assets/video/{name}.mp4'), self.a(f'assets/video/{name}-m.mp4') if phone else ''
        out = ''
        if still:
            src = f'<source media="(max-width: 760px)" srcset="{self.a(f"assets/img/{name}-m-poster.webp")}">' if phone else ''
            load = 'loading="lazy"' if lazy else 'fetchpriority="high"'
            out = f'<picture>{src}<img src="{self.a(f"assets/img/{name}-poster.webp")}" alt="{label}" width="{w}" height="{h}" {load}></picture>'
        return f'<div class="clip {cls}">{out}<video data-src="{v}" data-src-m="{vm}" {attrs} muted playsinline preload="none" aria-hidden="true"></video></div>'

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
        return '<div class="cards">' + ''.join(f'<article class="card"><img src="{self.a("assets/img/" + i)}" alt="{al}" width="840" height="680" loading="lazy"><div class="body"><h3>{ti}</h3></div></article>' for i, al, ti in items) + '</div>'

    def write(self, name, html):
        d = OUT if self.lang == 'en' else OUT + 'ro/'
        os.makedirs(d, exist_ok=True)
        open(d + name, 'w', encoding='utf-8').write(html)

    # ---------------- pages ----------------
    def index(self):
        t, a = self.t, self.a
        html = self.head('index.html', t['home_title'], t['home_desc'], still='intro') + self.header('index.html', solid=False) + f'''<main data-rail>
<section class="gate" aria-label="VYFORO">
{self.gate_media()}
<div class="veil"></div>
<button type="button" class="motion-on">{t['motion_on']}</button>
<div class="inner">
<p class="kicker">{t['kicker']}</p>
<h1 class="sr-only">{t['h1_hidden']}</h1>
<img class="lockup" src="{a('assets/img/vyforo-lockup-white.svg')}" alt="" width="555" height="300">
<div class="actions">
<a class="btn" href="shop.html" data-gate>{t['enter']} <span class="arrow" aria-hidden="true"></span></a>
<a class="btn ghost" href="about.html">{t['read_story']}</a>
</div>
</div>
<a class="cue" href="#concept">{t['cue']}</a>
</section>

<section class="band" id="concept" data-rail-name="{t['idea']}">
<div class="wrap">
<p class="eyebrow">{t['idea']}</p>
<h2 style="margin-top:24px; max-width:900px">{t['idea_h']}</h2>
<p class="lead" style="margin-top:28px">{t['idea_p']}</p>
<ul class="principles">{''.join(f'<li><h3>{h}</h3><p>{p}</p></li>' for h, p in t['principles'])}</ul>
</div>
</section>

<section class="pano" aria-label="{t['pano_label']}">
<img src="{a('assets/img/panorama-bw.jpg')}" alt="{t['pano_alt']}" width="1920" height="820" loading="lazy">
<div class="wrap"><p class="display">{t['motto']}</p></div>
</section>

<section class="band winter" id="winter" data-rail-name="{t['winter']}">
<div class="wrap">
<div class="winter-head">
<p class="eyebrow">{t['winter']}</p>
<h2 style="margin-top:24px">{t['winter_h']}</h2>
<p class="lead" style="margin-top:24px">{t['winter_p']}</p>
</div>
<div class="winter-grid">
{self.clip('winter', 'strip', 'data-once', label=t['winter_video'])}
<img src="{a('assets/img/winter-sun.jpg')}" alt="{t['winter_alts'][1]}" width="1200" height="900" loading="lazy">
<img src="{a('assets/img/winter-clouds.jpg')}" alt="{t['winter_alts'][2]}" width="1200" height="900" loading="lazy">
</div>
</div>
</section>

<section class="band alt" id="range" data-rail-name="{t['range']}">
<div class="wrap">
<p class="eyebrow">{t['range']}</p>
<h2 style="margin-top:24px">{t['range_h']}</h2>
<div class="product">
<div class="ph"><img src="{a('assets/img/pack-concept.webp')}" alt="" width="733" height="880" loading="lazy"><p>{t['photo_soon']}</p></div>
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

<section class="story-band" id="story" data-rail-name="{t['story']}">
<img src="{a('assets/img/story-cairn.jpg')}" alt="" width="1440" height="900" loading="lazy">
<div class="wrap"><div class="col stack">
<p class="eyebrow">{t['story']}</p>
<h2>{t['story_h']}</h2>
<p class="lead">{t['story_teaser']}</p>
{self.quote()}
<a class="btn ghost" href="founder.html" style="align-self:flex-start">{t['full_story']}</a>
</div></div>
</section>

<section class="band alt" id="expeditions" data-rail-name="{t['journal']}">
<div class="wrap">
<p class="eyebrow">{t['journal']} · VYFORO 12</p>
<h2 style="margin-top:24px">{t['journal_h']}</h2>
<p class="lead" style="margin-top:24px">{t['ex_p']}</p>
<p class="peak-count"><b>0</b> {t['count']}</p>
<p class="ex-first">{t['ex_first']}</p>
{self.cards(3)}
<a class="btn ghost" href="expeditions.html" style="margin-top:40px">{t['open_journal']}</a>
</div>
</section>

<section class="band center" id="join" data-rail-name="{t['join_cta']}">
<div class="wrap" style="max-width:760px">
<h2>{t['join_h']}</h2>
<p class="lead" style="margin-top:24px">{t['join_p']}</p>
{self.signup(t['join_btn'], 'launch')}
</div>
</section>
</main>
''' + self.foot(motion=True)
        self.write('index.html', html)

    def gate_media(self):
        return self.clip('intro', 'intro', lazy=False) + self.clip('pass', 'pass', 'data-pass', still=False)

    def backpack(self):
        t, a = self.t, self.a
        html = self.head('backpack.html', t['bp_title'], t['bp_desc'], 'assets/img/pack/lake.jpg', 'pack/lake') + self.header('backpack.html', solid=False) + f'''<main>
<section class="page-hero pack-hero">
<div class="clip"><picture><source media="(max-width: 760px)" srcset="{a('assets/img/pack/lake-m-poster.webp')}"><img src="{a('assets/img/pack/lake-poster.webp')}" alt="" width="2200" height="1242" fetchpriority="high"></picture></div>
<div class="wrap">
<p class="eyebrow">{t['tag_first']}</p>
<h1>{t['pack_name']}</h1>
<p class="lead">{t['bp_lead']}</p>
<p class="concept">{t['tour_concept']}</p>
</div>
</section>

{self.tour()}
<section class="band">
<div class="wrap">
<div class="product" style="margin-top:0">
<div class="ph"><img src="{a('assets/img/pack-concept.webp')}" alt="" width="733" height="880" loading="lazy"><p>{t['photos_soon']}</p></div>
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

<section class="band center notify" id="notify">
{self.clip('hero-backpack')}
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
''' + self.foot(motion=True)
        self.write('backpack.html', html)

    def tour(self):
        """The backpack turns while you scroll (assets/js/motion.js). Without script or motion: a plain list."""
        import glob
        t, a = self.t, self.a
        pics = ('front', 'side', 'back', 'open', 'detail')
        steps = ''
        for i, (pic, (name, head, text, spots)) in enumerate(zip(pics, t['tour'])):
            dots = ''.join(f'<li class="{side}{" edge" if x >= 73 else ""}" style="left:{x}%;top:{y}%"><span>{lab}</span></li>' for x, y, side, lab in spots)
            steps += (f'<article class="tour-step" data-step="{i}" data-name="{name}">'
                      f'<div class="tour-pic"><img src="{a(f"assets/img/pack/{pic}.webp")}" alt="" width="900" height="1203" loading="lazy">{f"<ul class=\"spots\">{dots}</ul>" if dots else ""}</div>'
                      f'<div class="tour-text"><p class="eyebrow">{name}</p><h2>{head}</h2><p class="lead">{text}</p></div></article>\n')
        n = len(glob.glob(os.path.join(OUT, 'assets/img/pack/turn/*.webp')))
        turn = f' data-frames="{n}" data-src="{self.up}assets/img/pack/turn/" data-v="{version("assets/img/pack/turn/000.webp")}"' if n else ''
        return f'''<section class="tour" id="tour" aria-label="{t['tour_label']}"{turn}>
<div class="tour-stage">
<p class="tour-ghost" aria-hidden="true">20 L</p>
<div class="tour-track">
{steps}</div>
<p class="tour-hint">{t['swipe']}</p>
<canvas class="tour-turn" width="900" height="1203" aria-hidden="true"></canvas>
<p class="concept">{t['tour_concept']}</p>
</div>
</section>'''

    def depth(self):
        """Journal: photos that come towards you while you scroll."""
        t = self.t
        items = ''.join(f'<figure><img src="{self.a("assets/img/" + i)}" alt="{al}" width="840" height="680" loading="lazy"><figcaption>{ti}</figcaption></figure>' for i, al, ti in t['cards'][:10])
        return f'''<section class="depth" id="depth">
<div class="depth-stage">
<div class="depth-title"><p class="eyebrow">{t['journal']} · VYFORO 12</p><h1>{t['journal_h']}</h1><p class="lead">{t['jr_lead']}</p><p class="depth-hint">{t['jr_scroll']}</p></div>
<div class="depth-cam">{items}</div>
</div>
</section>'''

    def founder(self):
        """The founder's own page: the one place on the site that speaks as "I"."""
        t, a = self.t, self.a
        pic = lambda f, alt, cap, cls, w, h: f'<figure class="photo {cls}"><img src="{a("assets/img/founder/" + f)}" alt="{alt}" width="{w}" height="{h}" loading="lazy"><figcaption>{cap}</figcaption></figure>'
        peaks = ''.join(pic(f, al, cap, 'peak', 900, 1200) for f, al, cap in t['st_peaks'])
        html = self.head('founder.html', t['st_title'], t['st_desc'], 'assets/img/founder/hero-peleaga.jpg') + self.header('founder.html', 'about.html', solid=False) + f'''<main>
<section class="page-hero founder-hero">
<picture class="clip"><source media="(max-width: 760px)" srcset="{a('assets/img/founder/hero-peleaga-m.jpg')}"><img src="{a('assets/img/founder/hero-peleaga.jpg')}" alt="{t['st_hero_alt']}" width="1536" height="960" fetchpriority="high"></picture>
<div class="wrap">
<p class="eyebrow">{t['story']}</p>
<h1>{t['st_h1']}</h1>
</div>
</section>

<section class="band">
<div class="wrap founder-open">
<div class="article">{''.join(f'<p>{p}</p>' for p in t['st_p'])}
<h2>{t['st_pack_h']}</h2>
<p>{t['st_pack']}</p></div>
{pic('portrait.jpg', t['st_portrait_alt'], t['st_portrait_cap'], 'side', 900, 1200)}
</div>
</section>

<section class="band alt">
<div class="wrap founder-work">
{pic('trail.jpg', t['st_trail_alt'], t['st_trail_cap'], 'trail', 1428, 803)}
<div class="article"><h2>{t['st_work_h']}</h2>
<p>{t['st_work']}</p></div>
</div>
</section>

<section class="band">
<div class="wrap">
<div class="article"><h2>{t['st_ret_h']}</h2>
<p>{t['st_ret']}</p></div>
<div class="peaks">{peaks}</div>
<p class="ex-first">{t['st_before']}{t['st_before_p']}</p>
<div class="founder-quote">{self.quote()}</div>
</div>
</section>

<section class="band alt">
<div class="wrap about-two">
<div class="article"><h2>{t['st_name_h']}</h2><p>{t['st_name']}</p></div>
<div class="article"><h2>{t['st_next_h']}</h2><p>{t['st_next']}</p>
<p style="margin-top:32px"><a class="btn" href="index.html#join">{t['follow']}</a></p></div>
</div>
</section>
</main>
''' + self.foot()
        self.write('founder.html', html)

    def expeditions(self):
        t = self.t
        items = ''.join(f'<li><h3>{h}</h3><p>{p}</p></li>' for h, p in t['rp_items'])
        html = self.head('expeditions.html', t['jr_title'], t['jr_desc'], 'assets/img/journal-herd.jpg') + self.header('expeditions.html', 'expeditions.html') + f'''<main>
{self.depth()}
<section class="band alt">
<div class="wrap">
<p class="peak-count"><b>0</b> {t['count']}</p>
<p class="ex-first" style="margin-bottom:64px">{t['ex_first']}</p>
<h2>{t['rp_h']}</h2>
<ul class="principles four">{items}</ul>
<p class="ex-first">{t['rp_sig']}</p>
</div>
</section>
<section class="band gallery">
<div class="wrap">
<h2>{t['ex_photos']}</h2>
{self.cards()}
</div>
</section>
</main>
''' + self.foot(motion=True)
        self.write('expeditions.html', html)

    def about(self):
        t, a = self.t, self.a
        steps = ''.join(f'<li><span class="step-n">{i:02d}</span><h3>{h}</h3><p>{p}</p></li>' for i, (h, p) in enumerate(t['ab_steps'], 1))
        html = self.head('about.html', t['ab_title'], t['ab_desc'], 'assets/img/summit-light.jpg') + self.header('about.html', 'about.html', solid=False) + f'''<main>
<section class="page-hero">
<div class="clip"><img src="{a('assets/img/summit-light.jpg')}" alt="{t['ab_alt']}" width="1600" height="1000" fetchpriority="high"></div>
<div class="wrap">
<p class="eyebrow">{t['ab_eyebrow']}</p>
<h1>{t['ab_h']}</h1>
<p class="lead">{t['ab_mission']}</p>
</div>
</section>

<section class="band">
<div class="wrap">
<p class="eyebrow">{t['ab_how']}</p>
<ul class="principles four steps">{steps}</ul>
</div>
</section>

<section class="band alt">
<div class="wrap about-two">
<div class="stack"><p class="eyebrow">{t['ab_now']}</p><p class="lead">{t['ab_now_p']}</p></div>
<div class="stack"><p class="eyebrow">{t['ab_quality']}</p><p class="lead">{t['ab_quality_p']}</p></div>
</div>
</section>

<section class="story-band">
<img src="{a('assets/img/founder-trail.jpg')}" alt="" width="900" height="1200" loading="lazy">
<div class="wrap"><div class="col stack">
<p class="eyebrow">{t['ab_founder']}</p>
<h2>{t['story_h']}</h2>
<p class="lead">{t['ab_founder_p']}</p>
{self.quote()}
<a class="btn ghost" href="founder.html" style="align-self:flex-start">{t['ab_founder_btn']}</a>
</div></div>
</section>

<section class="band center">
<div class="wrap" style="max-width:760px">
<h2>{t['join_h']}</h2>
<p class="lead" style="margin-top:24px">{t['join_p']}</p>
{self.signup(t['join_btn'], 'about')}
</div>
</section>
</main>
''' + self.foot()
        self.write('about.html', html)

    def survey(self):
        """The questionnaire for people who go to the mountains (Romanian only, not in the menu)."""
        a = self.a
        html = f'''<!doctype html>
<html lang="ro">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Chestionar · VYFORO</title>
<meta name="description" content="Ajută-ne să facem echipament de munte mai bun: 10 pagini scurte despre ce te-a încurcat, ce ți-a lipsit și ce iei cu tine.">
<meta name="robots" content="noindex">
<meta property="og:title" content="Chestionar VYFORO">
<meta property="og:description" content="Ajută-ne să facem echipament de munte mai bun. Cam 7 minute.">
<meta property="og:image" content="{a('assets/img/panorama.jpg')}">
<meta name="theme-color" content="#13161A">
<link rel="icon" href="{a('favicon.svg')}" type="image/svg+xml">
<link rel="apple-touch-icon" href="{a('apple-touch-icon.png')}">
{font_links(self.up)}
<link rel="stylesheet" href="{a('assets/css/site.css')}">
<link rel="stylesheet" href="{a('assets/css/survey.css')}">
</head>
<body>
<main class="sv" id="survey" data-endpoint="{SURVEY_ENDPOINT}">
<div class="sv-top"><div class="wrap"><a href="index.html"><img src="{a('assets/img/vyforo-logo-white.svg')}" alt="VYFORO, prima pagină" width="150" height="22"></a><span class="sv-count" aria-live="polite"></span></div><div class="sv-bar" aria-hidden="true"><i></i></div></div>
<div class="sv-stage"><noscript><p class="sv-intro">Chestionarul are nevoie de JavaScript ca să funcționeze.</p></noscript></div>
<input class="hp" id="sv-hp" type="text" tabindex="-1" autocomplete="off" aria-hidden="true">
</main>
<script src="{a('assets/js/survey.js')}" defer></script>
</body>
</html>
'''
        self.write('chestionar.html', html)

    def moved(self, old, new):
        """An old address that sends visitors (and search engines) to the page that replaced it."""
        t = self.t
        html = f'''<!doctype html>
<html lang="{self.lang}">
<head>
<meta charset="utf-8">
<title>{t['moved']} · VYFORO</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{new}">
<meta http-equiv="refresh" content="0; url={new}">
<script>location.replace('{new}' + location.hash)</script>
</head>
<body><p><a href="{new}">{t['moved']}</a></p></body>
</html>
'''
        self.write(old, html)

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
<section class="shop" id="shop" data-arrive data-mode="duo" data-gender="f" data-cat="">
<div class="stage" id="stage">
{self.clip('shop-bg', 'bg', lazy=False)}
<div class="shade"></div>
<div class="cam" id="cam">
<div class="podium" id="podium"><div class="podium-in"><i></i><i></i><b></b></div></div>
{self.mannequins()}
</div>
</div>
<div class="duo">
<h1>{t['sh_h']}</h1>
<div class="duo-pick" role="group" aria-label="{t['mannequin']}">
<button type="button" class="btn" data-pick="f">{t['women']}</button>
<button type="button" class="btn" data-pick="m">{t['men']}</button>
</div>
</div>
<div class="solo">
<div class="shop-controls">
<button type="button" class="back-duo" data-pick="">{t['both']}</button>
<div class="seg" role="group" aria-label="{t['mannequin']}">
<button type="button" data-pick="f" aria-pressed="true">{t['women']}</button>
<button type="button" data-pick="m" aria-pressed="false">{t['men']}</button>
</div>
<div class="chips" role="group" aria-label="{t['category']}">{chips}</div>
</div>
<aside class="shop-panel" aria-live="polite">
<p class="tag" id="pStatus">{t['sh_status']}</p>
<h2 id="pName">{t['sh_name']}</h2>
<p id="pText">{t['sh_text']}</p>
<div class="shots" id="pShots" hidden><p class="shots-h">{t['shots_h']}</p><div class="shots-row" id="pShotRow"></div></div>
<div id="pAction"><a class="btn" href="index.html#join">{t['follow']}</a></div>
<div class="step-nav"><button type="button" id="pPrev" aria-label="{t['prev']}"></button><span id="pCount"></span><button type="button" id="pNext" aria-label="{t['next']}"></button></div>
</aside>
<p class="spin-hint">{t['spin']}</p>
<p class="note">{t['sh_note']}</p>
</div>
<dialog class="viewer" id="viewer" aria-label="{t['viewer']}">
<div class="viewer-track" id="vTrack"></div>
<div class="viewer-bar"><p class="viewer-cap" id="vCap" aria-live="polite"></p>
<div class="viewer-nav"><button type="button" id="vPrev" aria-label="{t['shot_prev']}"></button><span id="vCount"></span><button type="button" id="vNext" aria-label="{t['shot_next']}"></button></div></div>
<button type="button" class="viewer-close" id="vClose" aria-label="{t['close']}"></button>
</dialog>
{self.shots()}
</section>
</main>
''' + self.foot(f'\n<script src="{a("assets/js/shop.js")}" defer></script>')
        self.write('shop.html', html)

    def shots(self):
        """the close-ups of each piece (build/shop_gallery.py), in this page's language"""
        import json
        g = json.load(open(os.path.join(OUT, 'build', 'shop_gallery.json'), encoding='utf-8'))
        i = 0 if self.lang == 'en' else 1
        out = {p: {k: [dict(src=self.a('assets/img/gallery/' + x['src']), w=x['w'], h=x['h'], cap=x['cap'][i]) for x in v] for k, v in per.items()} for p, per in g.items()}
        open_ = self.t['shots_open']
        return f'<script>window.SHOP_SHOTS={json.dumps(out, ensure_ascii=False)};window.SHOP_SHOTS_OPEN={json.dumps(open_, ensure_ascii=False)};</script>'

    def mannequins(self):
        import glob, hashlib, json
        sp = json.load(open(os.path.join(OUT, 'build', 'shop_photo.json'), encoding='utf-8'))
        names = dict(self.t['cats'])
        cx, cy, cw, ch = sp['crop']
        place = f'style="left:{cx}px;top:{cy}px;width:{cw}px;height:{ch}px"'
        fig = lambda n: self.a(f'assets/img/figures/{n}.webp')
        out = ''
        for g in 'fm':
            w, h = sp[g]['size']
            hits = ''.join(f'<span class="hit" data-part="{k}" style="left:{x}px;top:{y}px;width:{bw}px;height:{bh}px"></span>' for k, (x, y, bw, bh) in sp[g]['boxes'].items())
            spots = dict(bala=(655, 235, 'r'), pack=(512, 455, 'l'), jacket=(705, 560, 'r'), gloves=(425, 872, 'l'), pants=(690, 1080, 'r'), boots=(500, 1425, 'l'))
            marks = ''.join(f'<button type="button" class="mark {sd}" data-part="{k}" style="left:{x}px;top:{y}px"><i></i><span>{names[k]}</span></button>' for k, (x, y, sd) in spots.items())
            out += (f'<div class="pfig" data-g="{g}" style="width:{w}px;height:{h}px">'
                    f'<img class="front" src="{fig(g + "-front")}" alt="" {place} fetchpriority="high">'
                    f'<img class="back" data-src="{fig(g + "-back")}" alt="" {place}>'
                    f'<canvas class="turn" width="480" height="1100" {place}></canvas>'
                    f'<img class="dim df" src="{fig(g + "-front-dim")}" alt="" {place}><img class="dim db" data-src="{fig(g + "-back-dim")}" alt="" {place}>'
                    f'<img class="lit" alt=""><img class="lit" alt="">{hits}{marks}</div>')

        def ver(pattern):
            return '?v=' + hashlib.sha1(b''.join(open(f, 'rb').read() for f in sorted(glob.glob(os.path.join(OUT, pattern))))).hexdigest()[:8]
        sp = dict(sp, pieces=self.up + 'assets/img/pieces/', pieces_v=ver('assets/img/pieces/*.webp'),
                  turn=self.up + 'assets/img/turn/', turn_v=ver('assets/img/turn/*/*.webp'), masks=self.up + 'assets/img/masks/', masks_v=ver('assets/img/masks/*.png'))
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
<link rel="apple-touch-icon" href="/vyforo-site/apple-touch-icon.png">
{font_links('/vyforo-site/')}
<link rel="stylesheet" href="/vyforo-site/assets/css/site.css{version('assets/css/site.css')}">
</head>
<body>
<main><section class="band center"><div class="wrap">
<img src="/vyforo-site/assets/img/vyforo-logo-white.svg" alt="VYFORO" width="219" height="32" style="margin:0 auto 48px">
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
    p.index(); p.backpack(); p.founder(); p.expeditions(); p.about(); p.contact(); p.shop()
    p.moved('story.html', 'founder.html'); p.moved('journal.html', 'expeditions.html')
Page('ro').survey()
Page('en').moved('chestionar.html', 'ro/chestionar.html')
Page('ro').notfound()
print('Site built: 14 pages in English and Romanian, plus 4 old addresses that forward.')
