/**
 * Checklist CERMAT ČJ – UČITELSKÝ PŘEHLED
 * Propisuje hodnocení učitele z listu „Hodnocení učitele“
 * do checklistů jednotlivých žáků (sloupec G = barva, H = poznámka).
 *
 * JEDNORÁZOVÉ NASTAVENÍ (na počítači):
 * 1. Vlož tento kód do Rozšíření → Apps Script a ulož.
 * 2. Nahoře vyber funkci „nastavit“ a klikni na Spustit.
 * 3. Povol přístup (Google se zeptá na oprávnění k tabulkám).
 * Hotovo – od teď se každá změna na listu propíše žákovi sama.
 */

var LIST_HODNOCENI = 'Hodnocení učitele';
var LIST_ZACI = 'Žáci';
var PRVNI_RADEK = 6;      // první řádek s položkami
var POSLEDNI_RADEK = 103; // poslední řádek s položkami
var PRVNI_SLOUPEC = 4;    // sloupec D = barva prvního žáka
var SLOUPEC_BARVA_ZAK = 7;     // sloupec G v souboru žáka
var SLOUPEC_POZNAMKA_ZAK = 8;  // sloupec H v souboru žáka

/** Spusť jednou ručně: vytvoří automatické propisování. */
function nastavit() {
  var ss = SpreadsheetApp.getActive();
  ScriptApp.getProjectTriggers().forEach(function (t) {
    if (t.getHandlerFunction() === 'propsatZmenu') ScriptApp.deleteTrigger(t);
  });
  ScriptApp.newTrigger('propsatZmenu').forSpreadsheet(ss).onEdit().create();
  SpreadsheetApp.getUi().alert('Hotovo. Hodnocení se teď bude propisovat žákům automaticky.');
}

/** Menu v tabulce. */
function onOpen() {
  SpreadsheetApp.getUi().createMenu('Checklist')
    .addItem('Odeslat hodnocení všem žákům znovu', 'odeslatVse')
    .addToUi();
}

/** Volá se automaticky při každé úpravě. */
function propsatZmenu(e) {
  var sheet = e.range.getSheet();
  if (sheet.getName() !== LIST_HODNOCENI) return;
  var r0 = Math.max(e.range.getRow(), PRVNI_RADEK);
  var r1 = Math.min(e.range.getLastRow(), POSLEDNI_RADEK);
  var c0 = Math.max(e.range.getColumn(), PRVNI_SLOUPEC);
  var c1 = e.range.getLastColumn();
  if (r0 > r1 || c0 > c1) return;

  var odkazy = nactiOdkazy_(e.source);
  // po žácích: index žáka -> seznam sloupců
  var zaci = {};
  for (var c = c0; c <= c1; c++) {
    var k = Math.floor((c - PRVNI_SLOUPEC) / 2);
    (zaci[k] = zaci[k] || []).push(c);
  }
  Object.keys(zaci).forEach(function (k) {
    var url = odkazy[k];
    if (!url) return;
    var cil = SpreadsheetApp.openByUrl(url).getSheetByName('Checklist');
    zaci[k].forEach(function (c) {
      var jePoznamka = (c - PRVNI_SLOUPEC) % 2 === 1;
      var hodnoty = sheet.getRange(r0, c, r1 - r0 + 1, 1).getValues();
      cil.getRange(r0, jePoznamka ? SLOUPEC_POZNAMKA_ZAK : SLOUPEC_BARVA_ZAK, hodnoty.length, 1)
         .setValues(hodnoty);
    });
  });
}

/** Pošle celé hodnocení všem žákům (např. po přidání nového žáka). */
function odeslatVse() {
  var ss = SpreadsheetApp.getActive();
  var sheet = ss.getSheetByName(LIST_HODNOCENI);
  var odkazy = nactiOdkazy_(ss);
  var pocet = POSLEDNI_RADEK - PRVNI_RADEK + 1;
  odkazy.forEach(function (url, k) {
    if (!url) return;
    var data = sheet.getRange(PRVNI_RADEK, PRVNI_SLOUPEC + 2 * k, pocet, 2).getValues();
    SpreadsheetApp.openByUrl(url).getSheetByName('Checklist')
      .getRange(PRVNI_RADEK, SLOUPEC_BARVA_ZAK, pocet, 2).setValues(data);
  });
  SpreadsheetApp.getUi().alert('Hodnocení bylo odesláno všem žákům.');
}

function nactiOdkazy_(ss) {
  return ss.getSheetByName(LIST_ZACI).getRange('B2:B31').getValues()
    .map(function (r) { return String(r[0]).trim(); });
}
