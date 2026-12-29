# Fonts in this example

Both families are under the SIL Open Font License, which allows embedding, self hosting and commercial use. The full licence text is at https://openfontlicense.org/.

| File | Family | Designer | Source | Licence |
| --- | --- | --- | --- | --- |
| `bricolage-grotesque-300-800.woff2` | Bricolage Grotesque, variable, weight 300 to 800 | Mathieu Triay | Google Fonts | SIL Open Font License |
| `inter-400-600.woff2` | Inter, variable, weight 400 to 600 | Rasmus Andersson | Google Fonts | SIL Open Font License |

Both files are the latin subset only, which is what this page needs. To use another script, take the same family with the subset that covers it.

`hero.html` loads them from this folder with `@font-face`, and sets `font-display: swap` so the text is readable before they arrive. That is the self hosting rule in `fonts.md`, applied to the example itself.
