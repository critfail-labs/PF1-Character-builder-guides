/* MF1 Roll20 Helper: bridge on the Roll20 game page (extension side). Passes the builder's requests, which bg.js
   relays here, to helper.js in the page, and the answers back. It reads and changes nothing itself. */
chrome.runtime.onMessage.addListener((msg, sender, reply) => {
  if (!msg || msg.to !== 'roll20') return;
  if (msg.cmd === 'toggle') { window.postMessage({ pf1h: 'toggle' }, '*'); reply({ ok: true }); return; }
  const id = 'r' + Math.random().toString(36).slice(2) + Date.now();
  const done = out => { window.removeEventListener('message', on); clearTimeout(t); reply(out); };
  const on = e => { const m = e.data; if (e.source === window && m && m.pf1h === 'reply' && m.id === id) done({ ok: m.ok, data: m.data, error: m.error }); };
  const t = setTimeout(() => done({ ok: false, error: 'Roll20 did not answer in time. Reload the Roll20 tab (F5) and try again.' }), 120000);
  window.addEventListener('message', on);
  window.postMessage({ pf1h: 'cmd', id, cmd: msg.cmd, data: msg.data }, '*');
  return true; // answer comes later
});
