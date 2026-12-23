# El Niño Américas

A map-first dashboard of the 2026–27 El Niño across the Americas: how strong it is, where it is hitting, who is most at risk and what comes next.

Live site: https://octavio-iz.github.io/El-nino-americas-/

[![The live dashboard: El Niño strength bar, a map of the Americas shaded by hazard, and the list of 20 regions](docs/screenshot.jpg)](https://octavio-iz.github.io/El-nino-americas-/)

## What's on it

- **Map:** 20 regions shaded by hazard or by who is most at risk, with a ring on impacts already reported and a list of regions with dated sources.
- **This week:** a dated weekly briefing, newest first, each item linked to its source.
- **Explained:** how warm Pacific water shifts weather, why agencies publish different numbers, where the event is in its life cycle, dates to watch and early-action funding.
- **History & data:** this event against 1982–83, 1997–98 and 2015–16, plus CSV and JSON downloads.

## Sources

Strength and forecasts come from NOAA's Climate Prediction Center (RONI, the relative Oceanic Niño Index, and NOAA's monthly outlook). Impacts come from national agencies (Ecuador's SNGR, Peru's ENFEN and INDECI, Panama Canal Authority, Colombia's XM, Bolivia's civil defense) and UN agencies (FAO, WFP), as reported directly or by named news outlets. Every figure on the page names its source and date.

## Updating

All live figures sit in the `LIVE`, `FACT`, region and `NEWS` objects near the top of the script in `index.html`. Change them there and every tab updates. The page is two static files with no build step: `index.html` (the page and all English text) and `es.js` (the Spanish text).

## English and Spanish

The EN/ES switch picks the language (`?lang=en` or `?lang=es` in the link, then the last choice, then the browser's language). `es.js` pairs each English sentence with its Spanish.

- When you change or add an English sentence, update its pair in `es.js`: the exact new English text, then the Spanish.
- Dates and plain numbers convert by themselves.
- A sentence without a matching pair shows in English on the Spanish page, so an old translation never shows old figures.
- To list what still needs Spanish, open the page with `?lang=es` and run `untranslated()` in the browser console. It should return an empty list.

## Accessibility

Keyboard-operable tabs (arrow keys), visible focus rings, screen-reader announcements on selection, a region list that mirrors the map, two-finger map pan on phones so one finger scrolls the page, and reduced motion when the system asks for it.
