# Licensing of grehartker

This repository contains material under three licences (sections 1 to 3); the tools are kept elsewhere (section 4).

## 1. Glyph outlines traced from the Hartker Antiphonary — CC BY-NC-SA 4.0 + additional permission

These are (1) the glyphs that have a background referenced in backgrounds.tsv; 
(2) the glyphs that incorporate a shape present in (1);
(3) the font elements generated from them.
They are traced from St. Gallen, Stiftsbibliothek, Cod. Sang. 390 and
Cod. Sang. 391 (the Hartker Antiphonary), using the reproductions published by e-codices.

Copyright (C) 2026 Matthias Bry for the tracing

Licensed under the Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International
licence: <https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode>.

The NonCommercial clause forbids, in particular, selling the font or bundling it with software
that is sold.

**Additional permission (documents).** As an exception to the NonCommercial clause, and
outside the scope of the ShareAlike clause, you may produce documents with grehartker. These
include PDF files, printed books, images and web pages, and they may embed the font or a subset
of it. You may distribute such documents freely, including commercially (for example, print-on-
demand books that are sold). The licence of such a document is not affected by the use of the
font. This permission does not cover distributing the font itself, on its own or extracted from
a document.

Required attribution: *grehartker, after the Hartker Antiphonary (St. Gallen, Stiftsbibliothek,
Cod. Sang. 390–391, www.e-codices.ch).*

## 2. Material inherited from gregall — SIL Open Font License 1.1

grehartker.sfd contains outlines from gregall:
- some glyphs that do not exist in the Hartker antiphonary and cannot be composed by ligature of glyphs from the Hartker antiphonary;
- the `gregall` background layer, which serves as a template.

This material is Copyright (C) 2014-2021 Jakub Jelinek and remains under the SIL Open Font
License 1.1 (`OFL-gregall.txt`). The font parameters, glyph names and advance widths are
also taken from gregall to keep the two fonts compatible.

## 3. Reference images from e-codices — CC BY-NC 4.0

The background images (Back layer) in `src/grehartker.sfd` are extracts from the
reproductions of Cod. Sang. 390 and 391 published by e-codices (www.e-codices.ch), under the
Creative Commons Attribution-NonCommercial 4.0 International licence. They serve as tracing
references and are not part of any generated font.

## 4. Tools

The scripts used to build and check grehartker are in the Nocturnale Romanum `tooling`
repository (`.claude/skills/grehartker/`), under that repository's licence (GNU GPL).
