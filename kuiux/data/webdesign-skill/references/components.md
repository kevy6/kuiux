# Components, and whether they belong here

A component you took from somewhere was designed for a page you have never seen. It arrives with its own radius, its own border, its own idea of how much space a row needs and its own accent colour. Dropped into your page unchanged, it is the one element that looks borrowed, and people feel that before they can say why.

This file is the rule, the test, the adaptation, and the parts that go wrong per component.

## The rule, stated once

Nothing ships as it came.

Every component on the page follows it: buttons, cards, inputs, selects, navigation, tables, modals, tabs, toasts, empty states, footers. There are two routes and no third one.

**Route one, licensed.** The component has a licence that allows reuse, and it already shares at least four of the six axes below with your page. Take it, re-skin every value to the page's tokens before it ships, keep the credit the licence asks for, and record the licence and the source in `LICENSES.md`.

**Route two, built.** Everything else. You are looking at how the thing works, the state handling, the keyboard behaviour, the way it composes, the trick in the CSS. Then you write it against your own markup and your own tokens.

`SKILL.md` rule 2 has the test between the two: if you cannot point at a licence line, the code has to be yours.

A component that keeps its own radius, its own shadow, its own spacing and its own motion is not a component of this page. It is a piece of someone else's page sitting in the middle of yours. Re-skinning is not a coat of paint at the end, it is the price of using the thing at all.

## The six axis test

Put the component next to the page's own scale and check six things.

| Axis | The page's value | The component's value | Verdict |
| --- | --- | --- | --- |
| Radius | one scale, for example 16 cards, 12 inputs, 999 pills | a fourth radius that belongs to neither | change it |
| Border | 1px at 8 to 9% white on dark, or 8% black on light | 1px solid grey, or none with a shadow instead | change it |
| Density | padding in multiples of the page's unit | 10px and 14px and 18px, from nowhere | change it |
| Shadow | one recipe: tight contact plus wide soft | one hard drop shadow | change it |
| Motion | 160 to 220ms, ease-out, one property | 300ms on all properties, linear | change it |
| Colour | one accent, one surface, one muted text | its own purple, its own grey | change it |

**A component fits if it shares at least four of the six.** Below that it does not need adapting, it needs rebuilding: the shape was designed for a different page.

## Adapting it, in order

1. **Tokens first.** Radius, border colour, surface, text colour, accent, shadow. These are values, and changing them is safe.
2. **Then spacing.** Put the padding on the page's unit. Re-check the height: a 44px control that becomes 38px is no longer a control on a phone.
3. **Then type.** Restate the font size, line height and weight from the page's scale. A component that brings 13px text into a 15px page reads as a screenshot.
4. **Then motion.** One property, the page's duration and curve. Delete any animation that is decoration.
5. **Then remove what the page does not have.** Extra gradients, extra icons, a badge nobody asked for.
6. **Last, the states.** Hover, focus, active, disabled, loading, error, empty. This is the part the original probably had right, so keep the behaviour even when you change every value.

Never change the structure before the values. Most "bolted on" components are a token problem wearing a layout costume.

## Before and after

A field, taken from a component gallery and adapted to a page whose scale is 16px radius on cards, 12 on inputs, one accent, a 9% white border, and a 160ms ease-out.

Before, as it arrived:

```css
.field input {
  width: 100%;
  padding: 10px 12px;
  border: 1px solid #ccc;
  border-radius: 6px;
  font-size: 14px;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.1);
  transition: all 0.3s;
}

.field input:focus {
  border-color: #7c3aed;
  box-shadow: 0 0 0 3px #ede9fe;
}
```

After, on this page:

```css
.field input {
  width: 100%;
  min-height: 44px;
  padding: 0 12px;
  border: 1px solid var(--line);
  border-radius: 12px;
  background: var(--surface);
  color: var(--text);
  font: inherit;
  transition: border-color 160ms var(--ease-out);
}

.field input::placeholder { color: var(--muted); }
.field input:hover { border-color: rgba(255, 255, 255, 0.16); }
.field input:focus-visible {
  outline: 2px solid var(--accent);
  outline-offset: 2px;
  border-color: transparent;
}
.field input[aria-invalid="true"] { border-color: #ff8f8f; }
```

Six changes, no restructuring: radius from the page scale, border from the page's line colour, a real surface instead of transparent, inherited type, one property in the transition at the page's duration, and a focus ring instead of a glow. The field now looks like it was drawn for this page, because every value in it was.

## Buttons

The button is the one element every visitor looks at, and the one that most often arrives from somewhere else and does not fit. Treat it as the strictest case of the rule, not an exception to it.

### It is made of the page's own values

Height and radius come from the same scale as the cards and the inputs. Size and weight come from the type scale. The fill is the one accent the page already has, and its hover is a shade of that accent, not a second colour. The focus ring is the same ring the fields use.

A button that needed its own colour, its own radius or its own shadow to look right is telling you it does not belong. Fix the button, not the page.

```css
.btn {
  min-height: 44px;
  padding: 0 20px;
  border: 1px solid transparent;
  border-radius: 12px;          /* the input radius, not a new one */
  background: var(--accent);
  color: var(--on-accent);
  font: 600 15px/1 var(--font-sans);
  letter-spacing: -0.01em;
  cursor: pointer;
  transition: background-color 160ms var(--ease-out),
              transform 160ms var(--ease-out);
}

.btn:hover { background: var(--accent-hover); }
.btn:active { transform: translateY(1px); }
.btn:focus-visible {
  outline: 2px solid var(--accent);
  outline-offset: 2px;
}
.btn:disabled {
  background: var(--surface-2);
  color: var(--muted);
  cursor: not-allowed;
}
```

### Two routes

Take a licensed button only if it already shares at least four of the six axes with the page, and then re-skin it to the tokens before it ships. Otherwise build it. Building is usually faster than fighting someone else's padding, and you get to keep the states.

### Every state, because a button with only a default state is a demo

Hover, focus visible, active, disabled, and loading if the action waits on something. Error if the button submits something that can fail.

- **Focus is never removed.** Not `outline: none` with nothing in its place. A real ring, offset from the edge so it reads against any surface.
- **Each state changes one thing.** Hover changes the fill. Active moves it 1px or darkens it. Focus draws the ring. A state that changes fill, scale and shadow at once looks nervous.
- **Disabled looks disabled and says why** in a title or a line next to it. A greyed button with no reason is a dead end.
- **Loading keeps the width.** Swap the label for a spinner without the button shrinking, and set `aria-busy`. If the action can be repeated, block the second press.

### Size and words

44px minimum height at 360. That is a thumb, not a preference.

The label is a verb that says what happens: "Cut the sheet", "Send the file", "Start the export". Not "Learn more", not "Submit", not "Continue". If you cannot name the action, the screen is not finished.

### Glow and gradient, answered plainly

A glow is a state or a signal, not decoration. Use it for focus, for a live indicator, for the one primary action on the screen. A glow on every button is a glow on none.

A gradient on a button has to come from the page's idea: a material, a light source, a brand that actually uses one. Otherwise it is the default look, the one every generated page has, and it will read as such.

### One primary per screen region

A row of three equal primary buttons means nothing is primary. One filled button per region, everything beside it secondary or a plain link. In a form, the primary sits where the reading ends.

### It has to survive a label

Test the button with a long label at 360, and with an Arabic label at 360.

- Let the button grow wider, not taller. `min-height`, never a fixed `height`.
- Do not use `word-break: break-all` or `overflow-wrap: anywhere` on a label. Arabic joins, and breaking mid-join cuts the word in half.
- If the label must wrap, `text-wrap: balance` and a `max-width` in `ch`, and keep the button's padding even on both sides.
- Under `dir="rtl"`, padding is logical (`padding-inline`), the icon moves to the other side, and an arrow icon flips.
- Never shrink the label to fit the button. Shorten the words.

## The rest of the set

The rule is the same for all of them. What follows is the one thing that usually goes wrong.

**Cards.** Radius, border and shadow from the page. In a set, equal visual weight: same padding, same title size, same shadow, whatever the content length. The shadow sits inside the card's edge, not under it as a separate slab. One hover that moves one thing, usually the border or 2px of lift, not both.

**Inputs and selects.** 44px, a real label above the field, and the placeholder is an example, never the label. Errors in words under the field, with `aria-invalid` and the message tied by `aria-describedby`. A select gets its own chevron and keeps the page's radius; the native arrow at a different inset is the giveaway that nobody looked.

**Navigation.** One current state, marked once, with `aria-current`. At 360 it becomes a menu, not a squashed row of six links. A skip link to the main content is part of the nav, not an extra.

**Tables.** Numbers right-aligned, text left, both flipped under RTL. A sticky header once the table is longer than a screen. At 360 either the table scrolls inside a wrapper with a visible edge, or the rows become stacked pairs of label and value. Never seven columns squeezed into 360.

**Modals.** Focus moves in and is trapped, escape closes, a click outside closes, the page behind does not scroll, focus returns to the button that opened it. One primary action inside. At 360 it is a sheet from the bottom, not a box with 12px of margin.

**Tabs.** Real `role="tab"` and `role="tabpanel"`, arrow keys move between tabs, the panel does not jump height when it changes. The indicator moves with a transform, not by re-laying out the row.

**Toasts.** One stack position for the whole page, auto-dismiss with a pause on hover and focus, `aria-live="polite"` for confirmations and `assertive` only for errors. A toast is never the only place an error is said.

**Empty states.** Say what is missing and give the one action that fills it. An illustration with no sentence and no button is a dead end with a picture in it.

**Footers.** The same type scale as the page, one step down in colour, links grouped the way a person would look for them. No giant logo, no second navigation that repeats the header, no badge for whatever built it.

## The check before it ships

1. Keyboard: tab reaches it, space and enter work, escape closes what it opened.
2. Focus: a visible ring, not a removed outline.
3. Disabled and loading: both exist, and neither looks the same as broken.
4. Error and empty: the component says what went wrong, in words.
5. 360, 768, 1024 and 1440: it does not overflow, and its label does not clip at any of them.
6. Direction: it works with `dir="rtl"`, with logical properties and mirrored icons.
7. Both themes: if the page has a light and a dark version, the component does too.
8. Contrast: its text passes at its real size, and its border is visible against the surface.
9. Tokens: search the component's CSS for a value that is not a variable. Each one is either a page token or a decision you have not made yet.
