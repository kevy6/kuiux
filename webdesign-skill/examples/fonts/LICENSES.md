# Fonts in the examples

Every family here is under the SIL Open Font License, which allows embedding, self hosting and commercial use. The licence text travels with the font: one copy per family sits in this folder, taken unedited from the Google Fonts repository, where each family's `OFL.txt` is the file the family is published under.

| File | Family | Designer | Source | Licence |
| --- | --- | --- | --- | --- |
| `bricolage-grotesque-300-800.woff2` | Bricolage Grotesque, variable, weight 300 to 800 | Mathieu Triay | Google Fonts | SIL Open Font License |
| `inter-400-600.woff2` | Inter, variable, weight 400 to 600 | Rasmus Andersson | Google Fonts | SIL Open Font License |
| `alexandria-700.woff2` | Alexandria, weight 700 | The Alexandria Project Authors | Google Fonts | SIL Open Font License |
| `ibm-plex-sans-arabic-400.woff2` | IBM Plex Sans Arabic, weight 400 | IBM | Google Fonts | SIL Open Font License |
| `ibm-plex-sans-arabic-600.woff2` | IBM Plex Sans Arabic, weight 600 | IBM | Google Fonts | SIL Open Font License |

`bricolage-grotesque-300-800.woff2` and `inter-400-600.woff2` are the latin subset, which is what `hero.html` and `settings.html` need. The Alexandria and IBM Plex files are the arabic subset, which is what `arabic.html` needs. To use another script, take the same family with the subset that covers it.

| Licence text | |
| --- | --- |
| `OFL-bricolage-grotesque.txt` | Bricolage Grotesque |
| `OFL-inter.txt` | Inter |
| `OFL-alexandria.txt` | Alexandria |
| `OFL-ibm-plex-sans-arabic.txt` | IBM Plex Sans Arabic |

The examples load the fonts from this folder with `@font-face` and set `font-display: swap`, so the text is readable before they arrive. That is the self hosting rule in `fonts.md`, applied to the example itself.
