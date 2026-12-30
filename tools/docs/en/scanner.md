---
title: Scanning
nav: Scanning
icon: tempo
mood: excited
mood2: wink
card: Card under the phone, read the pile. Continuous scanning, tools, speed and tricks.
desc: How to scan with SortUp: continuous scanning without tapping, set code and Pokémon number, light, zoom, focus, typing a code, undo, feedback by frame, sound or vibration, and scan area.
lead: You hold your phone over the card, I read the code and show you the pile. No tapping, no shutter button.
---

**At a glance**

- Phone flat over the card, code in the glowing field, done. Counting happens by itself.
- Same card again: take it away briefly and put it back, or tap **+1** next to the result.
- Counted wrong? **Undo** in the toolbar.

## The scanner at a glance

You open the scanner with **Scan** on the home screen or the round button at the bottom centre.

:::screen scanner "Scanner showing «Single»"
- .sc-top .pill.grow | **Active session** and game. Tap the game to switch between Yu-Gi-Oh! and Pokémon.
- .sc-top .pill:last-child | **Speed** in cards per minute.
- .counts | **Counters** for the three piles in this session.
- .visier | **Target area.** The code has to be here. Drag it up or down with your finger.
- c:.tools | **Tools:** light, zoom, lock focus, rotate screen, type a code, undo.
- .loot .tier | **Result:** pile, code, name, price and rarity. The edge glows in the pile colour.
:::

## How to hold your phone

- Hold the phone **flat over the card** so it fills the frame well. Too close gets blurry.
- Yu-Gi-Oh!: the **code must be in the glowing field**, to the right under the picture.
- Pokémon: put the **whole card inside the frame**. A few millimetres sticking out are still read. Text from neighbouring cards, for example in a binder, is ignored.
- Once the card is recognised, the scanner shows the result and counts it. Card away, next one in.

:::say tip "My trick for big boxes"
Put the phone on a tripod or a stack of books and just slide the cards underneath. If the screen is upside down for you, tap **rotate screen** once. With **lock focus** it gets even faster.
:::

## What SortUp reads

### Yu-Gi-Oh!

SortUp reads the **set code**. The language doesn’t matter: `LOB-DE001`, `LOB-EN001` and `LOB-G001` all lead to the same entry. The **G** is the language code that very early German prints carry instead of DE. Codes without any language code like `LOB001` work too. The CSV still lists the language that was read in its own column.

Dark cards (Xyz, Link, traps) are read a second time with more contrast and light on dark if SortUp hasn’t found a code after half a second. The result appears as a slim bar at the bottom so the card stays visible.

### Pokémon

SortUp reads the **number at the bottom left**, for example `SVI EN 081/198`, or `SV2a 201/165` on Japanese cards (experimental mode, Settings › Games). Older cards without a readable set code are recognised by name, HP and attack. For that, the **whole card has to be in the frame**.

If several cards match and they belong to different piles, a **choice** appears at the bottom with number, set and hints like «Full Art» or «Reverse». If the scanner still reads the number, it picks by itself. Tap **Check later** and the card is marked «check», with the cheapest option as a provisional value. Put it on [[g]]. If the scanner then reads the card clearly, it replaces the entry until you take the card away.

:::say info
**Scan Pokémon in 4K** (Settings › Games, default: off) reads the small numbers on old cards more sharply. It uses more battery. If the phone gets hot or the preview stutters, switch it off again.
:::

## The toolbar

| Tool | What for |
|---|---|
| **Light** | Torch, for dim light or matte cards |
| **Zoom** | Enlarges the image when the phone is further away |
| **Lock focus** | Freezes the focus, ideal with a tripod. Tapping refocuses. |
| **Rotate screen** | Turns the display by 180° when the phone lies upside down over the card |
| **Type** | Enter a code by hand, for scratched cards for example |
| **Undo** | Takes back the last scan |

## The same card several times

With several identical cards in front of you, take the card **away briefly** and put the next one down. In a binder, where the picture never goes fully empty, the same card counts again once it has been out of view for about **3 seconds**. Or tap **+1** next to the result. You can also change quantities later in the session.

Tapping the **result itself** opens the card info: how the price is worked out, other rarities to switch to and **View on Cardmarket**. Nothing is counted when you do.

## Feedback when a card counts

- **Counted:** the edge flashes in the pile colour, the counter at the bottom jumps.
- **Choice needed:** the edge pulses blue.
- **Not recognised:** the card frame turns grey and dashed. Lay the card straight, move a little closer or type the code.
- **Check:** a grey frame means choice open or price missing. Put the card on [[g]].
- **Take a closer look:** a golden frame means another version could be worth more.

Under **Settings › Scan** you can also switch on (default: off):

- **Sound while scanning**, with headphones handy at a fair too.
- **Vibration per pile:** 1× for [[r]], 2× for [[y]], 3× for [[g]]. But the vibration moves the phone just when the next card is being read.

## Scan area and orientation

Under **Settings › Scan**:

- **Scan area:** Narrow, Normal or High. «High» forgives sloppy placing but is a little slower. In the scanner itself you move the area with your finger.
- **Scan the whole image:** reads the whole camera picture instead of only the target area (Yu-Gi-Oh!: the strip, Pokémon: the frame). Slower, but helpful with unusual cards.
- **Scanner orientation:** if the top of the phone points towards you, turn the scanner **upside down**. Quickest with **rotate screen**, permanently here. **Automatic** turns it by itself.
- **Start directly in the scanner:** the app opens the camera right away.

## Speed options

Two switches for pros under **Settings › Scan › Speed** (default: off):

- **Quick confirmation:** one clean reading is enough. Faster, but a misread can count the wrong card.
- **Quick recount:** the same card counts again as soon as the picture is briefly empty. Handy with many identical cards, but it can count twice.

:::say warn "When the phone gets warm"
If the phone gets hot, the scanner slows down a little. Close it for 2 to 3 minutes, then it’s back to full speed.
:::
