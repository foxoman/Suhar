# Changelog

## 2.10 (November 2026)

After a study of Readex Pro (`reports/readex-comparison.md`).

**All families**
- Larger dots: the Arabic dot is 7 to 12 % larger, the full stop, colon and the dot of i and j 8 % larger.

**Variable fonts**
- New expansion axis `XPND` (0 to 100, default 0) in Suhar, Suhar Naskh, Suhar Sahafa and Suhar Sahafa Headline:
  wider letters and looser spacing at the same weight. The file names changed, for example
  `Suhar[XPND,opsz,wght].ttf` and `SuharSahafa[CTRS,GRAD,TATW,XPND,opsz,wght].ttf`.

**Suhar Mono**
- Initial and medial م sit on the baseline with a full loop. The cell is unchanged.

**Suhar and Suhar Condensed**
- The loops of ص ض ط ظ are a little taller.

## 2.9 (November 2026)

**Suhar and Suhar Condensed, tuned for interfaces** (measured against IBM Plex Sans Arabic, `reports/plex-comparison.md`)
- Initial and medial م sit on the baseline with a full loop; they no longer hang under the line.
- The loops of ص ض ط ظ are taller, the teeth of ب ت ث ن ي and of س ش lower.
- Dots are 8 % larger.
- The word space is 256 units (was 278); Suhar Condensed 220 (was 239). The gap between Arabic words is unchanged.

**Latin** (Suhar, Suhar Condensed and the Naskh families)
- The ascenders of b d f h k l stand 30 units above the capitals; accents follow.

**Web**
- The npm package has split fonts for Suhar and Suhar Sahafa: one file per script, with `unicode-range`.

Suhar Mono, Suhar Sahafa and the Arabic of the Naskh families are unchanged.

## 2.8 (November 2026)

**Fixed**
- In Medium, SemiBold and Bold the vowel marks damma, fathatan and kasra were left out by Retro Nim UI, because
  their outlines crossed their own baseline. Every combining mark now lies wholly above or below its origin; its
  place over the letter is unchanged.
- Kasratan keeps its two strokes apart in Bold.

**App fonts for Retro Nim UI** (`nim/fonts/app/`, `tools/make_app_fonts.py`)
- `SuharApp` (about 255 KB per style instead of about 510), `SuharAppLite` (about 80 KB) and `SuharAppRead`
  (Suhar Sahafa, about 270 KB).
- `useSuharApp()` and `useSuharRead()` in the Nim package, `-d:suharLite`, and a two-language example app.

## 2.7 (November 2026)

**Variable fonts of Suhar Naskh and Suhar Sahafa**
- Tatweel axis (`TATW` 0–100): the joins grow by up to 140 units.
- Contrast axis (`CTRS` −50 to 50): thicker or finer thin strokes at any weight.
- The files are now `SuharNaskh[CTRS,GRAD,TATW,opsz,wght]`, `SuharSahafa[CTRS,GRAD,TATW,opsz,wght]` and
  `SuharSahafaHeadline[CTRS,GRAD,TATW,opsz,wght]`.

**Stylistic sets** (all families but Mono)
- `ss08` round ain, `ss09` curved alef, `ss10` hah with a head and a return stroke.

**More weights**
- Suhar Naskh and Suhar Sahafa: Light and ExtraBold. Suhar Sahafa Headline: Light, ExtraBold and Black.

## 2.6 (November 2026)

**Suhar Sahafa is reshaped for body text**
- Stems are taller (alef about 765 units) and loops lower (about 445), so tall and short letters differ more
  and a word has a clearer outline.
- Teeth have three heights: tall at the start of a word, lower inside it, lowest in س ش.
- Bowls are 10 % deeper (ن reaches −248); ر ز are curved strokes with a full top; dots are 6 % larger.
- Letters are set 5 % closer; a line of Sahafa is now about as long as a line of Noto Naskh.
- The same proportions apply to Headline, Caption and Suhar Typewriter.

## 2.5 (November 2026)

**Fixed**
- Medial and final ع غ are a wedge with a flat top in every family. Before, the round head read as a م turned
  upside down (الاستعمالات).
- The space between Arabic words is about 13 % smaller: every Arabic word ends 48 units closer to the space,
  a tail runs a little further under it, and a word starting with ا stands closer.

**New families**
- Suhar Typewriter: Regular and Bold with italics.
- Suhar Naskh Caption: the 8-point cut of Suhar Naskh as static fonts.

**Arabic**
- More neighbour forms: narrow ك before ا ل; final ي returns under ف ق by default; in Sahafa ل stands on م.
- Sahafa Headline and the display sizes have filled corners instead of ink traps.
- Grade axis in the Suhar Naskh variable fonts (now `SuharNaskh[GRAD,opsz,wght]`).
- `tools/kashida.py` and `site/kashida.js`: the kashida rules and a line justifier.

**Latin (Sahafa)**
- Serifs on þ ß; old-style figures on the Sahafa x-height; an italic f with a descender.

**Release**
- `site/` specimen page, `docs/Suhar-specimen.pdf`, `tools/make_npm.py`, `reports/fontbakery.md`.

## 2.4 (November 2026)

**Sizes and paper**
- Optical size axis in the variable fonts of Suhar Naskh and Suhar Sahafa (8–72), as Suhar already had.
- Suhar Sahafa Caption: the 8-point cut as static fonts, eight styles.
- Grade axis (GRAD −50 to 50) in the Suhar Sahafa variable fonts; a grade never changes an advance width.
- The variable font files are renamed: `SuharNaskh[opsz,wght]`, `SuharSahafa[GRAD,opsz,wght]`,
  `SuharSahafaHeadline[GRAD,opsz,wght]`.
- `docs/Suhar-print-proof.pdf` and `tools/print_proof.py`.

**Arabic**
- Neighbour forms in the Naskh and Sahafa families: a narrow tooth and a short ر ز after it; a raised tooth
  before final ن ي.
- Justification alternates (`jalt`) for final and isolated ب ت ث ف ك and their Persian and Urdu relatives.
- Sahafa: the dots over a tooth sit closer to it.

**Latin (Sahafa)**
- The serif brackets are curved.

## 2.3 (November 2026)

**Suhar Sahafa, completed**
- Every letter skeleton now has a drawing of its own in Sahafa: ب ت ث, س ش, ع غ, ك and the Persian, Urdu,
  Kurdish, Pashto, Sindhi, Uyghur and Jawi forms were added.
- The ligatures and alternates are redrawn: lam-meem (four forms), lam on ج ح خ, feh-yeh, the returning yeh,
  and the letters that stand on ج ح خ.
- Regular is 7 % heavier (baseline stroke 103 units); Bold is unchanged.
- Drawn italic for the Latin: a one-storey a, n and l of their own, exit strokes instead of foot serifs.
- Wedge brackets on the diagonal letters; terminals on the figures 3, 6 and 9.
- Ink traps in the variable fonts, in the 120 to 148 glyphs whose two masters match point for point.
- Nerd builds: Suhar Nerd Sahafa and Suhar Nerd Sahafa Headline.
- Fixed: marks under ا ل ك ط ص ف sat too low or too high in 2.2; small stubs under the joins of د ك ب س.

## 2.2 (November 2026)

**Suhar Sahafa, reworked after the first sketch**
- Medial ح is an arc that starts at the join and sweeps over to the left, open underneath, also in Bold.
- Teeth are wedges; final ه ة comes to a point at the top; ط ظ carry the stem on the end of the loop, so the
  small counter beside the stem is gone; the baseline is flat again.
- More letters drawn for the family: ر ز, د ذ, ن, and ع غ at the start of a word.
- Small ink traps at the inner corners between the baseline and a tooth or stem (static fonts).
- Latin: wedge brackets on the serifs; serifs on the figures 1 2 4 5 7 and on Γ Π Λ Φ Ψ.
- Italics for both cuts, and variable fonts `SuharSahafa[wght]` and `SuharSahafaHeadline[wght]` with italics.
- Sahafa is in the HTML specimen and on the device test page.

## 2.1 (November 2026)

**New: Suhar Sahafa and Suhar Sahafa Headline**
- A newspaper Naskh with a serif Latin, Regular, Medium, SemiBold and Bold in each cut.
- Arabic: alef at the cap height, loops at the Latin x-height (470), short bowls, moderate pen contrast.
  ص ض ط ظ ح ج خ ف ق و م ه ة ي ا ل لا, the teeth of ب ت ث ن ي and medial and final ع غ are drawn for this
  family; the other letters are the Suhar Naskh skeletons in the lower proportions.
- Latin: slab serifs on A–Z and a–z, the stem as thick as the Arabic baseline stroke in every weight.
- Headline: about 5 % tighter, more contrast, sharper terminals, deeper bowls, a narrower word space.
- Same cap height, ascent, descent and line height as Suhar; the x-height is 470 instead of 520.

**Word spacing**
- `tools/wordspace.py` measures the gap between two words for every word-final Arabic letter and for Latin,
  in every proportional style; the result is `reports/word-spacing.md`, and the validation fails when the gaps
  of a style are uneven.
- Suhar Condensed: the word space is 14 % narrower (239 instead of 278 units), in step with the narrower letters.
- The no-break space is as wide as the space in the optical sizes of the variable fonts.

## 2.0 (November 2026)

The first public release.

**Families**
- Suhar, Suhar Condensed, Suhar Mono, and their Nerd builds.
- Suhar Naskh for text and Suhar Naskh Display for titles.
- Suhar Pixel 8–13 and Suhar Mono Pixel 12/14.
- Variable fonts for Suhar, Suhar Condensed, Suhar Naskh, Suhar Naskh Display and Suhar Mono.

**Arabic**
- Arabic, Persian, Urdu, Kurdish, Pashto, Sindhi, Uyghur and Jawi letters; Quranic marks and honorifics.
- Kerning after ر ز و and against the space, so words are evenly spaced.
- Tall-tooth alternates, the returning yeh, letters standing on ج ح خ, optional ligatures.
- Numbers inside the end-of-ayah sign.
- Suhar Mono draws ص ض س ش for the cell; `ss05` gives them two cells in editors that allow it.
- Hand-drawn Arabic bitmaps in Suhar Pixel 8, 9 and 10.

**Latin and other scripts**
- Extended Latin with Vietnamese and transliteration letters, Greek (polytonic), Cyrillic, Hebrew with points.
- Small capitals, old-style and proportional figures, fractions, superscripts and subscripts.
- Khanjar tails as a stylistic set.

**Symbols**
- The Omani rial sign from the Central Bank of Oman's outline; Saudi riyal and UAE dirham signs.
- Interface icons, Omani ornaments and wayfinding pictograms (U+E100–E148).
- Box drawing, blocks, Braille, Powerline; Nerd Fonts 3.5.1 in the Nerd builds.

**For developers**
- A module for Retro Nim UI (`nim/`).
- A device test page (`specimen/device-test/`).
- 1,663 automatic checks on the built files (`reports/validation.md`).
