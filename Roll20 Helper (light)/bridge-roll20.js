/* MF1 Roll20 Helper: bridge on the Roll20 game page (extension side). Passes the builder's requests, which bg.js
   relays here, to helper.js in the page, and the answers back. It reads and changes nothing itself.
   The panel's two questions to the extension (link, settings) go the other way. */
chrome.runtime.onMessage.addListener((msg, sender, reply) => {
  if (!msg || msg.to !== 'roll20') return;
  if (msg.cmd === 'toggle') { window.postMessage({ pf1h: 'toggle' }, '*'); reply({ ok: true }); return; }
  const id = 'r' + Math.random().toString(36).slice(2) + Date.now();
  const done = out => { window.removeEventListener('message', on); clearTimeout(t); reply(out); };
  const on = e => { const m = e.data; if (e.source === window && m && m.pf1h === 'reply' && m.id === id) done({ ok: m.ok, data: m.data, error: m.error, code: m.code }); };
  const t = setTimeout(() => done({ ok: false, error: 'Roll20 did not answer in time. Reload the Roll20 tab (F5) and try again.' }), 120000);
  window.addEventListener('message', on);
  window.postMessage({ pf1h: 'cmd', id, cmd: msg.cmd, data: msg.data }, '*');
  return true; // answer comes later
});
window.addEventListener('message', e => {
  const m = e.data; if (e.source !== window || !m || m.pf1h !== 'ext' || !['link', 'settings'].includes(m.cmd)) return;
  try { chrome.runtime.sendMessage({ to: 'bg', cmd: m.cmd }, out => { if (!chrome.runtime.lastError && out && out.ok && m.cmd === 'link') window.postMessage({ pf1h: 'link', files: out.data.files }, '*'); }); } catch (err) { /* the helper was reloaded: this tab needs F5 */ }
});
/* The live link (link.js) keeps its state in the extension's storage: get, set and del, only under its own names. "url" is
   the address of the builder's copy in this folder. */
const LINK_KEY = /^(links|env|link(S|B|Bio|M|Ev)?:.+)$/;
window.addEventListener('message', async e => {
  const m = e.data; if (e.source !== window || !m || m.pf1h !== 'store') return;
  const answer = o => window.postMessage(Object.assign({ pf1h: 'stored', id: m.id }, o), '*');
  try {
    if (m.op === 'url') return answer({ val: chrome.runtime.getURL('builder.html') });
    const keys = m.op === 'set' ? Object.keys(m.val) : [].concat(m.key); if (!keys.every(k => LINK_KEY.test(k))) throw new Error('unknown name');
    if (m.op === 'get') return answer({ val: (await chrome.storage.local.get(m.key))[m.key] });
    if (m.op === 'set') await chrome.storage.local.set(m.val); else if (m.op === 'del') await chrome.storage.local.remove(keys);
    answer({});
  } catch (err) { answer({ error: String(err && err.message || err) }); }
});
