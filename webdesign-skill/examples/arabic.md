# The Arabic page, and why it looks like that

Open `arabic.html` in a browser before reading this. One file, three weights in `fonts/`, no network requests.

## The direction, in one sentence

A magazine of very short poems whose entire graphic system is the dot, because the dot is the one mark that turns one Arabic letter into another.

## The subject

نقطة is a quarterly of Arabic short poems, published in Cairo. Four issues a year, no poem longer than twelve lines, an index, a poem, an editor's note, a subscription form. A page a reader would actually visit, not a startup's landing page with Arabic on it.

The magazine and its poets are invented, and the footer says so in one line. Everything else on the page is a real editorial decision.

## Why the dot

ب ت ث ن ي share one body. One dot above, two above, three above, one below, two below, and they are five different letters. The language is built on that mark, so the page is too: the cover headline ends in a dot, the five letters sit in a strip with their dot counts, and the index numbers are the same accent. One idea, used four times, never explained twice.

## The pairing, one line each

- **Alexandria, display.** Geometric and wide, with heavy round dots, so the masthead at 118px has weight and a flat contemporary voice instead of calligraphic nostalgia.
- **IBM Plex Sans Arabic, text.** A humanist text face drawn for screens, narrower than the display, so a 19px column still reads at 390 without the line turning into a ladder.

Both are under the SIL Open Font License, both are self-hosted in `fonts/`, both are in `fonts/LICENSES.md`. No third party request at any width.

The pair before this one was Noto Naskh Arabic for reading and Noto Kufi Arabic for the title. That is the safe pair: correct, licensed, and invisible. It gives a page no voice at all, which is why it is the first thing `references/fonts.md` now warns against.

## What carries the composition

The headline and the letter strip. The headline is the largest thing on the page by a wide margin, and the strip under it is the only decorated element. Everything else is small: 13px labels, a 19px lede, 15px metadata. One loud element, one device, and the rest quiet.

## The decisions

1. **Paper, ink, one accent.** Warm off-white (#fbf9f5), near-black ink (#14110f), and one ultramarine (#1e35c8) used on the full stop, the dot counts, the index numbers and the button hover. Nothing else is coloured.
2. **No physical direction property anywhere.** `lang="ar"` and `dir="rtl"` on the html element, then `padding-inline`, `inset-inline-start`, `border-inline-start`, `text-align: start`. The one place a side is named is `unicode-bidi: isolate` on the email address.
3. **Numbers through `Intl.NumberFormat('ar-EG')`**, with Arabic-Indic digits already in the markup as the fallback, so the page reads with script off.
4. **The Latin run is isolated.** `hello@nuqta.example` carries `dir="ltr"` and `unicode-bidi: isolate`, so the address does not reorder around the Arabic beside it.
5. **Arabic type rules.** Leading at 1.9 for body and 2.1 for the poem, no letter-spacing, no fake italic, display leading at 1.24 because the marks collide below that.
6. **One motion.** The cover settles once: the kicker, the two headline lines and the lede rise 0.28em with a 90ms stagger over 700ms. Nothing else on the page moves. Reduced motion gets the same page, static.
7. **Four widths, each designed.** At 1440 the cover is two columns and the poem sits in the right half with the page's white margin to its left. At 1024 the cover stacks and the masthead drops to 86px. At 768 the index rows break into two lines, title above, poet and length under it. At 360 the letter strip goes to three columns, the subscribe button goes full width, and the footer stacks.

## The tells it avoids

- No middle dots between metadata. Commas, or a line break.
- No tracked all-caps eyebrow, no monospace for small labels.
- No accent word inside the headline.
- No row of three equal cards. The index is a list, because a contents page is a list.
- No manuscript furniture. No folio frame, no ruled baseline, no rubrication, no marginal note. The first version of this page had all four and read as a facsimile of an old book.

## Checks this page passes

- No horizontal scroll at 360, 768, 1024 or 1440.
- The form field has a visible focus state, the button is 44px tall, and the skip link appears on focus.
- Reduced motion: nothing animates, and the page still reads.
- Script off: the digits are still Arabic-Indic, because they are in the markup.
