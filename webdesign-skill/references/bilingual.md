# One site, two languages

Two languages from the start is a structure. Two languages added later is a second design, badly hidden inside the first.

`arabic.md` is the deep dive on Arabic type and direction. This file is the structure: how the site is built so that both languages are the same site.

## Content is data, components are not

- One component set. The text is a value passed in, never a string written into the markup.
- Copy lives in files per locale: `en.json`, `ar.json`, keyed the same way. A missing key is a build error, not an empty box on a page.
- No component knows which language it is in. If a component has an `if (lang === "ar")` inside it, the layout is being decided in the wrong place.
- The one exception is direction, and that belongs to the page and the block, not to the component.

## Direction and language per page, and per block

```html
<html lang="ar" dir="rtl">
```

Both attributes, always. Then, when a block is in the other language, say so on the block:

```html
<blockquote lang="en" dir="ltr">A quote in English inside an Arabic page.</blockquote>
```

- `<html lang>` and `<html dir>` for the page.
- `lang` and `dir` on any block whose language or direction differs.
- `lang` on inline runs of the other language, so a screen reader pronounces it and the browser picks the right font.
- `<bdi>` around a name, a number or a URL that must not drag the punctuation with it.

A page that sets direction once at the top and never again will break at the first English product name.

## Font stacks that switch by script

Two families, one per script, and a rule for which one wins.

- Put the face for the page's main script first, and the other script's face second. The browser falls back per glyph, so a Latin word inside an Arabic page lands on the Latin face.
- If the main face already contains the other script's glyphs (many Arabic faces ship Latin too), it will render both, and the Latin will look like the Arabic designer's idea of Latin. Force the split with `unicode-range` in the `@font-face` rules, or set the other language's runs in their own class.
- Keep the same weight axis in both. An Arabic 400 next to a Latin 400 often looks lighter; adjust one, and check by looking at them together.
- Subset per script, so an Arabic page does not download Latin glyphs it never shows.

## Mirrored icons, logical properties

- Layout uses logical properties everywhere: `margin-inline`, `padding-inline`, `inset-inline`, `border-inline-start`, `text-align: start`. No `left` or `right` in the layout CSS.
- Icons that mirror: arrows, chevrons, back, next, progress, a list bullet on the leading edge, a quotation mark at the start of a quote.
- Icons that never mirror: the logo, a play triangle, a clock, media controls, a checkmark, a dial, a brand mark.
- Numbers stay left to right inside right to left text. Isolate them.
- Shadow direction follows the light, not the reading direction.

## Numbers, dates, currency

- Format through the platform's locale APIs (`Intl.NumberFormat`, `Intl.DateTimeFormat`) with the page's locale, instead of hand-building strings. `Intl` has been available in every browser since 2017.
- **Decide the digits once.** Arabic pages can use Latin digits (0 to 9) or Arabic-Indic digits. Pick one for the whole site, put it in one place, and never mix them inside a sentence.
- Dates: a date written as numbers is ambiguous across locales. Use a month name, or the locale's own format.
- Currency: symbol, placement and decimal separator all change. Never concatenate a symbol and a number by hand.
- Phone numbers, codes and IDs stay left to right, in a left to right run, whatever the page direction.

## Forms

- Labels above the field, aligned to the start edge, never inside the field as the only label.
- Placeholders are examples, not labels. They disappear the moment someone types.
- Validation messages in the page's language, next to the field, and tied to it with `aria-describedby`.
- Email, URL, phone and password fields stay left to right even on a right to left page: `dir="ltr"` on the input, `text-align: start`.
- Error text says what to do, in the language of the interface, not in a code.

## Content parity

- Both locales get every string, every empty state, every error. A missing Arabic error message is the most common way a bilingual site breaks in public.
- Both locales get the same components and the same order. Two layouts means two designs to maintain and one of them will rot.
- Text length differs: Arabic is often 10 to 20% shorter than English, and headings wrap differently. Never fix a height to fit one language.
- Names, brands and legal text are not translated unless the client says so.

## Checks at four widths, in both directions

1. No horizontal scroll at 360, 768, 1024 or 1440, and the check is done in the browser, not by eye.
2. Every heading fits its column in both languages, with the longest word you can find.
3. Buttons do not clip their label, and their icon sits on the correct side.
4. Mirrored icons mirror, and the ones that should not, do not.
5. Digits are one style across the page.
6. A Latin word inside an Arabic paragraph keeps its punctuation in the right place.
7. Form fields with Latin content are left to right and start aligned.
8. Line height is 1.7 or more on Arabic body text, and the paragraphs do not touch.
