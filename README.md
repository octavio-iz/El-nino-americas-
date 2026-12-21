# El Niño Américas

A map-first dashboard of the 2026–27 El Niño across the Americas: how strong it is, where it is hitting, who is most at risk and what comes next.

Live site: https://octavio-iz.github.io/El-nino-americas-/

## What's on it

- **Map:** 17 regions shaded by hazard or by who is most at risk, with a ring on impacts already reported and a list of regions with dated sources.
- **This week:** a dated weekly briefing, newest first, each item linked to its source.
- **Explained:** how warm Pacific water shifts weather, why agencies publish different numbers, where the event is in its life cycle, dates to watch and early-action funding.
- **History & data:** this event against 1982–83, 1997–98 and 2015–16, plus CSV and JSON downloads.

## Sources

Strength and forecasts come from NOAA's Climate Prediction Center (RONI, the relative Oceanic Niño Index, and NOAA's monthly outlook). Impacts come from national agencies (Ecuador's SNGR, Peru's ENFEN and INDECI, Panama Canal Authority, Colombia's XM, Bolivia's civil defense) and UN agencies (FAO, WFP), as reported directly or by named news outlets. Every figure on the page names its source and date.

## Updating

All live figures sit in the `LIVE`, `FACT`, region and `NEWS` objects near the top of the script in `index.html`. Change them there and every tab updates. The page is a single static file with no build step.

## Accessibility

Keyboard-operable tabs (arrow keys), visible focus rings, screen-reader announcements on selection, a region list that mirrors the map, two-finger map pan on phones so one finger scrolls the page, and reduced motion when the system asks for it.
