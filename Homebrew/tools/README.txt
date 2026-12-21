make_packs.py rebuilds the built-in packs (source/homebrew.json) and the two Gambit pack files.
  1. Stage Gambit-Home-Rules.pdf, then: pdftotext Gambit-Home-Rules.pdf raw.txt
  2. python3 -I souls.py raw.txt souls.json      (soul kinds R0040-R0052, verbatim)
  3. python3 -I make_packs.py <homebrew.json with the items> souls.json <new homebrew.json> <pack folder>
     (the items are read from the first file: from v0.18 on, take them from the "Gambit: homebrew items" pack, or keep a v0.17 homebrew.json)
