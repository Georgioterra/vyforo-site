/**
 * VYFORO questionnaire: receives the answers from chestionar.html and writes each one as a row
 * in a Google Sheet called "VYFORO – Răspunsuri chestionar", in the Drive of whoever sets it up.
 *
 * Setting it up, once (about 3 minutes):
 *  1. Go to https://script.google.com, choose "New project", delete what is there and paste this file.
 *  2. Choose the function "setup" at the top and press Run. Google asks for permission: allow it.
 *     The sheet is created in your Drive.
 *  3. Deploy > New deployment > type "Web app". Execute as: Me. Who has access: Anyone. Deploy.
 *  4. Copy the "Web app URL" (it ends in /exec) and send it to Claude: it goes into the page.
 *
 * Nothing else is read or sent anywhere: the script only adds rows to that one sheet.
 */
const COLUMNS = [
  ['trimis', 'Trimis'],
  ['frecventa', 'Cât de des ajunge pe munte'],
  ['activitati', 'Ce face pe munte'],
  ['anotimpuri', 'Anotimpuri'],
  ['probleme', 'Probleme cu echipamentul'],
  ['dezamagire', 'Piesa care l-a dezamăgit'],
  ['in_plus', 'Ce ar fi vrut în plus'],
  ['rucsac_conteaza', 'Ce contează la rucsacul de o zi'],
  ['rucsac_volum', 'Volumul folosit'],
  ['materiale', 'Materiale'],
  ['acc_vara', 'Accesorii vara'],
  ['acc_iarna', 'Accesorii iarna'],
  ['acc_vreme_rea', 'Accesorii pe vreme rea'],
  ['marci', 'Mărci și de ce'],
  ['pret_rucsac', 'Preț rucsac 20 L'],
  ['pret_geaca', 'Preț geacă'],
  ['brand_nou', 'Ce l-ar convinge la un brand nou'],
  ['site', 'Ce vrea pe site'],
  ['varfuri', 'Vârfuri recomandate'],
  ['croiala', 'Croială'],
  ['marime', 'Mărime geacă'],
  ['prototip', 'Testează prototipuri'],
  ['expeditie', 'Vine în expediție'],
  ['expeditie_unde', 'Unde ar merge'],
  ['expeditie_iarna', 'Experiență iarna'],
  ['nume', 'Nume'],
  ['email', 'Email sau telefon'],
  ['altceva', 'Altceva'],
  ['limba', 'Limba paginii'],
];

function setup() {
  const props = PropertiesService.getScriptProperties();
  if (props.getProperty('SHEET_ID')) return;
  const ss = SpreadsheetApp.create('VYFORO – Răspunsuri chestionar');
  const sh = ss.getSheets()[0];
  sh.setName('Răspunsuri');
  sh.appendRow(COLUMNS.map((c) => c[1]));
  sh.setFrozenRows(1);
  sh.getRange(1, 1, 1, COLUMNS.length).setFontWeight('bold');
  props.setProperty('SHEET_ID', ss.getId());
}

function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const data = JSON.parse(e.postData.contents || '{}');
    const sh = SpreadsheetApp.openById(PropertiesService.getScriptProperties().getProperty('SHEET_ID')).getSheets()[0];
    // plain text only, never a formula: a cell that starts with = + - @ gets a leading apostrophe
    const clean = (v) => { const s = String(v == null ? '' : v).slice(0, 5000); return /^[=+\-@]/.test(s) ? "'" + s : s; };
    sh.appendRow(COLUMNS.map((c) => clean(data[c[0]])));
    return ContentService.createTextOutput('ok');
  } finally {
    lock.releaseLock();
  }
}
