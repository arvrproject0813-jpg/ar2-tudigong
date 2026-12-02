/**
 * AR-2 Tudigong's Neighborhood · P12 feedback → Google Sheet
 *
 * Setup (once, about 2 minutes):
 *   1. Open the feedback Sheet → Extensions → Apps Script.
 *   2. Delete what is there, paste this whole file, click Save.
 *   3. Deploy → New deployment → type "Web app".
 *        Execute as: Me        Who has access: Anyone
 *      Click Deploy and allow access when Google asks.
 *   4. Copy the Web app URL (it ends in /exec) into js/config.js → FEEDBACK_URL.
 *
 * After editing this script later: Deploy → Manage deployments → ✎ → Version: New version → Deploy
 * (the /exec URL stays the same).
 *
 * The app sends one JSON object per Submit (text/plain, so the browser needs no CORS preflight):
 *   { rating, ratingWords, comment, lang, badges, stops, sentences, device, screen, version }
 */

var SHEET_NAME = '';           // '' = the first tab; or type the tab's name
var MAX_LEN = 1000;            // longest text kept in one cell

function doPost(e) {
  var lock = LockService.getScriptLock();
  try {
    lock.waitLock(10000);
    var d = JSON.parse((e && e.postData && e.postData.contents) || '{}');
    var rating = Math.round(Number(d.rating));
    if (!(rating >= 1 && rating <= 5)) return reply({ ok: false, error: 'rating must be 1-5' });

    var ss = SpreadsheetApp.getActiveSpreadsheet();
    var sh = SHEET_NAME ? ss.getSheetByName(SHEET_NAME) : ss.getSheets()[0];
    var time = Utilities.formatDate(new Date(), 'Asia/Taipei', 'yyyy-MM-dd HH:mm:ss');
    sh.appendRow([
      time,
      rating,
      clean(d.ratingWords),
      clean(d.comment),
      clean(d.lang),
      clean(d.badges),
      clean(d.stops),
      clean(d.sentences),
      clean(d.device),
      clean(d.screen),
      clean(d.version)
    ]);
    return reply({ ok: true });
  } catch (err) {
    return reply({ ok: false, error: String(err) });
  } finally {
    try { lock.releaseLock(); } catch (x) {}
  }
}

// Open the /exec URL in a browser to check the deployment works.
function doGet() {
  return reply({ ok: true, app: 'AR-2 Tudigong feedback', time: new Date().toISOString() });
}

// Text only, cut to MAX_LEN, and never read as a formula (= + - @ at the start).
function clean(v) {
  if (v === undefined || v === null) return '';
  var s = Array.isArray(v) ? v.join(' | ') : String(v);
  s = s.replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F]/g, '').slice(0, MAX_LEN);
  return /^[=+\-@\t\r]/.test(s) ? "'" + s : s;
}

function reply(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
