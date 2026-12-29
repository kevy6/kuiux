# Free assets you can actually ship

Every source below was opened and read while writing this file. The licence line comes from the source's own page, not from memory. Check it again on the day you ship, because a library can change its terms.

## The ten second check

Before an asset goes into a project, answer five questions. If any answer is "not stated", the asset does not ship.

1. **Where is the licence?** On the item's own page, or in a LICENCE file in the repository. A line on the homepage is not a licence for the item.
2. **What four things does it allow?** Commercial use, modification, redistribution inside a product, and whether attribution is required.
3. **Is it per item or per collection?** A free gallery does not license its items. A free model site mixes licences model by model.
4. **Is there a trademark on it?** A logo, a brand mark or a recognisable character is not covered by an icon set's open licence. The trademark belongs to its owner.
5. **Can you write it down?** Item, source URL, licence name, date. If you cannot, you do not know what you have.

## 3D models, textures, HDRIs

- **https://polyhaven.com/license** Poly Haven, the public 3D asset library: HDRIs, PBR textures and models, all CC0. The licence page says the assets are CC0, effectively public domain, usable for any purpose including commercial. This is the safest source for an environment map or a texture you need to ship.
- **https://ambientcg.com/license** ambientCG: PBR materials, HDRIs and models, all CC0 1.0. The licence page says explicitly that you can copy, modify and distribute them, including commercially, and include the raw files in a project such as a game.
- **https://kenney.nl/assets** Kenney: 2D and 3D game assets, thousands of them, each asset page states its licence. The pages I opened, such as the 3D Cube Pets pack, state CC0. Good for props, kits and UI frames in a stylised look.
- **https://poly.pizza/** Poly Pizza: a large library of low poly models with packs by different authors. I could not reach a licence page for the site itself, so treat it as per model: open the model, find its licence, and only then use it. That is the general rule anyway.
- **https://sketchfab.com/licenses** Sketchfab mixes two worlds. Paid models come with a royalty free licence, and some assets are editorial only: no commercial or promotional use, and only in work that comments on the subject. Free downloads carry their own Creative Commons licence, shown on the model page. Read the model page, every time.

## Icons

- **https://lucide.dev/license** Lucide icons, ISC licence: use, copy, modify and distribute, provided the copyright notice travels with it. Consistent 24px grid, outline style, good default for an interface.
- **https://tabler.io/icons** Tabler Icons, over 7,000 icons on a 24px grid, outline and filled. The repository licence is MIT. Good when a set needs both styles.
- **https://simpleicons.org/** Simple Icons: brand marks only, one per company. The repository licence is CC0, which covers the SVG files. It does not give you the trademark, so a brand logo still needs to be used the way that brand allows.
- **https://www.svgrepo.com/** SVG Repo: hundreds of thousands of vectors in collections. The licence differs per collection and is shown per icon, so the site is a search tool rather than a single licence.
- **https://iconify.design/** Iconify aggregates over 300,000 open source icons from many sets. The site states that its own code is MIT or Apache, and that the licence does not cover the icons: each set carries its own. Check the set, not the site.

## Illustrations and photography

- **https://undraw.co/license** unDraw: illustrations, free for commercial and personal projects, no attribution needed. The licence excludes redistributing them as packs, building an integration around them, and training a model on them.
- **https://unsplash.com/license** Unsplash: free to download and use, commercial or not, no permission needed. Not allowed: selling an image without significant modification, or compiling images to replicate a competing service. Attribution is appreciated, not required.
- **https://www.pexels.com/license/** Pexels: photos and video, free, no attribution required, modification allowed. Not allowed: selling an unaltered copy, implying endorsement by the people or brands in the image, or redistributing on another stock site.

## Fonts

- **https://openfontlicense.org/** the SIL Open Font License: the standard open licence for fonts. It allows embedding, self hosting and modification, including in commercial work, provided the font is not sold on its own and the licence text ships with it.
- **https://github.com/google/fonts** the Google Fonts repository: the font files and their licence files together. Take the family from the family page, and take the licence file with it.
- Paid faces are normal, especially for Arabic. If the licence is not in hand, use an OFL face instead. `fonts.md` has a shortlist of families that are free to ship, and `arabic.md` covers the Arabic side of that decision.

## Components and code

- **https://ui.shadcn.com/** shadcn/ui: components you copy into your own project, MIT licensed. The licence allows commercial use and modification. Keep the licence file.
- **https://uiverse.io/** Uiverse: thousands of community made buttons, inputs, loaders and cards. The site says its elements are free for personal and commercial use, but each item is published by an individual, so check the item. Take the treatment, rebuild it against your own markup, and keep the credit if the item asks for one.
- **https://21st.dev/** 21st: thousands of React and Tailwind components and templates. Licences are per component, so read the component's page before you take it.
- **https://ui.aceternity.com/** Aceternity: over 200 landing page components, effect heavy. Read the licence on the component before you ship it.

## The traps

- **A free gallery does not license its items.** The gallery is a search engine. The item's author holds the rights, and the item's page says what they allow.
- **A free model site mixes licences.** Two models side by side on the same search page can be CC0 and CC BY, or free and editorial only. The search page tells you nothing.
- **A font file on a public site is not a licence.** Downloading a woff2 from someone's page copies their asset, whatever the page says about being free.
- **CC0 does not cover trademarks.** Icons of brand logos are free files wrapped around marks that are not.
- **"Free for personal use" is not commercial.** If the page says personal, the answer for a client project is no.
- **Generated assets are not automatically clean.** A generated image or model has no clear author to grant you rights, and some generated sets inherit terms from their training data. Treat the licence as unknown unless the source states one.
- **Attribution is a file, not a memory.** Keep a LICENSES.md in the repository: item, source URL, licence, date, and the line the licence asks you to print. Ship it with the project.
