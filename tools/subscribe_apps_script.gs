/**
 * GR newsletter – registrace k odběru (Google Apps Script web app)
 * Nasazení (účet CNSC / S. Černý):
 *  1. Vytvořte Google tabulku „GR newsletter – odběratelé“ s listem „odberatele“ a záhlavím:
 *     ts | email | org | role | lists | lang | source | ip_hash
 *  2. Rozšíření → Apps Script → vložte tento soubor, doplňte SHEET_ID.
 *  3. Nasadit → Nová nasazení → typ „Webová aplikace“, spustit jako „já“, přístup „Kdokoli“ → zkopírujte URL.
 *  4. URL vložte do tools/data/gr_data.json → meta.subscribeUrl a znovu sestavte hub (build_hub.py).
 * Hub posílá POST (application/x-www-form-urlencoded) s poli email, org, role, lists, lang, source, ts; odpověď se nečte (no-cors).
 * Tabulka je jediné místo s e-maily (registr odběratelů CNSC); radar nic neukládá. Odhlášení řeší mailingový nástroj.
 */
var SHEET_ID = 'DOPLNIT';
var SHEET_NAME = 'odberatele';

function doPost(e) {
  try {
    var p = (e && e.parameter) || {};
    var email = String(p.email || '').trim().toLowerCase();
    if (!/^[^@\s]+@[^@\s]+\.[a-z]{2,}$/i.test(email)) return out({ ok: false, error: 'email' });
    var sh = SpreadsheetApp.openById(SHEET_ID).getSheetByName(SHEET_NAME);
    var rows = sh.getDataRange().getValues();
    for (var i = 1; i < rows.length; i++) {           // one row per address: update lists/lang instead of duplicating
      if (String(rows[i][1]).toLowerCase() === email) {
        sh.getRange(i + 1, 5, 1, 2).setValues([[String(p.lists || ''), String(p.lang || '')]]);
        sh.getRange(i + 1, 1).setValue(new Date());
        return out({ ok: true, updated: true });
      }
    }
    sh.appendRow([new Date(), email, String(p.org || '').slice(0, 200), String(p.role || '').slice(0, 40), String(p.lists || '').slice(0, 200), String(p.lang || '').slice(0, 2), String(p.source || 'hub').slice(0, 20), '']);
    return out({ ok: true });
  } catch (err) {
    return out({ ok: false, error: String(err) });
  }
}

function doGet() { return out({ ok: true, service: 'GR newsletter subscription' }); }

function out(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
