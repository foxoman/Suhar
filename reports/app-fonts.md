# Suhar App fonts

Made by `tools/make_app_fonts.py` from the release fonts: no hinting, only the layout features an interface needs, and without box drawing, braille, Powerline and terminal symbols. The letter shapes, spacing and kerning are those of the release fonts.

| file | contents | characters | glyphs | size (KB) | release font (KB) |
|---|---|---:|---:|---:|---:|
| SuharApp-Regular.ttf | Suhar, every language | 1929 | 1959 | 256 | 515 |
| SuharApp-Bold.ttf | Suhar, every language | 1929 | 1959 | 258 | 530 |
| SuharApp-Italic.ttf | Suhar, every language | 1929 | 1959 | 260 | 510 |
| SuharApp-BoldItalic.ttf | Suhar, every language | 1929 | 1959 | 267 | 538 |
| SuharAppLite-Regular.ttf | Suhar, Arabic and Western European Latin | 644 | 632 | 80 | 515 |
| SuharAppLite-Bold.ttf | Suhar, Arabic and Western European Latin | 644 | 632 | 80 | 530 |
| SuharAppLite-Italic.ttf | Suhar, Arabic and Western European Latin | 644 | 632 | 82 | 510 |
| SuharAppLite-BoldItalic.ttf | Suhar, Arabic and Western European Latin | 644 | 632 | 83 | 538 |
| SuharAppRead-Regular.ttf | Suhar Sahafa, every language | 1929 | 2029 | 271 | 541 |
| SuharAppRead-Bold.ttf | Suhar Sahafa, every language | 1929 | 2029 | 285 | 560 |
| SuharAppRead-Italic.ttf | Suhar Sahafa, every language | 1929 | 2029 | 274 | 549 |
| SuharAppRead-BoldItalic.ttf | Suhar Sahafa, every language | 1929 | 2029 | 281 | 552 |

## Room above and below the line

The line box of the fonts is 940 above and -360 below the baseline (1000 units per em). Ink reaches these heights, in the Regular and Bold of each family:

| file | plain text: top | bottom | fully vowelled text: top | bottom |
|---|---:|---:|---:|---:|
| SuharApp-Regular.ttf | 939 | -293 | 1260 | -550 |
| SuharApp-Bold.ttf | 955 | -396 | 1277 | -671 |
| SuharAppLite-Regular.ttf | 939 | -293 | 1260 | -550 |
| SuharAppLite-Bold.ttf | 955 | -396 | 1277 | -671 |
| SuharAppRead-Regular.ttf | 936 | -363 | 1265 | -617 |
| SuharAppRead-Bold.ttf | 949 | -441 | 1281 | -720 |

Plain text is the Arabic alphabet with its hamza forms and lam-alef, and accented Latin capitals. Fully vowelled text has shadda with a vowel on tall letters and tanween under deep ones; it needs about a third of an em more room above and a quarter more below than the line box gives.
