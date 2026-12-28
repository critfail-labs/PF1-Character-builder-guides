/* MF1 Roll20 Helper: background. Carries the builder's requests to the open Roll20 game tab(s) and back.
   "list" asks every open Roll20 game; the other requests go to the tab the builder names. Clicking the helper's
   toolbar icon on a Roll20 game opens or closes the MF1 Helper panel there. */
const ROLL20 = ['https://app.roll20.net/editor', 'https://app.roll20.net/editor/*'];
const toTab = (tab, cmd, data) => chrome.tabs.sendMessage(tab, { to: 'roll20', cmd, data })
  .catch(() => ({ ok: false, code: 'reload', error: 'That Roll20 tab was opened before the helper was turned on or updated. Reload the Roll20 tab (F5), wait for the game to load, then try again.' }));

chrome.runtime.onMessage.addListener((msg, sender, reply) => {
  if (!msg || msg.to !== 'bg') return;
  (async () => {
    if (msg.cmd === 'ping') return { ok: true, data: { version: chrome.runtime.getManifest().version } };
    // the Roll20 panel asks whether the builder (a file on this computer) can reach the helper, and opens the page with that switch
    if (msg.cmd === 'link') return { ok: true, data: { files: await chrome.extension.isAllowedFileSchemeAccess() } };
    if (msg.cmd === 'settings') { await chrome.tabs.create({ url: 'chrome://extensions/?id=' + chrome.runtime.id }); return { ok: true }; }
    const tabs = (await chrome.tabs.query({ url: ROLL20 })).filter(t => !/\/editor\/(character|popout)/.test(t.url || '')); // popped-out sheets have no game data
    if (!tabs.length) return { ok: false, code: 'no-tab', error: 'No Roll20 game is open. Open your game in another tab, wait for it to load, then try again.' };
    if (msg.cmd === 'list') {
      const games = await Promise.all(tabs.map(async t => Object.assign({ tab: t.id }, await toTab(t.id, 'list'))));
      const ok = games.filter(g => g.ok);
      if (!ok.length) return { ok: false, code: games[0].code, error: games[0].error };
      return { ok: true, data: ok.map(g => Object.assign({ tab: g.tab }, g.data)) };
    }
    if (!tabs.some(t => t.id === msg.tab)) return { ok: false, error: 'That Roll20 tab was closed. Open your game again and try again.' };
    return toTab(msg.tab, msg.cmd, msg.data);
  })().then(reply, e => reply({ ok: false, error: String(e && e.message || e) }));
  return true;
});
chrome.action.onClicked.addListener(tab => { if (tab.url && tab.url.startsWith('https://app.roll20.net/editor')) chrome.tabs.sendMessage(tab.id, { to: 'roll20', cmd: 'toggle' }).catch(() => { }); });
