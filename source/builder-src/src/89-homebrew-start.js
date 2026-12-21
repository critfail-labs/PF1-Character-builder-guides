/* Homebrew packs at start-up (56-homebrew-packs.js). Here, after 85-saves.js, because the folder link uses its IDB and FOLDER_OK. */
// Built-in and remembered packs at once; the folder as soon as the browser allows it.
{ const st = hbStore(); HBP.dirName = st.dirName; HBP.at = st.at; hbRefresh(); }
hbLoadFolder(false);
// Chrome asks again for the folder after a restart; the first click on the page asks (one prompt, then it reads).
addEventListener('pointerdown', function hbAsk() { if (HBP.need) { removeEventListener('pointerdown', hbAsk, true); hbLoadFolder(true); } }, true);
// Coming back to the tab reads the folder again, so a pack dropped into it shows up without reopening the page.
document.addEventListener('visibilitychange', () => { if (!document.hidden && HBP.dirName && !HBP.need && Date.now() - HBP.at > 2000) hbLoadFolder(false); });
