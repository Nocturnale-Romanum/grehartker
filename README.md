# grehartker

A St. Gall neume font for GregorioTeX (NABC), redrawn solely after the Hartker Antiphonary
(St. Gallen, Stiftsbibliothek, Cod. Sang. 390–391), and approximately usable to render NABC
files originally transcribed with gregall.

## Contents

- `grehartker.sfd`: FontForge source of the font. Each glyph's comment gives the page and box of
  the Hartker excerpt used as its reference, at the common scale of 10 font units per e-codices
  pixel. The `gregall` layer is the compatibility template. The background images themselves are
  not included.
- `fonds.tsv`: manifest of the background images (glyph, Hartker page and box, image position
  and scale), from which they can be rebuilt identically from e-codices.
- `LICENSE.md`: licence.

## Tools and method --- AI use disclosure

Claude was used to:
- perform computer vision on the Hartker manuscript to find specific neumes
- keep track of which neumes were found in Hartker, which shapes were traced, etc.
- make sheets of all copies of a given neume for Matthias to pick one to trace around
- populate the SFD file with backgrounds from Hartker according to Matthias' choices
- populate the SFD file with references to already traced shapes (e.g. sc = pu + pu + vi)
- write quality checks

Claude was not used to:
- select which individual neume from Hartker was to be used as the reference for glyph tracing
- trace shapes
- arrange references to shapes into glyphs (e.g. placement of pu, pu and vi to form sc)
- correct the font in order to pass quality checks
- generally, perform any creative or artistic work

The tools (choice of exemplars, import, alignment, metric checks, TTF generation), the working
data and the method are in this repository, as a Claude Code skill:
`.claude/skills/grehartker/` (`SKILL.md`, `docs/methode.md`).
