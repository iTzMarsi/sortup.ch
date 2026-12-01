---
title: Scanning
nav: Scanning
icon: tempo
mood: excited
mood2: wink
card: Card underneath, read the pile. Continuous scanning, tools, speed and tricks.
desc: How to scan with SortUp: continuous scanning without tapping, set codes and Pokémon numbers, light, zoom, focus, manual entry, undo, feedback by frame, sound or vibration, and scan area.
lead: The scanner is the heart of SortUp. You hold your phone over the card, I read the code and show you the pile. No tapping, no shutter button.
---

## The scanner at a glance

Open the scanner with the big **Scan** button on the home screen or the round button in the middle of the bottom bar.

:::screen scanner "Scanner with the result «Single»"
- .sc-top .pill.grow | **Active session** and game. Tap the game to switch between Yu-Gi-Oh! and Pokémon.
- .sc-top .pill:last-child | **Speed** in cards per minute, measured live.
- .counts | **Counters** for the three piles in this session: [[r]], [[y]], [[g]].
- .visier | **Target area.** This is where the code has to be. Drag it up or down with your finger to move it.
- c:.tools | **Tools:** light, zoom, lock focus, rotate screen, type code, undo.
- .loot .tier | **Result:** pile, code, name, price and rarity. The whole edge glows in the pile colour.
:::

## How to hold your phone

- Hold the phone **flat over the card**, so that the card fills the frame nicely. Too close and it gets blurry.
- The **code has to be in the glowing frame**. On Yu-Gi-Oh! cards it’s to the right below the artwork (`LOB-EN001`), on Pokémon cards at the bottom left (`SVI EN 081/198`).
- As soon as the code is recognised, the scanner shows the result and counts the card. Take the card away, put down the next one.

:::say tip "My trick for big boxes"
Put your phone on a tripod, a stack of books or over the edge of the table and just slide the cards underneath. If the screen ends up upside down for you, tap **rotate screen** once. No holder needed. With **lock focus** it’s even faster.
:::

## What SortUp reads

### Yu-Gi-Oh!

SortUp reads the **set code**. The language doesn’t matter: `LOB-DE001`, `LOB-EN001` and `LOB-G001` all hit the same entry. Old codes without a language code such as `LOB001` work too.

### Pokémon (beta)

For Pokémon, SortUp reads the **number at the bottom left**, for example `SVI EN 081/198`, or `SV2a 201/165` on Japanese cards. On older cards without a readable set code, the app recognises the card by name, HP and attack. For that, the **whole card must be inside the frame**.

If several cards match, SortUp keeps reading briefly (number, attack). If they all belong on the same pile, the card counts without asking. Otherwise a **choice** appears at the bottom with number, set, year and a hint such as «Full Art» or «Reverse». The card's footer stays visible: if the scanner still reads the number, it answers the choice itself. **Check later** marks the card as «check» instead of quietly counting the cheapest.

:::say info
For old Pokémon cards, the settings offer **Scan Pokémon in 4K**. It reads small numbers more sharply but uses more battery, and on some phones the preview stutters. If your phone gets hot or stutters, switch it off again.
:::

## The toolbar

| Tool | What it’s for |
|---|---|
| **Light** | Turns on the flashlight. Helps in dim light and with matte cards. |
| **Zoom** | Enlarges the image. Handy when the phone is further away. |
| **Lock focus** | Freezes the focus, ideal with a tripod. Tap to refocus. |
| **Rotate screen** | Turns the display by 180°. For phones lying the other way round over the card. See [orientation](#scan-area-and-orientation). |
| **Type** | Enter the code by hand, for example for scratched cards. |
| **Undo** | Takes back the last scan. |

## The same card several times

If there are several identical cards on the pile, SortUp counts each one as soon as you **briefly take the card away** and put down the next. Alternatively, tap the result: **tap = same card again (+1)**.

A wrong scan? Tap **Undo**. You can also change quantities afterwards in the session.

## Feedback when a card counts

You don't have to look at the phone to know a card was counted:

- **Counted:** the border flashes wide in the pile colour ([[r]], [[y]] or [[g]]) and the counter at the bottom jumps («+1 · 108»). The result stays until the next card comes.
- **Choice needed:** the border pulses blue.
- **Not recognised:** the card frame turns grey and dashed. Put the card down straight or move a little closer, otherwise type the code.
- **Check:** yellow means look closely or check later.

Under **Settings › Scanning** you can also switch on (both off by default):

- **Sound while scanning:** short beep when counted, double beep for a choice, low tone when not recognised. With headphones it also works at a fair.
- **Vibration per pile:** 1× for [[r]], 2× for [[y]], 3× for [[g]]. Note: the vibration moves the phone exactly while the next card is being read.

## Scan area and orientation

Under **Settings › Scanning** you adapt the scanner to your table:

- **Scan area:** narrow, normal or high. «High» forgives sloppy placement but is a little slower. You can also move it quickly in the scanner itself, with your finger.
- **Scan the whole image:** reads the whole card instead of just the target area. Slower, but useful for unusual cards.
- **Scanner orientation:** if the phone lies flat with its top edge pointing towards you, turn the scanner **upside down** so you can read it from where you sit. The quickest way is the **rotate screen** button in the toolbar, permanently in the settings. With **Automatic** it rotates by itself as soon as the card text is upside down from the phone’s point of view.
- **Start directly in the scanner:** the app opens the camera right away instead of the home screen. Ideal for large amounts.

## Speed options

For pros there are two switches under **Settings › Scanning › Speed** (default: off):

- **Quick confirmation:** one clean reading is enough instead of two identical ones. Saves about one frame per card. Risk: a single misreading counts the wrong card.
- **Quick recount:** the same card counts again as soon as the image is briefly empty. Helps with piles of identical cards. Risk: double counting if the card stays put and is briefly blurry.

:::say warn "If your phone gets warm"
Continuous scanning is demanding for the camera. If the phone gets hot, the scanner saves energy and gets a little slower. Close it for 2 to 3 minutes, then it’s back at full speed.
:::
