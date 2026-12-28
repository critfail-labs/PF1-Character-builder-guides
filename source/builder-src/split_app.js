/* The app code in a few scripts instead of one: node split_app.js < [source files as a JSON list] > [scripts as a JSON list].
   A browser reads several scripts of 300 KB quicker than one of 2.4 MB (a slow computer: 0.1 s of the start). The first holds every
   function that stands at the top level, so that they are all there, as in one script, before any of the rest runs; then the
   rest in file order. */
const { Script } = require('vm'), SCRIPTS = 8, files = JSON.parse(require('fs').readFileSync(0, 'utf8')), functions = [], rest = [];
const whole = text => { try { new Script(text); return true; } catch (e) { return false; } };
for (const text of files) {
  const lines = text.split('\n'), keep = [];
  for (let i = 0; i < lines.length; i++) {
    if (!/^(async )?function[ *]/.test(lines[i])) { keep.push(lines[i]); continue; }
    let end = i; while (end < lines.length && !((end === i || /^\}/.test(lines[end])) && whole(lines.slice(i, end + 1).join('\n')))) end++; // on one line, or up to a line that starts with }
    if (end === lines.length) { keep.push(lines[i]); continue; } // not a function of its own (text in a string or comment)
    functions.push(lines.slice(i, end + 1).join('\n')); i = end;
  }
  rest.push(keep.join('\n'));
}
// Two of one name: the later one would quietly replace the other
const seen = new Set(), twice = [...functions, ...rest.join('\n').split('\n')].map(t => (/^(?:async )?(?:function[ *]+|const |let |class )(\w+)/.exec(t) || [])[1]).filter(n => n && (seen.has(n) || !seen.add(n)));
if (twice.length) { console.error('Two top-level names alike: ' + twice.join(', ')); process.exit(1); }
const out = [functions.join('\n')], most = rest.join('').length / SCRIPTS; let cur = '';
for (const text of rest) { cur += text + '\n'; if (cur.length > most) { out.push(cur); cur = ''; } }
process.stdout.write(JSON.stringify([...out, cur].map(s => '"use strict";\n' + s)));
