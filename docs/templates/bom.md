# Bill of Materials

Every part in the build, what it costs, what's left to buy, and when it arrives. You fill in the white columns; the gray ones calculate themselves.

!!! note "A flat (parts-only) BOM"
    One row per unique part, with its quantity for one build. There are no sub-assemblies or indented levels, so the sheet doesn't work with an indented (multi-level) BOM. If a part is used in several assemblies, add up its quantities in one row and say where it's used in Notes.

Version 1.1.0 · released 2026-12-19 · [release notes](#release-notes)

<!-- template-buttons:bom -->

<!-- template-preview:bom -->

This is the released copy, live: scroll it, and click the tabs along the bottom. It's read-only; use **Make a copy** to get your own. The example rows' dates follow today, so they always show what each feature looks like.

## Tabs

| Tab | What it's for |
|---|---|
| BOM | One row per unique part, including obsolete parts. |
| Dashboard (READ ONLY) | The number of builds (the one yellow cell you type in), build cost for one unit and for all builds, spend, cost left to buy, breakdown by subsystem and status, and what's on order. |
| Delivery Timeline (READ ONLY) | Day-by-day chart of every order, from order to arrival, in BOM order. |
| Shopping List (READ ONLY) | Everything still to buy, grouped by supplier, with packs and cost. |
| Document Release | Official versions of your BOM, for example at a build review. |
| Lists | Dropdown values referenced on other tabs (subsystem, bought by). |
| Template History | Release notes for this template. The last row is the version your copy is on. |

## How cost works

- **Pack Price / Pack Size:** what you actually pay and how many come in it ($9.50 for 100 screws). Leave Pack Size blank for single items.
- **Build Cost** = Qty per Build × unit cost: what one build costs. Leaves out spares and leftover pieces. The Dashboard also shows it for all builds.
- **Spent** = Packs Ordered × Pack Price: real money out the door, including leftovers, spares, and obsolete parts.
- **Packs to Buy:** packs still needed to cover Total Need, rounded up to whole packs. It counts whichever is more, pieces ordered or Qty Received, so parts already on hand aren't bought again. Feeds the Shopping List.

## Status and Next Step

Status is worked out from the quantities, against **Total Need** (Qty per Build × number of builds + Spares):

| Status | Meaning |
|---|---|
| Need to order | Pieces ordered don't cover Total Need yet. |
| Ordered | Enough is ordered. |
| Partial | Some has arrived. |
| Received | Qty Received covers Total Need. |
| Set qty | No Qty per Build entered yet. |
| Obsolete | The Obsolete box is ticked. The row keeps its part number and stays in Spent, but drops out of Build Cost and the Shopping List. |

**Next Step** says in plain English what to do: how many more to buy, from which supplier and for how much, the order-by date, which inputs are missing, and "past due, chase <supplier>" once an expected delivery is late. It turns red when something is late.

## Day to day

- **Number of builds:** type it in the yellow cell at the top of the Dashboard (default 1). Total Need, Packs to Buy, the Shopping List and Next Step then cover every build, for example "Need 13 (4 × 3 builds + 1 spare)". Spares are a total, not per build.
- **Ordering:** enter Packs Ordered and Order Date. Status flips to Ordered when the packs cover Total Need.
- **Receiving:** enter Qty Received and Date Received (the latest arrival, for partial deliveries).
- **Planning:** enter Need By (when you need it in hand). Order By = Need By minus Lead Time, and goes red if it has passed while the part still needs ordering.
- **Jump to a part:** on the Shopping List, the Dashboard's On order list and the Delivery Timeline, each Part # is a link to its row on the BOM tab: click it, then the link, to go there and edit (Google Sheets only).
- **Delivery Timeline:** set the yellow cells at the top: Start (`=TODAY()-14` keeps it rolling), Days per column (1 = daily, 7 = weekly) and Subsystem. ◆ estimated arrival, ✓ received, ⚑ need by. Bars: blue ordered, yellow partly received, gray received, red late or landing after Need By, light orange not ordered yet (shown as if ordered today); the collapsible legend at the top uses the same colors.

## Columns

| Column | Typed or auto | What goes in it |
|---|---|---|
| Part # | Typed | `PN-####` (the next free one is on the README). Never reused. |
| Description | Typed | What the part is, specific enough to reorder (size, rating, model). |
| Subsystem | Typed (dropdown) | Which subsystem uses it. |
| Qty per Build | Typed | Pieces needed for one build. Total Need multiplies it by the number of builds. |
| Spares | Typed, optional | Extra pieces to keep on hand, in total (not per build). Not in Build Cost. |
| Total Need (auto) | Auto | Qty per Build × number of builds + Spares. Status checks against this. |
| Supplier | Typed | Where you buy it. The Shopping List groups by this. |
| Link / Supplier P/N | Typed | Product page link or the supplier's part number. |
| Pack Price | Typed | What you pay for one pack (or one item). |
| Pack Size | Typed | Pieces per pack. Blank for single items. |
| Packs Needed (auto) | Auto | Packs it takes to cover Total Need, rounded up. |
| Packs Ordered | Typed | Packs you bought. This marks a part as ordered. |
| Order Date | Typed | When you ordered. Yellow if Packs Ordered is filled without it. |
| Lead Time (days) | Typed | Typical days from order to arrival. |
| Need By | Typed | When you need the part in hand. |
| Qty Received | Typed | Pieces actually in hand. |
| Date Received | Typed | When they arrived. Yellow if Qty Received is filled without it. |
| Bought By | Typed (dropdown) | Who placed the order. |
| Obsolete | Checkbox | Tick instead of deleting the row. The row is struck through. |
| Notes | Typed | Alternates, why this part, the requirement it serves. |
| Status (auto) | Auto | Need to order / Ordered / Partial / Received / Obsolete / Set qty. |
| Next Step (auto) | Auto | What to do next, in plain English. |
| Unit Cost (auto) | Auto | Pack Price ÷ Pack Size. |
| Build Cost (auto) | Auto | Qty per Build × Unit Cost, for one build. |
| Spent (auto) | Auto | Packs Ordered × Pack Price. |
| Pieces Ordered (auto) | Auto | Packs Ordered × Pack Size. |
| Packs to Buy (auto) | Auto | Packs still to buy after what's ordered or already received, whichever is more. |
| Cost to Buy (auto) | Auto | Packs to Buy × Pack Price. |
| Est. Arrival (auto) | Auto | Order Date + Lead Time. |
| Order By (auto) | Auto | Latest date to order and still have it by Need By. |

## Google Sheets and Excel

The template is usable in both apps, including the charts and the Delivery Timeline. Three extra features work in Google Sheets only: pop-up warnings on any edits to the README and READ ONLY tabs, a bright pink warning when any formula in a gray cell is overwritten, and the Part # links to the BOM row (in Excel the Part # shows, but the link doesn't work).

---

## Release notes
???+ note "1.1.0 · 2026-12-19"

    **New features:** each Part # on the Shopping List, the Dashboard's On order list and the Delivery Timeline is a link to its row on the BOM tab, to jump there and edit it (Google Sheets only; in Excel the Part # still shows, but its link doesn't work).

    **Bug fixes:** Packs to Buy counts parts already received: it buys Total Need minus the larger of pieces ordered and Qty Received, so parts on hand aren't bought again. Cost to Buy, the Shopping List and Next Step follow it.

    **Breaking changes:** none. A copy on 1.0.0 can keep working as it is.

    [Download 1.1.0 (.xlsx)](https://github.com/syseng-toolkit/syseng-toolkit.github.io/releases/download/bom-v1.1.0/syseng-toolkit-bom-1.1.0.xlsx)

??? note "1.0.0 · 2026-12-06"

    First release. Flat (parts-only) parts list (PN-####) with pack math, a number-of-builds input, ordering and delivery tracking, and an automatic Status and Next Step. Dashboard, Delivery Timeline and Shopping List (READ ONLY). Document Release tab for the project's own releases.

    [Download 1.0.0 (.xlsx)](https://github.com/syseng-toolkit/syseng-toolkit.github.io/releases/download/bom-v1.0.0/syseng-toolkit-bom-1.0.0.xlsx)
