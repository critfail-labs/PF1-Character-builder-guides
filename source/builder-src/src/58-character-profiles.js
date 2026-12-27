/* ---------- character profiles: what belongs to one character of the Gambit table ----------
   Picked under Campaign settings (74-character-profiles-view.js). A profile holds what the game gave that character alone: ritual
   powers, boons, items, a soul kind. They are in gambit-characters.json, built into the page beside the homebrew packs, and changed
   with tools/character_profile.py. Without that file there are no profiles and no menu.
     { id, name, powers: [extra power (57-custom-powers.js) + at], entries: [homebrew pack entry], picks: { entry id: what was picked },
       removed: [ids of powers, entries and picks that were taken back],
       plan: builds that fill in what is still open (58-character-plans.js) }
       id   never changes, so the name can
       at   raised when a power is changed: a character who has the older one gets the new one
   Entries become a pack of the profile (profilePacks) that only its character sees, and all of them are switched on; picks are for
   homebrew that everyone can see, like the soul kind.
   The character keeps C.profile = { id, got: { 'p:power id': at, 'h:entry id': 1 } }. profileSync() runs at every render and compares
   got with the profile, so a character saved with an older builder gets what is new as soon as it is open in this one. What the player
   takes off stays off (it is in got). What an older builder doesn't know yet stays as it is. */
const PROFILES_SCHEMA = 'pf1-characters/1';
const profileList = () => { const f = hbBuiltIn().characters; return f && f.schema === PROFILES_SCHEMA && Array.isArray(f.characters) ? f.characters : []; };
/** The profile of a character; undefined when none is picked, the Gambit rules are off or this builder doesn't have it. */
const profileOf = (c = C) => c.gambit && c.profile && c.profile.id ? profileList().find(p => p.id === c.profile.id) : undefined;
const profileIds = p => [...(p.entries || []).map(e => e.id), ...Object.keys(p.picks || {})];
/** The profiles' own homebrew as packs (hbSources, 56-homebrew-packs.js). */
const profilePacks = () => profileList().filter(p => (p.entries || []).length).map(p => ({ schema: HB_SCHEMA, id: 'profile-' + p.id, pack: `Gambit: ${p.name}`, requires: 'gambit', profile: p.id, entries: p.entries }));
/** From a save: only what the field can hold. */
function cleanProfile(x) {
  const id = safeId(x && x.id), got = {}; if (!id) return null;
  for (const [k, v] of Object.entries(x.got && typeof x.got === 'object' ? x.got : {})) if (/^[ph]:/.test(k) && safeId(k.slice(2))) got[k] = plainInt(v, 1, 9999);
  const fill = cleanFill(x.fill); return fill ? { id, got, fill } : { id, got }; // fill: 58-character-plans.js
}

/** What a profile gives: [{ key, id, n, has(), give(), drop() }]. */
function profileItems(p) {
  return [...(p.powers || []).map(x => ({ key: 'p:' + x.id, id: x.id, n: x.n, at: x.at || 1, has: () => powersHeld().some(o => o.id === x.id), give: () => profilePower(x), drop: () => powerDrop(x.id) })),
    ...profileIds(p).map(id => ({ id, e: HBP.byId.get(id) })).filter(x => x.e).map(({ id, e }) => ({ key: 'h:' + id, id, n: e.n, at: 1, has: () => hbIsOn(e), drop: () => hbToggle(id, false),
      give: () => { hbToggle(id, true); if (e.type !== 'trait') C.homebrew[id] = Object.assign({}, (p.picks || {})[id], C.homebrew[id], { on: true }); } }))];
}
/** Gives a power. One of the same name that the player typed in before makes room for it, with its uses of today. */
function profilePower(x) {
  for (const o of powersHeld().filter(o => o.id !== x.id && lc(o.n.trim()) === lc(x.n.trim()))) { const used = C.used[powerKey(o)]; powerDrop(o.id); if (used) C.used[powerKey(x)] = used; }
  powerSave(x);
}
/** Brings the open character up to date with its profile. Returns { fresh, changed, gone }: names, or null when nothing was new. */
function profileSync() {
  const p = profileOf(); if (!p) return null;
  hbSync(); const got = C.profile.got, news = { fresh: [], changed: [], gone: [] };
  for (const it of profileItems(p)) { const was = got[it.key]; if (was >= it.at) continue;
    if (!was || it.has()) { it.give(); (was ? news.changed : news.fresh).push(it.n); } // changed, but the player took it off: it stays off
    got[it.key] = it.at; }
  for (const id of p.removed || []) { const pow = powersHeld().find(x => x.id === id), e = HBP.byId.get(id);
    if (got['p:' + id]) { delete got['p:' + id]; if (pow) { powerDrop(id); news.gone.push(pow.n); } }
    if (got['h:' + id]) { delete got['h:' + id]; if (e && hbIsOn(e)) { hbToggle(id, false); news.gone.push(e.n); } } }
  return news.fresh.length || news.changed.length || news.gone.length ? news : null;
}
/** Takes everything of the profile off again and forgets it. */
function profileLeave() {
  const p = profileOf(); if (p) for (const it of profileItems(p)) if (C.profile.got[it.key] && it.has()) it.drop();
  C.profile = null;
}
/** Picks a profile ('' = none). A character without a name of its own takes the profile's. */
function profileChoose(id) {
  const was = profileOf(), p = profileList().find(x => x.id === id); profileLeave(); if (!p) return;
  C.profile = { id, got: {} }; const n = (C.name || '').trim(); if (!n || /^New /.test(n) || (was && n === was.name)) C.name = p.name;
}
/** A new build for the same character: the profile, the ritual paths and the soul jars stay, and profileSync() gives everything in it again. */
function keepProfile(c, old) { if (old && old.gambit && old.profile) { c.profile = { id: old.profile.id, got: {} }; c.souls = cleanSouls(old.souls); } return c; }
