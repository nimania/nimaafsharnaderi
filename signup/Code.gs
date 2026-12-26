/** ثبت عضوهای «نامه» در یک Google Sheet خصوصی. راهنمای نصب: signup/README.md */
var COLS = ['created_at', 'updated_at', 'email', 'name', 'who', 'topics', 'other_topic', 'social', 'paper', 'address', 'phone', 'consent', 'status',
  'instagram', 'telegram', 'x', 'youtube', 'facebook', 'linkedin', 'site', 'province', 'city', 'street', 'postal_code']; // ستون تازه فقط به انتها اضافه شود
var LIMITS = { email: 254, name: 100, who: 300, topics: 600, other_topic: 200, social: 800, paper: 5, address: 500, phone: 30,
  instagram: 100, telegram: 100, x: 100, youtube: 100, facebook: 100, linkedin: 100, site: 200, province: 40, city: 80, street: 300, postal_code: 20 };

/** یک بار از داخل ویرایشگر اجرا شود؛ شیت خصوصی را می‌سازد. */
function setup() {
  var p = PropertiesService.getScriptProperties();
  if (!p.getProperty('SHEET_ID')) {
    var ss = SpreadsheetApp.create('نامه | فهرست خصوصی اعضا');
    ss.getSheets()[0].setName('Members').appendRow(COLS);
    ss.getSheets()[0].setFrozenRows(1);
    p.setProperty('SHEET_ID', ss.getId());
  }
  console.log(SpreadsheetApp.openById(p.getProperty('SHEET_ID')).getUrl());
}

function clean_(v, n) { return String(v || '').replace(/[\u0000-\u001f]+/g, ' ').trim().slice(0, n); }
function cell_(v) { return /^[=+\-@]/.test(v) ? "'" + v : v; }
function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }

function doGet() { return json_({ ok: true }); }

function doPost(e) {
  var lock = LockService.getScriptLock();
  try {
    var p = (e && e.parameter) || {};
    if (p.website) return json_({ ok: true });
    var d = {};
    Object.keys(LIMITS).forEach(function (k) { d[k] = clean_(p[k], LIMITS[k]); });
    d.email = d.email.toLowerCase();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(d.email) || !d.topics || p.consent !== 'yes') return json_({ ok: false, code: 'INVALID' });
    if (d.paper !== 'yes') ['address', 'phone', 'province', 'city', 'street', 'postal_code'].forEach(function (k) { d[k] = ''; });
    d.consent = 'yes'; d.status = 'new';
    lock.waitLock(20000);
    var id = PropertiesService.getScriptProperties().getProperty('SHEET_ID');
    var sh = SpreadsheetApp.openById(id).getSheetByName('Members');
    if (sh.getLastColumn() < COLS.length) sh.getRange(1, 1, 1, COLS.length).setValues([COLS]);
    var now = new Date().toISOString(), last = sh.getLastRow(), row = 0;
    d.created_at = now; d.updated_at = now;
    if (last > 1) {
      var emails = sh.getRange(2, 3, last - 1, 1).getValues();
      for (var i = 0; i < emails.length; i++) if (String(emails[i][0]).replace(/^'/, '') === d.email) row = i + 2;
    }
    if (row) d.created_at = sh.getRange(row, 1).getValue();
    sh.getRange(row || last + 1, 1, 1, COLS.length).setValues([COLS.map(function (c) { return cell_(d[c]); })]);
    return json_({ ok: true });
  } catch (err) {
    console.error(String(err));
    return json_({ ok: false, code: 'ERROR' });
  } finally { try { lock.releaseLock(); } catch (x) {} }
}
