# Suhar and IBM Plex Sans Arabic

IBM Plex is IBM's open typeface family (SIL Open Font License 1.1, https://github.com/IBM/plex). Its Arabic sans is an
interface face with a matching Latin, which makes it the right yardstick for Suhar. I measured both with
`tools/compare_fonts.py` and changed Suhar where the numbers showed a clear gap. Nothing was copied from Plex: no
outline, no spacing table. The Plex fonts are not in this repository; `npm install @ibm/plex-sans-arabic` gets them.

## Regular

| measure (per 1000 units) | Suhar 2.8 | Suhar 2.9 | IBM Plex Sans Arabic |
|---|---:|---:|---:|
| alef height | 774 | 774 | 740 |
| loop of ص (joined) | 378 | 408 | 410 |
| loop of م (joined) | 285 | 384 | 375 |
| head of و | 413 | 413 | 379 |
| tooth of ب (joined) | 435 | 403 | 380 |
| bowl of ن, depth | -234 | -234 | -160 |
| tail of ر, depth | -234 | -234 | -240 |
| baseline stroke | 84 | 84 | 86 |
| alef stem | 76 | 76 | 74 |
| Arabic stroke contrast (stem / baseline) | 0.90 | 0.90 | 0.86 |
| Latin full stop, width | 102 | 102 | 122 |
| Latin x-height | 520 | 520 | 516 |
| Latin cap height | 700 | 700 | 698 |
| Latin ascender (l) | 705 | 734 | 740 |
| Latin descender (p) | -200 | -200 | -200 |
| Latin stem (l) | 88 | 88 | 80 |
| Latin stem / Arabic baseline stroke | 1.05 | 1.05 | 0.93 |
| loop of ص / x-height | 0.73 | 0.78 | 0.79 |
| alef / cap height | 1.11 | 1.11 | 1.06 |
| space | 278 | 256 | 236 |
| Arabic sentence, length (em) | 65 | 65 | 64 |
| Latin sentence, length (em) | 51 | 51 | 51 |
| average Arabic letter advance | 391 | 392 | 382 |
| line box: ascent | 940 | 940 | 1085 |
| line box: descent | -360 | -360 | -415 |
| line height (em) | 1.30 | 1.30 | 1.50 |
| vowelled text: top (أَ لَّا) | 1169 | 1169 | 1144 |
| vowelled text: bottom (يٍ) | -527 | -537 | -792 |

## Bold

| measure (per 1000 units) | Suhar 2.8 | Suhar 2.9 | IBM Plex Sans Arabic |
|---|---:|---:|---:|
| alef height | 780 | 780 | 740 |
| loop of ص (joined) | 409 | 439 | 463 |
| loop of م (joined) | 316 | 455 | 423 |
| head of و | 444 | 444 | 423 |
| tooth of ب (joined) | 441 | 409 | 422 |
| bowl of ن, depth | -265 | -265 | -162 |
| tail of ر, depth | -265 | -265 | -240 |
| baseline stroke | 147 | 147 | 150 |
| alef stem | 128 | 128 | 120 |
| Arabic stroke contrast (stem / baseline) | 0.87 | 0.87 | 0.80 |
| Latin full stop, width | 162 | 162 | 176 |
| Latin x-height | 520 | 520 | 525 |
| Latin cap height | 700 | 700 | 698 |
| Latin ascender (l) | 712 | 741 | 740 |
| Latin descender (p) | -200 | -200 | -200 |
| Latin stem (l) | 148 | 148 | 148 |
| Latin stem / Arabic baseline stroke | 1.01 | 1.01 | 0.99 |
| loop of ص / x-height | 0.79 | 0.84 | 0.88 |
| alef / cap height | 1.11 | 1.11 | 1.06 |
| space | 278 | 256 | 236 |
| Arabic sentence, length (em) | 67 | 68 | 68 |
| Latin sentence, length (em) | 53 | 52 | 53 |
| average Arabic letter advance | 406 | 407 | 413 |
| line box: ascent | 940 | 940 | 1085 |
| line box: descent | -360 | -360 | -415 |
| line height (em) | 1.30 | 1.30 | 1.50 |
| vowelled text: top (أَ لَّا) | 1187 | 1187 | 1208 |
| vowelled text: bottom (يٍ) | -638 | -653 | -857 |

## The space between words

```
font                                         space | Arabic gap mean  sd   min  max | Latin gap mean  sd   min  max
Suhar28-Regular.ttf                            278 |             319   9   272  340 |            369  38   290  436
Suhar-Regular.ttf                              256 |             319   9   279  340 |            347  38   268  414
IBMPlexSansArabic-Regular.ttf                  236 |             313  27   223  386 |            343  34   278  406
```

## What changed in Suhar 2.9 because of this

- **Loops.** The loops of ص ض ط ظ were lower than a tooth; they are now as tall as one. Initial and medial م hung
  under the line as a small drop; they now sit on the baseline with a loop as tall as the other letters.
- **Teeth** are about 30 units lower, so a loop and a tooth no longer compete.
- **Word space.** Suhar's space was 278 units against 236 in Plex; it is now 256, and the Arabic word gap is unchanged
  (it was already as tight as in Plex, and more even).
- **Latin ascenders** of b d f h k l stand 30 units above the capitals, as in Plex, so l and I differ.
- **Dots** are 8 % larger.

## What I left alone, and why

- **Alef height and bowl depth.** Suhar's alef is taller and its bowls deeper than in Plex. That is Suhar's character
  and costs nothing on screen.
- **Line box.** Plex Sans Arabic uses a line of 1.5 em; Suhar keeps 1.3 em, because a taller line would change the
  layout of every app that already uses Suhar. Fully vowelled text therefore still needs taller rows.
- **A "Text" weight.** Plex has one between Regular and Medium for small sizes. Suhar's variable font does this with
  its optical size axis.
- **Drawn italics.** Plex's italics are drawn; Suhar's are slanted with a few redrawn letters. Not done.
