---
title: Sessions & export
nav: Sessions & export
icon: ordner
mood: happy
mood2: wink
card: Every box its own session. Target quantity, search and CSV export.
desc: Sessions in SortUp: record boxes, pack openings and purchases separately, target quantity with forecast, edit entries, move, search and export as CSV for Excel or Google Sheets.
lead: Every box, every pack and every purchase gets its own session with counter and value. That keeps everything neatly apart.
---

**At a glance**

- A session is a folder for one round of scanning. You always scan into the **active session**.
- Free gives you {{free_sessions}} sessions, from [[pro]] as many as you like.
- Export as CSV or text comes with [[pro]].

## What is a session?

A session is a folder, for example «Box 3», «Old binder» or «Display #4». Every scan lands in the **active session**. There are three kinds:

| Kind | What for | Extra |
|---|---|---|
| **Sorting** | Boxes, binders, collections | Count and value per pile |
| **Pack opening** | Packs, displays, tins | Paid, profit, Ø per pack ([more](../packs/)) |
| **Buying** | Valuing and buying collections | Amount ([more](../buying/)) [[biz]] |

:::screen sessions "Session list with filter by kind"
- .segs | Filter by kind.
- .ses.active | The **active session**. This is where the scanner counts right now.
- l:.ses:nth-of-type(4) .v | Pack openings show the profit, purchases the amount.
- c:.newbtn | Create a **new session**.
:::

## Create a new session

1. Tap **Sessions** at the bottom, then **New session**.
2. Enter a name, for example «Box 3».
3. Choose the kind: sorting, pack opening or buying.
4. Optionally set a **target quantity**, such as the estimated number of cards in the box.

The new session is active right away. To go back to an older one, use **Continue scanning here**.

## The session in detail

:::screen session "A session with target quantity and entries"
- .piles3 | Count and value per pile.
- c:.ttl .chips | **Cards per minute**, your current speed.
- .goalbar | **Target quantity** with a forecast of how long it will take.
- .tag-v | **Variants:** this code exists in several rarities. Tap and choose the real one.
- .tag-w | **Take a closer look:** another print is worth clearly more.
- .tag-g | **Price missing:** marked «check» (physically on Single), please look it up by hand. «Check» has its own filter at the top with count and value.
- .btns2 .p | **Continue scanning here** makes this session active and opens the scanner.
:::

## Edit entries

Identical cards share one row, with a quantity (×3).

- **Tap:** quantity and details, this is also where you choose rarity or variant. Quantity 0 deletes the row.
- **Long press:** select several cards, then delete them or **move them to another session**.
- **Swipe left twice:** the first swipe asks, the second deletes. With several identical cards it removes one.

You can sort by **newest**, **most expensive**, **cheapest**, **name** or **rarity**.

:::say tip
Scanned into the wrong session? Long-press the first card, tap the others, choose **Move to …**.
:::

## Search across all sessions

The **search** in the bottom bar finds cards by name or set code in all sessions and shows where they are and what they’re worth.

:::screen search "Search across all sessions"
- .sfield | Type a name or set code.
- c:.hits | Hits, number of sessions and total value.
- .tag-s | Which session the card is in.
:::

## Export for Excel and Google Sheets

[[pro]] In every session:

- **Export CSV:** a file for Excel or Google Sheets with set code, name, rarity, language read, pile, «check», quantity and price.
- **Export price details (CSV)** in the menu: for each card the Cardmarket values (cheapest offer, 1, 7 and 30-day average, trend) and the US price. Handy for checking prices yourself.
- **Share summary:** a short text with count and value per pile, for WhatsApp or email.

:::say pro
Ideal for listing [[g]] cards on Cardmarket, Ricardo or in your shop: in Excel, filter by the «Pile» column.
:::
