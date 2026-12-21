/* ---------- start-up ----------
   Runs last (file name sorts after every numbered file), so every module, view and panel is defined before the first
   render: the saved character (or the sample bard) opens, then the sheet and the opening bar if they were open. */
const LAST = load();
C = LAST || loadTemplate('Bard', 0, 0);
if (tab === 'sheet') { tab = 'start'; SHEET.open = true; } // old links to the Sheet tab open the sheet
if (!D.classes[C.cls]) C = blankFor(CLASSES[0]);
render();
if (SHEET.open) setSheet(true);
if (LAST) showStartBar(LAST);
document.getElementById('ncls').textContent = CLASSES.length;
document.body.classList.toggle('plain', plainMode()); // Plain mode hides the guide-builds menu item (70-views.js)
