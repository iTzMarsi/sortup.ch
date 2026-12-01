---
title: Sessions & export
nav: Sessions & export
icon: ordner
mood: happy
mood2: wink
card: Every box gets its own session. History, target quantity, search and CSV export.
desc: Sessions in SortUp: keep boxes, pack openings and purchases separate, target quantity with time estimate, cards per minute, edit, move and search entries, and export as CSV.
lead: Every box, every pack, every purchase gets its own session with counters, value and history. That way everything stays neatly separated.
---

## What is a session?

A session is a folder for one round of scanning: «Box 3», «Old binder» or «Booster display #4». Every scan goes into the **active session**. There are three kinds:

| Kind | For | Extra |
|---|---|---|
| **Sorting** | Boxes, binders, collections | Counters and value per pile |
| **Pack opening** | Boosters, displays, tins | Paid, profit, avg. per pack ([more](../packs/)) |
| **Buying** | Valuing and buying collections | An offer in seconds ([more](../buying/)) [[biz]] |

:::screen sessions "Session list with a filter by kind"
- .segs | Filter by kind: all, sorting, pack opening or buying.
- .ses.active | The **active session**. This is where the scanner is counting right now.
- l:.ses:nth-of-type(4) .v | Pack openings show the profit, purchases show the offer.
- c:.newbtn | Create a **new session**: name, kind and optionally a target quantity.
:::

## Create a new session

1. Tap **Sessions** at the bottom, then **New session**.
2. Enter a name, for example «Box 3».
3. Choose the kind: sorting, pack opening or buying.
4. Optionally set a **target quantity**, such as the estimated number of cards in the box.

The new session becomes active straight away. To switch to an older one, open it and tap **Continue scanning here**.

:::say info "Free: 2 sessions"
On the free plan you have **2 sessions** at the same time, for example one box and one pack opening. Unlimited sessions with history come with Pro and up. See [Plans & subscriptions](../plans/).
:::

## The session in detail

:::screen session "A session with target quantity and entries"
- .piles3 | Number and value per pile.
- c:.ttl .chips | **Cards per minute**, the median of the last 20 scans. Breaks over 10 minutes don’t count.
- .goalbar | **Target quantity** with an estimate of how long it will take.
- .tag-v | **Variants:** there are several rarities under this code. Tap and choose the real one.
- .tag-w | **Take a closer look:** another print is worth considerably more.
- .tag-g | **Price missing:** grey in bulk, please check by hand.
- .btns2 .p | **Continue scanning here** makes this session active and opens the scanner.
:::

## Edit entries

Identical cards are grouped in one row, with a quantity (×3). How it works:

- **Tap:** quantity and details. This is also where you choose the rarity or variant. Quantity 0 deletes the row.
- **Long press:** start selecting. Then delete several cards at once or **move them to another session**.
- **Swipe left twice:** delete the entry.

You can sort by **Newest first**, **Most expensive first**, **Cheapest first** or **Name A–Z**.

:::say tip
Scanned into the wrong session by accident? Long-press the first card, tap the others, choose **Move to …**. Done.
:::

## Search across all sessions

«Where was that dragon again?» The **Search** in the bottom bar looks through all your sessions by name or set code. You see which session the card is in and what it’s worth.

:::screen search "Search across all sessions"
- .sfield | Type a name or set code, at least two characters.
- c:.hits | Hits, number of sessions and total value.
- .tag-s | Which session the card is in.
:::

The first 200 hits are shown, most expensive first. Search more precisely if you want fewer.

## Export for Excel and Google Sheets

[[pro]] Every session has two ways to pass on the data:

- **Export CSV:** a file for Excel or Google Sheets (semicolon-separated, UTF-8). Columns include set code, name, rarity, pile, quantity, price, total and whether the card was scanned or entered by hand.
- **Share summary:** a short text with the number and value per pile, for example for WhatsApp or email.

:::say pro
The export is ideal for listing green cards on Cardmarket, eBay or in your shop. In Excel, simply filter by the «Pile» column.
:::
