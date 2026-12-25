# CHANTIER 139 — DESIGN SPEC (extracted from live reference, 1440×900)

## The reference's measured system (trident.security)

**Homepage rhythm** (docH 9941): hero 1102 → gap 160 → ways 900 → gap 160 →
killchain 1160 → gap 160 → runs 2402 → gap 160 → labnotes 803 → gap 160 →
about 796 → gap 160 → CTA 464 (saturated blue) → gap 160 → footer.

**The gap band (the signature)**: 160px total = 40px solid block of the
EXITING section's color + 80px SVG (viewBox 5280×80, crispEdges,
center-anchored) carrying TWO rows of chunky pixel blocks, each 40px tall,
widths variable 40–440 (measured 53 segments, rows y=0 and y=40, the lower
row partially filling the upper row's gaps). Light→dark transitions mirror
with scaleY(-1). This is NOT a thin stair of small notches — it is a
two-row brick demolition edge.

**The CTA band**: h=464, saturated accent color, staircase top edge rising
out of the night gap, vertical hairline rails at margins, one 48px two-tone
headline, one-line sub, one notched mono button.

**Hero (dark)**: layered background (deep gradient + diagonal light streaks
+ dotted noise + center glow); badge with corner brackets; 72-76px/500
two-line headline (line 2 in the light accent tone, same brightness family);
19-20px two-line sub; CTA pair (filled light + ghost dark, r20 pills
site-wide, mono notched button for chrome); the product window cropped by
the fold (top ~y=645 of 1102) carrying a DENSE light dashboard: sidebar
(workspace chip, search, nav w/ active state + counts), greeting row w/ date,
integration banner w/ 2 buttons, coverage row (assets/domains/repos/cloud
accounts + amber "never scanned" chip), open-findings header w/ severity dot
legend + 30-day delta, traffic-light dots + connect chips. TWO floating
overlay cards riding the window: FINDING (label, IDOR title, green
"Reproduced with proof", circular CVSS gauge w/ score) and OPEN FINDINGS
(label, 64px number, delta line, stacked segmented severity bar). The
window sits on a glow platform and fades at its bottom edge.

**Ways band** ("One team. Three ways in."): headline rides the top of the
band; THREE 384×480 cards: square bordered frame, the dithered isometric
pixel-art illustration filling the frame, 30px title row with the arrow at
the right edge, one-line sub. Colored bullet squares before titles.

**Runs band** (h 2402): headline + a numbered staged accordion (5 rows,
active row expanded w/ full body + tool icon strip), paired with a large
node-graph diagram (labeled source nodes → central hub node w/ glowing
connectors → category tiles) and an alert panel (structured key/value
lines, SEVERITY tag, red path branch from the diagram into the panel).

## The grayscale translation (Harch GRAPHITE)

Blue → graphite ladder; the CTA accent = cream band with ink type (the
loudest light/dark moment, as blue is the loudest saturated moment);
periwinkle hero second line → bright silver (#dadde3) on night; severity
dots keep semantic red/amber (evidence states, not decoration).

## Chantier 139 reconstruction queue (weakest first)

1. PixelBand — the two-row brick dither at every 160px gap (site-wide
   component, replacing empty spacers; also the CTA band's own edges).
2. Hero density — ConsoleApp content rows + the two floating evidence
   cards + glow platform + brighter second line.
3. Ways cards — full-frame dithered iso illustrations, corner ticks,
   bullet squares, 30px title + right-edge arrow.
4. Runs band — tool icon strips, alert panel w/ severity + red branch.
5. FinalCta — 464px, pronounced staircase, rails, one-line sub.
