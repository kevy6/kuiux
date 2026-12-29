# Fonts

## What this list is

Not a thousand fonts. A thousand fonts is an archive, and most of an archive is not licensed to ship. A font you cannot ship is not an option, so the archive is worth nothing to a page that has to go live.

This is a shortlist you can use today. Twenty four families, every one free to ship, split by script and by job, with what each is for and when it is wrong. Then the method for choosing in a minute, the pairing rules, and how to search the rest of the open catalogue when nothing here fits.

## The rule that comes before all of them

**A font file on someone else's site is not a licence.** Pulling the woff2 out of a page copies an asset. The permission is in the licence file that ships with the font, not in the fact that the file downloaded.

Every family below is on Google Fonts, and Google Fonts distributes open licences: the SIL Open Font License for almost all of the catalogue, Apache 2.0 for a few. I checked the licence file for ten of these families in the repository, and each one sits in the `ofl` directory with an OFL text naming its authors. Check the family page for the one you pick, because a family can be withdrawn or re-licensed.

## Latin, by job

| Family | Job | What it is for | When it is wrong |
| --- | --- | --- | --- |
| Inter | text, UI | Neutral, tall x-height, huge weight range, made for screens | When the page needs a voice in the heading. It has none on purpose |
| Geist | text, UI | Modern grotesque, variable, tidy at small sizes | When the brand is warm, editorial or handmade |
| DM Sans | text, UI | Friendly geometric with low contrast | When the page needs a serif or a formal tone |
| Space Grotesk | display, small headings | Quirky geometric with tight spacing | Body copy, and anything longer than a line |
| Sora | display | Geometric and technical | Editorial pages, and any page that must also carry Arabic |
| Bricolage Grotesque | display | Characterful, optical size axis, made for big sizes | Body text, and any page that must feel conservative |
| Instrument Serif | display | High contrast editorial serif | Below 24px, and anywhere in a UI |
| Fraunces | display | Serif with optical size, softness and wonk axes | A quiet page, and any paragraph |
| Newsreader | text, reading | Screen-first serif for long reading | A dense UI, where it costs vertical space |
| JetBrains Mono | mono | Code, figures, tabular data | Prose, headings, buttons |

## Arabic, by style

### Naskh, for reading

| Family | What it is for | When it is wrong |
| --- | --- | --- |
| Amiri | Classical naskh with real calligraphic detail, for long reading and religious text | Small UI sizes, and headings that need weight |
| Noto Naskh Arabic | Neutral naskh with wide coverage, a safe body face | A page that needs character rather than clarity |

### Kufi, for display

| Family | What it is for | When it is wrong |
| --- | --- | --- |
| Reem Kufi | Geometric kufi, strong in a short heading or a wordmark | Body text of any length |
| Noto Kufi Arabic | Simplified kufi built for larger sizes | Paragraphs, where it slows the reader down |

### Modern sans, for interface and text

| Family | What it is for | When it is wrong |
| --- | --- | --- |
| IBM Plex Sans Arabic | A system face: UI, tables, body, built to sit next to Latin Plex | A page that needs an editorial voice |
| Alexandria | Contemporary sans with kufi roots, strong in headlines | Dense body text |
| Almarai | Clean sans, three weights, good for product UI | Display, where it has no personality |
| Tajawal | Friendly sans, good for headings and app UI | Formal or legal documents |
| Fustat | Variable contemporary sans, good for a modern product | Classical or religious text |
| Readex Pro | Wide, legibility-led sans for long text | Tight layouts, because it is wide |
| Cairo | The default Arabic UI sans, everywhere, familiar | A page that must not look like every other Arabic site |
| Changa | Slightly condensed sans, good for headings and UI | Very small text, where the tightness hurts |
| El Messiri | Sans with a calligraphic flavour, good in headings | Long body copy |
| Rubik | Geometric sans with an Arabic cut, friendly and round | Formal or official pages |

## Choosing in a minute

`brief.md` has a table that maps a brand's character to a display and a text face. This section is the reasoning behind it.

1. **Job first.** Body, interface, display, mono, or long reading. Pick the job, then the face. Most wrong font choices are a display face doing a body job.
2. **Script first if there are two.** Choose the Arabic face, then find a Latin that matches its weight and contrast. Doing it the other way round always ends with an Arabic face that looks pasted in.
3. **Contrast.** How much does the page's voice need? Low contrast grotesque reads as product. High contrast serif reads as editorial or luxury. Nothing reads as nothing.
4. **Width.** A wide face at 18px costs 10 to 15% more line length. Set the measure, then check the paragraph does not run past 75 characters.
5. **Weight range.** If the design needs 300 through 800, take a variable family and save three requests.
6. **Two families maximum.** One if the family has a real range. A third only for code.

## Pairing a display face with a text face

- **Pair by contrast, not by style.** A high contrast display face wants a low contrast text face, and the other way round. Two loud faces cancel each other.
- **Match x-height, not point size.** Two faces at 16px with different x-heights look broken the moment the text wraps.
- **One of them must be quiet.** If both have a point of view, the page has two.
- **Use one family's optical sizes when they exist.** A face with a display and a text cut was designed to pair with itself.
- **Check the pair at 360 and at 1440, and at 1024 where the measure changes.** A pairing that works at 1440 can fall apart when the heading takes four lines, and one that works at 360 can look thin across a wide column.

## Pairing Arabic with Latin

- Arabic and Latin almost never share one family. Pair by weight and apparent size.
- **Arabic looks smaller at the same pixel size.** Expect to go 1 or 2px larger, then check by looking at the two together.
- **Match stroke contrast.** A high contrast Latin serif wants a naskh. A low contrast grotesque wants a modern Arabic sans. A kufi next to a serif reads as two different pages.
- **Digits.** If Latin digits sit inside Arabic text, they must match the Arabic face's weight, and the direction rules in `arabic.md` apply to them.
- **Never** set the Latin in the Arabic face and the Arabic in the Latin face.

## Searching the rest of the catalogue

- **Filter before browsing.** Google Fonts filters by script, by variable axis, and by number of styles. The Arabic subset filter is the fastest way to see what exists in Arabic.
- **Sort by popularity to see the defaults, then leave page one.** The most used face is the most used because it is safe, not because it is right.
- **Read the licence file, not the badge.** In the fonts repository, `ofl` means the SIL Open Font License, `apache` means Apache 2.0, `ufl` means the Ubuntu licence. The directory is the licence.
- **Fontpair for combinations, then verify each half.** A pairing site shows the pair, not the licence.
- **If the face you want is not open, either buy the licence or match its proportions** (x-height, weight, width, stroke contrast) with an open face. Do not ship the unlicensed file.

## Shipping

- Self-host. Subset to the characters actually used. Serve woff2.
- Preload the one weight used above the fold, and set `font-display: swap`.
- Give the fallback a metric match (`size-adjust`, `ascent-override`, `descent-override`) so nothing jumps when the real face lands.
- Keep the licence file next to the font in the repository, and list it in `LICENSES.md`.
- Budget two weights per family above the fold. A design that needs six weights is a design that has not decided.
