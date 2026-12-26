/* MF1 Roll20 Helper: bridge on the MF1 Character Builder page (a file on your computer). It tells the builder this
   helper is installed and passes the builder's Roll20 requests (list characters, back one up, load a file) to bg.js.
   It only answers pages that are the builder (they carry <meta name="pf1-builder">). */
(() => {
  if (!document.querySelector('meta[name="pf1-builder"]')) return;
  document.documentElement.dataset.pf1Roll20Helper = chrome.runtime.getManifest().version;
  window.addEventListener('message', e => {
    const m = e.data; if (e.source !== window || !m || m.pf1h !== 'req') return;
    const answer = out => window.postMessage({ ok: out.ok, data: out.data, error: out.error, code: out.code, pf1h: 'res', id: m.id }, '*');
    try {
      chrome.runtime.sendMessage({ to: 'bg', cmd: m.cmd, tab: m.tab, data: m.data }, out => {
        if (chrome.runtime.lastError) return answer({ ok: false, error: 'The MF1 Roll20 Helper did not answer (' + chrome.runtime.lastError.message + '). Reload this page and try again.' });
        answer(out || { ok: false, error: 'No answer from the MF1 Roll20 Helper.' });
      });
    } catch (err) { answer({ ok: false, code: 'reload', error: 'The MF1 Roll20 Helper was updated or turned off. Reload this page (F5).' }); }
  });
  // a linked Roll20 sheet changed, or another builder wrote to it (link.js)
  chrome.storage.onChanged.addListener((ch, area) => { if (area !== 'local') return; for (const [k, c] of Object.entries(ch)) if (k.startsWith('linkEv:') && c.newValue) window.postMessage({ pf1h: 'linkEvent', id: k.slice(7), rev: c.newValue.rev }, '*'); });
})();
