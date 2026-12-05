/**
 * Checklist CERMAT ČJ – zápis historie změn semaforu.
 * Při každé změně barvy ve sloupci E listu „Checklist“ zapíše
 * do skrytého listu „Historie“: datum a čas, kód, téma,
 * předchozí barvu a novou barvu.
 */
function onEdit(e) {
  var sheet = e.range.getSheet();
  if (sheet.getName() !== 'Checklist') return;

  var COLOR_COL = 5;   // sloupec E
  var FIRST_ROW = 6;   // první řádek s položkami
  if (e.range.getColumn() > COLOR_COL || e.range.getLastColumn() < COLOR_COL) return;

  var log = e.source.getSheetByName('Historie');
  if (!log) return;

  var single = e.range.getNumRows() === 1 && e.range.getNumColumns() === 1;
  var now = new Date();
  var rows = [];
  for (var r = Math.max(e.range.getRow(), FIRST_ROW); r <= e.range.getLastRow(); r++) {
    var code = sheet.getRange(r, 1).getValue();
    if (!code || String(code).indexOf('-') < 0) continue;   // přeskočí nadpisy oblastí
    var topic = sheet.getRange(r, 3).getValue();
    var newColor = sheet.getRange(r, COLOR_COL).getValue() || '(smazáno)';
    var oldColor = single ? (e.oldValue || '') : '';
    if (oldColor === newColor) continue;
    rows.push([now, code, topic, oldColor, newColor]);
  }
  if (rows.length) {
    log.getRange(log.getLastRow() + 1, 1, rows.length, 5).setValues(rows);
  }
}
