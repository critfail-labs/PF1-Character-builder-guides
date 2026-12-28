# Releasing a new builder version

The checklist for putting a finished builder version on the owner's PC, and in the Give to Friends folder and zip. The public GitHub copy is updated with each release too (section 6). It brings together what earlier releases learned the hard way. Build and test steps are in README.md.

## 0. Rules that apply to every step

- **Ask first, on one card.** Nothing is copied to, moved on or deleted from the PC, without the owner's OK on a decision card (button card, not a question in a message). One card should cover the whole PC release: copy, archive, Give to Friends and zip.
- **GitHub is updated with each release** (the owner asked for it again on 2026-12-26). Only the MathFinder edition goes there, made as section 6 says.
- **Never overwrite an older version.** New versions go next to old ones; old ones move to an archive folder.
- **No personal names** in anything that leaves the project: builder page, source, comments, Roll20 Helper, homebrew packs, READMEs, guide PDFs (check the PDF metadata too). Credits say Critical Fail Labs.
- **Saves carry over.** Players' character files live in their own folder, so a new version never touches them. Every version must still open older saves (see "Old saves always open" in README.md).

## 1. Finish the build

1. All patches for the version are merged into the work copy (`character-builder/v0.NN-work/`).
2. Version bumped in all three places (README.md, Build).
3. Built (full build or splice, README.md), and no stray files left in `src/` or the folder (`*.orig`, screenshots, scratch scripts).
   Then the light edition: `splice.py <the new page> . "<name> light.html" --light`, and `tests/editions.js <page> <light page>`.
4. Every test suite passes on the final page, and the run.js numbers match the last version or the difference is explained in CHANGELOG.md.
5. CHANGELOG.md has the version's entry; the README's file table lists any new `src/` file.
6. Name check: search the page, source, helper and packs for personal names.
7. The final page and source sit in project files `character-builder/v0.NN/` (page + `source/`). The work folder can stay as it is.

## 2. Copy to the PC (after the OK)

PC folder: `Reference files\Claude\Character Builder\` (inside the folder that is already approved). Layout and naming are in that folder's README.md.

1. **Archive the old version first.** Copy the previous page into `Archived Character Builder\` with its guide links pointed one folder up (`guidePdf` prefix `../`), and its source folder into `source\Archived Source\`.
2. Copy the new page to the top level and to `Give to Friends\`, and the source to `source\character-builder-v0.NN\`.
3. **Every release:** the light page goes beside the normal one, and into its own copy of the helper as `builder.html` (folder `Roll20 Helper (light)`; only one of the two helpers may be switched on in Chrome). Copy the finished page to `Roll20 Helper\builder.html` (the helper shows it over the Roll20 sheet; an old copy there would not match the builder). If the Roll20 Helper changed: archive the old helper folder, then replace `Roll20 Helper\` at the top level and in `Give to Friends\`, and remake `Roll20 Helper.zip`.
4. If the homebrew folder (packs, themes, the two HOW TO files) changed: copy it next to the builder in both places. Players' own pack files are never overwritten.
5. Update the top-level `README.md` (folder index) and `Give to Friends\READ ME FIRST.txt` with the new version's name and features.
6. Check every copied file's hash (md5) against project files.
7. The old version's page at the top level and in `Give to Friends\`, and its old source folder, should go. The folder tools can't delete or move files; either use a Remote Control session on the PC to move them into a dated `Removed old copies <date>\` folder, or list them for the owner to delete.

Device tool facts learned along the way:

- `device_commit_files` refuses to overwrite a file it hasn't seen this session: stage the file first (`device_stage_files`) and pass its `mtimeMs` as `expectedMtimeMs`.
- A file copied from project files can be at most 25 MB, so the ~40 MB Give to Friends.zip has to be made on the PC itself.

## 3. The phone app in Give to Friends

The Android app is made from the same page and source, so every release has a matching one. How to build and test it: project files `character-builder-android/source/README.md`.

1. Build the app from the final page with the next build number, run its tests, and keep the same signing key (an app signed with another key can't update the installed one).
2. Check the finished file for anything personal: `python3 -I character-builder-android/source/check_personal.py <app.apk> <signing folder> <builder source> <names to look for>` (it also opens the page's packed text and every guide PDF, and makes sure the signing key isn't inside).
3. Put it in `Give to Friends\Phone App (Android)\`, with only the current version in there. **The `signing/` folder never goes to the PC folder, the zip or GitHub.**
4. The app is over the 25 MB copy limit: send it in parts (make_parts.py) and join them on the PC (`join-app.ps1`, made next to the parts, checks the result's hash).
5. `READ ME FIRST.txt`: the file name in "On an Android phone" has the version in it. Keep the install steps.

## 4. Remake Give to Friends.zip

`Give to Friends\` holds the current builder page, `Roll20 Helper\`, the homebrew folder, `Phone App (Android)\`, the four guide folders (PDFs at the top, `Guide Data\` JSON inside) and `READ ME FIRST.txt`. About 360 files, 80 MB zipped.

1. Make the zip on the PC with a Remote Control session (PowerShell `System.IO.Compression.ZipFile`), from the `Give to Friends\` folder, with only the current builder page and the current phone app in it.
2. Delete the old zip. If that isn't possible, rename it `Give to Friends (old - delete me).zip`.
3. Check the new zip's file count and that it opens.

## 5. The how-to guide

If the release changes anything the newcomer how-to PDF shows (project files `builder-how-to-guide/`, rebuild steps in `source/NOTES.md`), update it: new screenshots, fill in any "Coming soon" boxes the release delivers, new version number. Archive the old PDF on the PC like a builder page.

## 6. GitHub: the MathFinder (OGL) edition

The public repository holds only the OGL edition, named **MathFinder**, and only current editions. Do this after the release is final.

Making the edition (tools in project files `ogl-temp/tools/`, notes in `ogl-temp/REVIEW.md`):

1. `make_public.py <version folder> <filtered ref> <class guides> <prestige guides> <out>` builds the rules data with the original names, then replaces names in the data and in the source with the same rules, adds the license link and assembles the page.
2. New third-party material: check its license and add its Section 15 line with `make_license.py`.
3. Run `check_names.py` on the page and the source. A new setting name goes into `pi-map.json`; then build again.
4. Run the test suites on the public page. Tests that look for left-out material (Jungle Lord, Sword-Devil, Warlord, radium weapons) or that type an old name fail there on purpose.
5. Open characters made in the version that is public now: nothing may lose a class, feat or item.

What goes up:

- The page (`MathFinder Character Builder.html`), the four guide folders, `Homebrew/`, `Roll20 Helper/` and `Roll20 Helper.zip`, `OGL.txt`, `docs/`, `source/` and the README.
- `MathFinder-Character-Builder.zip`, the same things in one folder for players. **Its name and place must stay the same**: people share the link to it. Keep it under GitHub's 100 MB per file.
- A guide that gets a new file name breaks links to it from outside: say so to whoever keeps those links.
- The phone app's `signing/` folder never goes there.

## 7. After the release

- Patch notes for players (what's new, in plain words) go in the release text and the owner's Discord post, which the owner makes.
- Record in project memory: the version, where it is (project files, PC, Give to Friends, zip; GitHub) and anything left for the owner to do (old files to delete).
