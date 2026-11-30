# Suhar and Readex Pro

Readex Pro (Thomas Jockin and Nadine Chahine, SIL Open Font License 1.1) is the Arabic and Latin member of the Lexend
project: a face built on the idea that wider letters and looser spacing help many readers. I measured it with
`tools/compare_fonts.py` and took from it what the numbers and the side-by-side renderings supported. Nothing was
copied: no outline, no spacing table. The Readex fonts are not in this repository;
`npm install @fontsource/readex-pro` gets them.

## Regular

| measure (per 1000 units) | Suhar 2.9 | Suhar 2.10 | Suhar Sahafa | Readex Pro |
|---|---:|---:|---:|---:|
| alef height | 774 | 774 | 767 | 740 |
| loop of ص (joined) | 408 | 421 | 446 | 438 |
| loop of م (joined) | 384 | 384 | 308 | 405 |
| head of و | 413 | 413 | 431 | 388 |
| tooth of ب (joined) | 403 | 403 | 387 | 438 |
| bowl of ن, depth | -234 | -234 | -248 | -230 |
| tail of ر, depth | -234 | -234 | -258 | -230 |
| baseline stroke | 84 | 84 | 103 | 102 |
| alef stem | 76 | 76 | 71 | 104 |
| Arabic stroke contrast (stem / baseline) | 0.90 | 0.90 | 0.69 | 1.02 |
| Latin full stop, width | 102 | 110 | 128 | 138 |
| Latin x-height | 520 | 520 | 473 | 525 |
| Latin cap height | 700 | 700 | 700 | 700 |
| Latin ascender (l) | 734 | 734 | 700 | 740 |
| Latin descender (p) | -200 | -200 | -275 | -220 |
| Latin stem (l) | 88 | 88 | 102 | 103 |
| Latin stem / Arabic baseline stroke | 1.05 | 1.05 | 0.99 | 1.01 |
| loop of ص / x-height | 0.78 | 0.81 | 0.94 | 0.83 |
| alef / cap height | 1.11 | 1.11 | 1.10 | 1.06 |
| space | 256 | 256 | 278 | 280 |
| Arabic sentence, length (em) | 65 | 65 | 61 | 75 |
| Latin sentence, length (em) | 51 | 51 | 54 | 55 |
| average Arabic letter advance | 392 | 392 | 361 | 456 |
| line box: ascent | 940 | 940 | 940 | 1000 |
| line box: descent | -360 | -360 | -360 | -250 |
| line height (em) | 1.30 | 1.30 | 1.30 | 1.25 |
| vowelled text: top (أَ لَّا) | 1169 | 1169 | 1171 | 1165 |
| vowelled text: bottom (يٍ) | -537 | -550 | -617 | -787 |

## Bold

| measure (per 1000 units) | Suhar 2.9 | Suhar 2.10 | Suhar Sahafa | Readex Pro |
|---|---:|---:|---:|---:|
| alef height | 780 | 780 | 776 | 740 |
| loop of ص (joined) | 439 | 452 | 473 | 470 |
| loop of م (joined) | 455 | 455 | 337 | 440 |
| head of و | 444 | 444 | 459 | 461 |
| tooth of ب (joined) | 409 | 409 | 393 | 469 |
| bowl of ن, depth | -265 | -265 | -276 | -256 |
| tail of ر, depth | -265 | -265 | -280 | -256 |
| baseline stroke | 147 | 147 | 158 | 157 |
| alef stem | 128 | 128 | 109 | 161 |
| Arabic stroke contrast (stem / baseline) | 0.87 | 0.87 | 0.69 | 1.03 |
| Latin full stop, width | 162 | 174 | 186 | 173 |
| Latin x-height | 520 | 520 | 475 | 531 |
| Latin cap height | 700 | 700 | 700 | 700 |
| Latin ascender (l) | 741 | 741 | 700 | 740 |
| Latin descender (p) | -200 | -200 | -275 | -220 |
| Latin stem (l) | 148 | 148 | 158 | 161 |
| Latin stem / Arabic baseline stroke | 1.01 | 1.01 | 1.00 | 1.03 |
| loop of ص / x-height | 0.84 | 0.87 | 1.00 | 0.89 |
| alef / cap height | 1.11 | 1.11 | 1.11 | 1.06 |
| space | 256 | 256 | 278 | 319 |
| Arabic sentence, length (em) | 68 | 68 | 63 | 79 |
| Latin sentence, length (em) | 52 | 52 | 55 | 59 |
| average Arabic letter advance | 407 | 408 | 371 | 482 |
| line box: ascent | 940 | 940 | 940 | 1000 |
| line box: descent | -360 | -360 | -360 | -250 |
| line height (em) | 1.30 | 1.30 | 1.30 | 1.25 |
| vowelled text: top (أَ لَّا) | 1187 | 1187 | 1188 | 1191 |
| vowelled text: bottom (يٍ) | -653 | -671 | -720 | -820 |

## The space between words

```
font                                         space | Arabic gap mean  sd   min  max | Latin gap mean  sd   min  max
Suhar29-Regular.ttf                            256 |             319   9   279  340 |            347  38   268  414
Suhar-Regular.ttf                              256 |             319  10   275  340 |            347  38   268  416
Readex-400.ttf                                 280 |             381  15   351  440 |            379  28   318  434
```

## What Readex Pro does differently

- It is **wider**: the same Arabic sentence takes about 16 % more room, and the gap between words is about 60 units larger.
- It is **heavier** at Regular: the stroke is about 102 units against 84 to 88 in Suhar.
- Its **dots are large**: about 138 units, against 126 in Suhar 2.9.
- Its loops are larger and a tooth is as tall as a loop.
- It has an **expansion axis** (HEXP): the reader, or the designer, can open the letters and the spacing.

## What changed in Suhar 2.10 because of this

- **Dots are larger in every family.** The Arabic dot grew by 7 to 12 %, the full stop and the dot of i by 8 %. Dots
  are what tells ب ت ث ن ي apart, and they are the first thing lost at small sizes.
- **An expansion axis, `XPND`, 0 to 100**, in the variable fonts of Suhar, Suhar Naskh, Suhar Sahafa and Suhar Sahafa
  Headline. At 100 the Arabic letters are about 14 % wider, the Latin about 10 %, and the spacing looser. The stroke
  weight does not change. At 0 the font is the font as before.
- **Suhar Mono**: initial and medial م sit on the baseline, as in Suhar since 2.9. The cell is unchanged.
- **Suhar**: the loops of ص ض ط ظ are 13 units taller.

## What I left alone, and why

- **The default width.** Earlier in this project the gap between Arabic words was found too large and was tightened.
  Making every font as wide as Readex Pro would undo that, and would reflow every app and page that uses Suhar. The
  width is therefore a choice (the axis), not the default.
- **The Regular weight.** Readex Pro's Regular is close to Suhar Medium. Use Medium where you want that colour.
- **The shapes of Suhar Naskh and Suhar Sahafa.** Readex Pro is a geometric sans. The Naskh families keep their pen
  shapes; they took the larger dots and the axis only.
- **The line box.** Readex Pro uses 1.25 em, Suhar 1.3 em. No change.
- **Suhar Condensed and Suhar Mono have no expansion axis**: one is narrow on purpose and the other has a fixed cell.
