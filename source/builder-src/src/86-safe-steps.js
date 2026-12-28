/* ---------- a step that never breaks the builder ----------
   Every change ends in render(). When a rule fails on the changed character, the player must not be left with a screen that no
   longer follows and a character that fails again at every click. So render() keeps the text of the last character that was drawn,
   and when drawing fails it goes back to that one, says so, and adds a frustration note (91-frustrations.js) with what went wrong.
   renderNow() (70-views.js) is the same without this: for code that has to know, such as opening a kept character
   (86-safe-start.js) or a character that comes from a linked Roll20 sheet (89-roll20-link.js), which must never be mixed up with
   the one before. Tests see a step that was undone as a page error. */
const STEP = { good: '' }; // the text of the last character that was drawn

function render() { try { renderNow(); } catch (e) { if (e.message === TOO_EARLY) whenRead(render); else stepBack(e); } } // too early: 00-blocks.js

function stepBack(error) {
  if (!STEP.good) throw error; // nothing was drawn yet
  const undone = JSON.stringify(C) !== STEP.good;
  const again = change => { try { C = readSaved(STEP.good); change(); renderNow(); return true; } catch (e) { return false; } };
  if (!again(() => { }) && !again(() => { tab = 'start'; setSheet(false, false); })) throw error;
  frusAdd(`The builder ran into a mistake of its own${undone ? ' and undid a step' : ''}: ${error.message}`, 'blocker');
  showRule(`<h3>${undone ? 'That step was undone' : 'That could not be shown'}</h3><p>The builder ran into a mistake of its own. ${undone ? 'Your last change was taken back, and everything before it is still here.' : 'Your character is unchanged.'}</p>
    <p>It is in your frustration notes now, so you can send it along with "Export my notes".</p><p class="small">${esc(error.message)}</p>`);
  reportError(error);
}
