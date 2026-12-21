# Releasing a new builder version

The checklist for putting a finished builder version on the owner's PC, in the Give to Friends folder and zip, and on GitHub. It brings together what earlier releases learned the hard way. Build and test steps are in README.md.

## 0. Rules that apply to every step

- **Ask first, on one card.** Nothing is copied to, moved on or deleted from the PC, and nothing is pushed to GitHub, without the owner's OK on a decision card (button card, not a question in a message). One card should cover the whole PC release: copy, archive, Give to Friends and zip. GitHub gets its own card.
- **Never overwrite an older version.** New versions go next to old ones; old ones move to an archive folder.
- **No personal names** in anything that leaves the project: builder page, source, comments, Roll20 Helper, homebrew packs, READMEs, guide PDFs (check the PDF metadata too). Credits say Critical Fail Labs.
- **Saves carry over.** Players' character files live in their own folder, so a new version never touches them. Every version must still open older saves (see "Old saves always open" in README.md).

## 1. Finish the build

1. All patches for the version are merged into the work copy (`character-builder/v0.NN-work/`).
2. Version bumped in all three places (README.md, Build).
3. Built (full build or splice, README.md), and no stray files left in `src/` or the folder (`*.orig`, screenshots, scratch scripts).
4. Every test suite passes on the final page, and the run.js numbers match the last version or the difference is explained in CHANGELOG.md.
5. CHANGELOG.md has the version's entry; the README's file table lists any new `src/` file.
6. Name check: search the page, source, helper and packs for personal names.
7. The final page and source sit in project files `character-builder/v0.NN/` (page + `source/`). The work folder can stay as it is.

## 2. Copy to the PC (after the OK)

PC folder: `Reference files\Claude\Character Builder\` (inside the folder that is already approved). Layout and naming are in that folder's README.md.

1. **Archive the old version first.** Copy the previous page into `Archived Character Builder\` with its guide links pointed one folder up (`guidePdf` prefix `../`), and its source folder into `source\Archived Source\`.
2. Copy the new page to the top level and to `Give to Friends\`, and the source to `source\character-builder-v0.NN\`.
3. If the Roll20 Helper changed: archive the old helper folder, then replace `Roll20 Helper\` at the top level and in `Give to Friends\`, and remake `Roll20 Helper.zip`.
4. If the homebrew folder (packs, themes, the two HOW TO files) changed: copy it next to the builder in both places. Players' own pack files are never overwritten.
5. Update the top-level `README.md` (folder index) and `Give to Friends\READ ME FIRST.txt` with the new version's name and features.
6. Check every copied file's hash (md5) against project files.
7. The old version's page at the top level and in `Give to Friends\`, and its old source folder, should go. The folder tools can't delete or move files; either use a Remote Control session on the PC to move them into a dated `Removed old copies <date>\` folder, or list them for the owner to delete.

Device tool facts learned along the way:

- `device_commit_files` refuses to overwrite a file it hasn't seen this session: stage the file first (`device_stage_files`) and pass its `mtimeMs` as `expectedMtimeMs`.
- A file copied from project files can be at most 25 MB, so the ~40 MB Give to Friends.zip has to be made on the PC itself.

## 3. Remake Give to Friends.zip

`Give to Friends\` holds the current builder page, `Roll20 Helper\`, the homebrew folder, the four guide folders (PDFs at the top, `Guide Data\` JSON inside) and `READ ME FIRST.txt`. About 340 files, 40 MB zipped.

1. Make the zip on the PC with a Remote Control session (PowerShell `System.IO.Compression.ZipFile`), from the `Give to Friends\` folder, with only the current builder page in it.
2. Delete the old zip. If that isn't possible, rename it `Give to Friends (old - delete me).zip`.
3. Check the new zip's file count and that it opens.

## 4. The how-to guide

If the release changes anything the newcomer how-to PDF shows (project files `builder-how-to-guide/`, rebuild steps in `source/NOTES.md`), update it: new screenshots, fill in any "Coming soon" boxes the release delivers, new version number. Archive the old PDF on the PC like a builder page.

## 5. GitHub: the MathFinder (OGL) edition

The public repository holds only the OGL edition, named **MathFinder**, never the original MathFinder-named files, and only current editions. Push only after its own card.

Making the edition (tools in project files `ogl-temp/`, start at `REVIEW.md`):

1. `python3 -I ogl-temp/tools/scrub_tree.py <version>/source <out>`: names (MathFinder → MathFinder, MF1 → MF1, setting names → "Hidden ..." stand-ins), Product Identity and non-OGC text out. Lower-case `pf1` ids are kept so saves open in both editions.
2. `python3 -I ogl-temp/tools/patch_builder.py <out>/template.html ogl-temp/tools/license/license.json`: License button, OGL text and Section 15.
3. By hand: name the Roll20 sheets "Roll20 official sheet" and "Community sheet" (the scrub turns them into Roll20's official sheet).
4. `build_data.py` with `ogl-temp/source/builder-ref` and guide folders rebuilt as one subfolder per guide (symlinks to the package's `Guide Data` JSON), then `assemble.py`.
5. Run the tests (`race-feats.js` fails only on one scrubbed id: expected). Roll20 Helper copy: MF1 → MF1 in its names.
6. Name check again, and check that no new rules text slipped in that isn't Open Game Content (setting names, FAQ text).

What goes up:

- Repo top level: the page, the four guide folders, `Roll20 Helper/` and `Roll20 Helper.zip` (paths promised to the how-to guide, so keep them), `OGL.txt`, `docs/`, `source/`, and the README (`readme-update` copy for the repo).
- **A GitHub release** with one asset, `MathFinder-Character-Builder.zip`: one folder, `MathFinder Character Builder`, with the page under a fixed name (`MathFinder Character Builder.html`, no version number), the guide folders, the homebrew folder and `Roll20 Helper/`. The link `https://github.com/critfail-labs/PF1-Character-builder-guides/releases/latest/download/MathFinder-Character-Builder.zip` then always gives the newest version, so the how-to guide and posts never need new links.
- Updating, for players: download the same link, unzip, drag the new folder over the old one and choose Replace, then click the reload arrow on the Roll20 Helper's card in `chrome://extensions`.

Sessions here can't change repository settings (rename, visibility) or create repositories; the owner does those on GitHub.

## 6. After the release

- Patch notes for players (what's new, in plain words) go in the release text and the owner's Discord post, which the owner makes.
- Record in project memory: the version, where it is (project files, PC, Give to Friends, zip, GitHub) and anything left for the owner to do (old files to delete).
