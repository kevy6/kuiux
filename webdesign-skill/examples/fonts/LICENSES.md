# Fonts in this example

Both families are under the SIL Open Font License, which allows embedding, self hosting and commercial use. The full licence text is at https://openfontlicense.org/.

| File | Family | Designer | Source | Licence |
| --- | --- | --- | --- | --- |
| `bricolage-grotesque-300-800.woff2` | Bricolage Grotesque, variable, weight 300 to 800 | Mathieu Triay | Google Fonts | SIL Open Font License |
| `inter-400-600.woff2` | Inter, variable, weight 400 to 600 | Rasmus Andersson | Google Fonts | SIL Open Font License |
| `noto-naskh-arabic-400-700.woff2` | Noto Naskh Arabic, variable, weight 400 to 700 | Monotype, for Google | Google Fonts | SIL Open Font License |
| `noto-kufi-arabic-500-700.woff2` | Noto Kufi Arabic, variable, weight 500 to 700 | Monotype, for Google | Google Fonts | SIL Open Font License |

`bricolage-grotesque-300-800.woff2` and `inter-400-600.woff2` are the latin subset, which is what `hero.html` and `settings.html` need. The two Noto files are the arabic subset, which is what `arabic.html` needs. To use another script, take the same family with the subset that covers it.

The examples load them from this folder with `@font-face`, and sets `font-display: swap` so the text is readable before they arrive. That is the self hosting rule in `fonts.md`, applied to the example itself.
