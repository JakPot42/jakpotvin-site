# Full rooms: the newest three, then a page with all

Date: 30 November 2026. Approved by Jak in chat ("Newest 3 + room page").

## Why

Jak sent 24 new texts at once. Placed by subject, Philosophy and religion lists 8 and Psychology 5. A room on the home
page is one screen tall (`.room { height: 100svh }`, `overflow: hidden`), and an essay in a room's list takes a title,
a sentence and a date: about three fit on a laptop, fewer on a phone. Anything past that would be cut off, unseen.

## What

- A room on the home page lists its three newest texts, as before.
- A room that lists more than three also shows a link under its list: "All 8 in Philosophy and religion".
- That link opens the room's own page, `rooms/<the anchor without s->/` (for example `rooms/philosophy/`), which lists
  every text in the room, newest first: its full title (a link to its page), its date and its sentence. The page is in
  the site's text-page style, with a link back to the room on the home page, a canonical address, a description and
  schema.org CollectionPage data, and it is in the sitemap.
- An essay whose room has a page links to that page from its "place" line; other essays still link to their room on
  the home page.
- Room pages are made afresh on every build, like the essay and paper pages, so a page for a room that is no longer
  full disappears.

## Approaches considered

1. Newest three plus a room page (chosen): scales with every essay added, and gives search engines a page per subject.
2. A room that grows as tall as its list: no new pages, but Philosophy would take about three screens of scrolling,
   which breaks the one-screen rooms.
3. Titles only, every one listed: more fit, but a phone still runs out of room as the list grows.

## Decided while building

- Short screens: three texts with their sentences overflowed a 375 by 667 phone and a phone held sideways (915 by
  412), and the existing overlap test missed it (the caption was pushed off the screen with them). On a phone below
  700 px tall, and on any screen below 500 px tall, a room lists titles and dates only. A browser test checks eight
  sizes.
- A text's body breaks a word that cannot fit its column (`overflow-wrap: break-word`): two papers list 64-character
  checksums, which widened a 320 px phone's page.

## Left to the builder

- Short screens: if three items with their sentences do not fit a short screen (a phone held sideways), the room may
  drop the sentences there; the room's page still has them.
- The checker change made alongside (an allow line may be written `OLD => NEW` when either side holds an equals sign)
  serves one table header in Count Voices to Check, which pdftotext reads as "L=0" where the PDF prints "L = 0".
