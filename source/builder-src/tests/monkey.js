// A player who clicks, picks and types at random, on odd characters (weird-maker.js): nothing they do may stop the builder.
// After every step: no error, and the screen is there. A failure prints the character's number and the last steps.
// Usage: node tests/monkey.js "<page.html>" [--count=12] [--from=1] [--steps=250] [--part=1/4]
const path = require('path'), fs = require('fs');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
const opt = (k, d) => (process.argv.find(a => a.startsWith(`--${k}=`)) || `=${d}`).split('=')[1];
const url = 'file://' + path.resolve(process.argv[2]), [part, parts] = opt('part', '1/1').split('/').map(Number), from = +opt('from', 1), count = +opt('count', 12), steps = +opt('steps', 250);
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] }); let done = 0; const found = new Map();
  for (let seed = from; seed < from + count; seed++) {
    if (seed % parts !== part - 1) continue;
    const context = await browser.newContext({ viewport: { width: seed % 3 ? 1400 : 400, height: 850 } }), page = await context.newPage(); page.on('dialog', d => d.accept().catch(() => { }));
    await page.addInitScript(() => { window.print = () => { }; window.open = () => null; delete window.showDirectoryPicker; HTMLAnchorElement.prototype.click = function () { if (!this.download && !this.href) this.dispatchEvent(new MouseEvent('click', { bubbles: true, cancelable: true })); }; HTMLInputElement.prototype.showPicker = () => { };
      window.MONKEY_ERRORS = []; addEventListener('error', e => MONKEY_ERRORS.push(String((e.error && e.error.stack) || e.message))); addEventListener('unhandledrejection', e => MONKEY_ERRORS.push('promise: ' + String((e.reason && e.reason.stack) || e.reason))); });
    await page.goto(url); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button')); await page.addScriptTag({ content: fs.readFileSync(path.join(__dirname, 'weird-maker.js'), 'utf8') });
    const bad = await page.evaluate(async ([seed, steps]) => {
      let s = seed * 104729; const rnd = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }, pick = a => a[Math.floor(rnd() * a.length)];
      const out = [], trail = [], TYPED = ['', '0', '1', '3', '-5', '12', '99999', '2.5', 'abc', '1d6+2', '<b>x', 'Fire', 'Longsword', 'Power Attack', "O'Neil \"Q\"", '  ', '+2', 'ac dodge +1'];
      const name = el => { const d = Object.entries(el.dataset || {}).map(([k, v]) => `${k}=${String(v).slice(0, 30)}`).join(' '); return `${el.tagName.toLowerCase()}${el.id ? '#' + el.id : ''} [${d}] "${(el.textContent || '').trim().slice(0, 25)}"`; };
      const errors = what => { while (MONKEY_ERRORS.length) out.push({ msg: MONKEY_ERRORS.shift(), trail: [...trail.slice(-6), what] }); };
      if (seed % 4) { WEIRD.only(seed, seed % 4 === 1 ? 'gambit' : seed % 4 === 2 ? 'creatures' : ''); render(); await new Promise(r => setTimeout(r, 30)); } MONKEY_ERRORS.length = 0;
      for (let i = 0; i < steps && out.length < 8; i++) {
        const shown = [...document.querySelectorAll('button, select, input, textarea, a, summary, [data-act], [role=button]')].filter(el => !el.disabled && el.type !== 'file' && el.offsetParent && !/^https?:/.test(el.getAttribute('href') || '') && !el.closest('[inert]'));
        const front = shown.filter(el => el.closest('.on, dialog, #rule, #sheet')), el = pick(front.length && rnd() < .5 ? front : shown); if (!el) { out.push({ msg: 'nothing to click', trail: trail.slice(-6) }); break; }
        let what = name(el);
        if (el.tagName === 'SELECT') { el.focus(); const o = pick([...el.options].filter(o => !o.disabled)); if (!o) continue; el.value = o.value; what += ' = ' + o.value; for (const t of ['input', 'change']) el.isConnected && el.dispatchEvent(new Event(t, { bubbles: true })); }
        else if (el.tagName === 'TEXTAREA' || el.tagName === 'INPUT' && !/^(checkbox|radio|button|submit|color|range)$/.test(el.type)) {
          el.focus(); const list = el.list && [...el.list.options], v = list && list.length && rnd() < .7 ? pick(list).value : pick(TYPED); el.value = v; what += ' typed ' + v; for (const t of ['input', 'change']) el.isConnected && el.dispatchEvent(new Event(t, { bubbles: true })); if (rnd() < .2 && el.isConnected) el.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', bubbles: true, cancelable: true })); }
        else { el.focus && el.focus(); el.dispatchEvent(new MouseEvent('click', { bubbles: true, cancelable: true })); }
        if (i % 6 === 5) await new Promise(r => setTimeout(r, 15)); errors(what); trail.push(what);
        if (!document.getElementById('view').innerHTML) { out.push({ msg: 'the screen is empty', trail: trail.slice(-6) }); break; }
      }
      await new Promise(r => setTimeout(r, 300)); errors('(waiting)'); return out;
    }, [seed, steps]).catch(e => [{ msg: 'page gone: ' + e.message.slice(0, 200), trail: [] }]);
    done++; for (const b of bad) { const k = b.msg.split('\n').slice(0, 4).map(x => x.trim()).join(' < '); found.set(k, (found.get(k) || 0) + 1); if (found.get(k) === 1) console.log(`FAIL character ${seed}: ${k}\n     after ${b.trail.join('\n      then ')}`); }
    await context.close();
  }
  console.log(`monkey: ${done} characters, ${done * steps} steps, ${found.size} kinds of failure`); await browser.close(); process.exit(found.size ? 1 : 0);
})();
