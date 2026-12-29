# The brief, and the decisions it makes

This is the front door. Someone hands over a logo, a name and one sentence, and the page has to come out of that. This file is how the rest gets decided, in order, with a reason for each choice that can be shown before a line of code is written.

## What to ask for

Seven things, in one message, not seven messages.

1. **The logo.** A file, a link, or "I don't have one". A PNG with transparency is ideal. A screenshot is workable. A description is not a logo.
2. **The name**, exactly as it is written, including capitalisation and any non-Latin script. Ask whether it is one word or two, and whether it is ever shortened.
3. **What the thing is**, in one sentence, in their words. Their words, not yours.
4. **Who it is for.** One group is enough. "Game developers who draw pixel art" is a group. "Everyone" is not.
5. **The one action** the page should produce. Open the app, book a call, buy, download, read. One.
6. **Any colours they already use**, as hex values, a brand guide, or a screenshot of something they like. If they have none, say that is fine.
7. **A page or an interface.** A page is something to read. An interface is something to use. The two have different first screens.

Then one line: "Anything you leave out, I will decide and show you before I build."

Do not ask about devices, breakpoints, or whether they want a mobile version. The page responds at 360, 768, 1024 and 1440 because that is the job, and asking makes it sound like an option.

If they answer two of the seven, that is enough to start. Do not send a second round of questions for the rest.

## When the answer is "you decide"

- **Choose, state the choice with its reason, and move on.** A wrong-but-stated choice is easy to correct; a question back is a delay.
- **Never ask the same thing twice.** If it was not answered, it was delegated.
- **Mark every assumption** in the note and in a comment beside the code that depends on it.
- **If two directions are genuinely equal**, build the one that is more specific to the subject and say what the other was in one line.

## The note, before the build

Seven fields and one closing offer, sent to the person, before any code. It is short because it has to be read.

```
Direction: <one sentence on the idea, in plain words>
Mode: dark, because <one line>  (or light, because ...)
Palette: paper #.., ink #.., surface #.., muted #.., accent #..
Type: <display> for headings and <text> for body, because <one line>
Layout: <what the first screen is, in one line>
Motion: <the one effect, and when it happens>
I assumed: <anything invented, listed plainly>
Change any line and I will rebuild on it.
```

That last line matters. It turns a decision into an offer.

## The decision tables

### The logo decides the palette

Read the logo before you read anything else: how many colours, how heavy, how much space it needs, and what it cannot survive.

- **One colour logo.** That colour is the accent. It is not the background and not the text colour. Take it at full strength for one job, and build the rest of the palette around it.
- **Full colour logo.** Take its least saturated colour as the surface, its most saturated as the accent, and leave the logo itself untouched.
- **Dark logo on light.** The page can be light, and probably should be: a dark mark on a dark page needs a box drawn around it, and a box around a logo is a failure.
- **Light logo on dark.** The page can be dark. Check the logo on the actual background colour at the actual size, not on a swatch.
- **Neutral logo, black or white.** The subject decides the mode, not the logo.
- **Tightly tracked wordmark.** Set the display type tighter than default. **Wide wordmark.** Do not add tracking to the body text to match it; set the display wide and leave the body alone.
- **Geometric mark.** Avoid a display face with round, organic forms. **Round mark.** Avoid a strictly geometric face. The mark and the type should not argue.
- **Never** recolour the logo, put it in a box, add a glow, or stretch it. It sits on a surface that suits it, in one composition.

### The subject and the audience decide dark or light

- **Dark** when the product is used in a focused workspace at night, when the object on screen emits light, or when the audience is technical and expects it: developer tools, media players, trading, game engines, anything with a canvas.
- **Light** when the product is a document, a publication, a marketplace, a physical object, or a tool used in daylight, and when the audience is not technical.
- **When the subject has a physical artifact**, follow the material. Paper is light. Screens are dark. Fabric, wood and stone are warm and matte.
- **When the person has no opinion**, choose the one their competitors do not use. A category where every site is dark is a category where a light page is memorable.
- State the reason in one line. "Dark, because the tool is a canvas and the work happens at night" is a reason. "Dark, because it looks modern" is not.

### The brand's character decides the type

| Character | Display | Text | Avoid |
| --- | --- | --- | --- |
| Precise, technical | Bricolage Grotesque, Space Grotesk | Inter | a decorative serif |
| Editorial, literary | Instrument Serif, Newsreader | Newsreader | a geometric sans display |
| Warm, human | Fraunces, DM Sans | DM Sans | a cold grotesque |
| Quiet, expensive | Instrument Serif | Inter at 300 to 400 | a bold geometric display |
| Playful, game-like | Bricolage Grotesque | Inter | a corporate sans |
| Institutional, careful | Newsreader | Inter | a display face with a strong personality |

Arabic, in the same order:

| Character | Display | Text |
| --- | --- | --- |
| Precise, technical | Alexandria, IBM Plex Sans Arabic | IBM Plex Sans Arabic |
| Editorial, literary | Amiri | Noto Naskh Arabic |
| Warm, human | Tajawal, El Messiri | Almarai |
| Quiet, expensive | Amiri at one weight | Noto Naskh Arabic |
| Playful, geometric | Reem Kufi | Tajawal |
| Institutional | Cairo | Cairo |

Two families, three at most with a mono for code. `fonts.md` has the full shortlist, the pairing rules and the licensing.

### The amount of content decides the layout

- **One message and one action.** A single column, generous, no cards. The type is the design.
- **Three to five short facts.** A split first screen: the argument on one side, the object or the screen on the other.
- **Long-form reading.** A measure column with a margin for notes, not a wide page with a narrow paragraph lost in it.
- **Many comparable items.** A table or a list. Not a grid of cards; cards are for things that are not comparable.
- **A product with screens.** The screen is the first screen. Crop it, do not frame it in a laptop.
- **Nothing but a name and a logo.** A typographic first screen. No illustration, no stock photograph, no abstract shape standing in for the product.

### The product decides the motion

- **A tool that does something.** Show the doing: a cut, a drag, a play, a snap into place. One moment, on load or on scroll.
- **A publication.** Motion for reading only: a reveal, no parallax, nothing that moves while the eye is on a line.
- **A physical product.** Light and material: a slow drift, a shadow that shifts, a highlight that travels. No bounce.
- **A service or an agency.** Restraint. Hover states, one entrance, nothing else.
- **Nothing loops forever** unless the product itself loops. A looping animation on a static product is decoration with a battery cost.

### The logo in the layout

- **Where.** Top left on a page. Centred on a poster or a cover. In the footer on a document. Never in three places.
- **How big.** In a navigation bar, the logo's cap height is about 1.2 times the body text's. On a cover, it can be as tall as the headline's cap height. If it needs a box to be visible, the surface is wrong.
- **Clear space.** At least the height of the mark's counter on every side, and more in a corner.
- **Colour.** Keep it. On a surface that clashes, use a single colour version (ink or paper), never a tint, and never a gradient.

## Write it down in the project

When the decisions are made, put them in a `design.md` at the project root: the palette with roles, the type scale with real sizes, the spacing unit and the two gaps, the radius and border, the shadow recipe, the one motion, and the note above.

The next person, and the next session, reads that file instead of guessing. It is also the fastest way to notice when a build has drifted from the plan.

## When the person gives nothing at all

Say this, once: "I will build it dark, with Bricolage Grotesque and Inter, an accent taken from your logo, and one reveal on load. Tell me if any of that is wrong."

Then build it. Assumptions that are stated are cheap to change and expensive to hide.
