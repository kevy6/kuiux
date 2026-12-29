# Arabic and right-to-left

## Direction

- `<html lang="ar" dir="rtl">`. Set both. `dir` alone leaves screen readers guessing the language. `lang` alone leaves the layout left to right.
- One direction per element. A Latin word, a code snippet, a phone number or a URL inside Arabic text gets its own isolation: wrap it in `<bdi>`, or set `unicode-bidi: isolate` and `direction: ltr`. Without that, the punctuation at the end of the Latin run jumps to the wrong end of the sentence, which is the single most common RTL bug.
- Set direction at the component level, not with a pile of `[dir="rtl"]` overrides at the bottom of the stylesheet. Overrides drift apart. Logical properties do not.

## Logical properties

- Use `margin-inline-start`, `padding-inline`, `inset-inline-start`, `border-inline-start` and `text-align: start`. Anything with `left` or `right` in the name breaks the moment the direction flips.
- Icons that mirror: arrows, chevrons, a back button, progress, a bullet on the leading edge. Mirror with `transform: scaleX(-1)` under `[dir="rtl"]`, or ship a mirrored asset.
- Icons that never mirror: the logo, the play triangle, a clock, media controls, a checkmark, the numbers on a dial.
- Flex and grid follow `dir` on their own. Adding `row-reverse` on top of RTL reverses it back to LTR, which is a bug that looks deliberate.
- Shadows have a side. A card lit from the top right in the LTR version is lit from the top left in RTL, or it looks lit from behind.
- A 3D transform does not flip direction. A tilted card still has a start edge and an end edge, and its shadow follows the light, not the reading direction.

## Arabic type

- **More leading.** 1.7 to 1.9 for body text. At 1.5 the dots and marks of one line sit on the next, and the page looks cramped even though the spacing was fine in Latin.
- **Apparent size.** Arabic at the same pixel size looks smaller than Latin. Expect to go 1 to 2px larger to match, and check by looking at the two side by side, not by trusting the number.
- **No letter-spacing.** It severs the joins and the word stops being a word. No uppercase either, and no fake italic: a slanted Arabic is a broken Arabic. Use weight and colour for emphasis.
- **Kashida is a display device.** Stretching a word with tatweel works for one short title line in a face that supports it. In body text and in most UI faces it looks like a rendering error.
- **Mixed Latin and Arabic on one line.** Match weight and apparent size, not the pixel value. A 400 Arabic next to a 400 Latin often reads lighter, so one of them moves.
- **Test with real sentences.** Arabic words are longer on average than English ones, so a button that fits "Save" will not fit "احفظ التغييرات" at the same width. Check at 360.

## Fonts and licensing

- **A font file on a public site is not a licence.** Pulling the woff2 out of someone's page is copying their asset, whatever the page says about being free.
- **The safe route is an open licence.** The SIL Open Font License allows embedding, self-hosting and modification, including in commercial work, as long as the font is not sold on its own and the licence text travels with it. Read the licence file that comes with the download, not the marketing line on the download page.
- **Arabic families on Google Fonts under the OFL** include IBM Plex Sans Arabic, Fustat, Cairo, Tajawal, Almarai, Noto Kufi Arabic, Noto Naskh Arabic, Readex Pro, El Messiri, Changa and Amiri. They are free to self-host. Check the family page at the time you ship, because a family can be added or withdrawn.
- **Paid Arabic faces are normal**, and they are usually licensed per weight, per site or per app, sometimes with a page-view cap. If the licence is not in hand, do not ship the font. Swap in an OFL face and move on. Changing a font late is cheap; a licence claim against the person who published the site is not.
- **Self-host, do not hotlink.** Subset to the characters used, keep the licence file in the repo next to the font, and preload the one weight used above the fold.
- **Matching a design you cannot license.** If the reference uses a face you cannot buy, match its proportions instead: x-height, weight, width and the amount of contrast in the strokes. A close open face at the right proportions beats the exact face at the wrong size.
- **Two scripts, two jobs.** If the page is Arabic, do not set the Latin labels in the Arabic face and the Arabic text in the Latin one. Pick one face that covers both, or a pair that was drawn to sit together.

## Quick check on a finished Arabic page

1. `dir` and `lang` on the html element.
2. No `left` or `right` in the layout CSS, only logical properties.
3. Latin runs and numbers isolated, punctuation in the right place.
4. Line height 1.7 or more on body text.
5. No letter-spacing, no uppercase, no fake italic.
6. Every font has a licence file next to it in the repo.
7. 360, 768 and 1024 wide with real Arabic copy, nothing clipped and no word broken mid-join.
