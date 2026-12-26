# El Niño Américas

A dashboard, built around a globe, of the 2026–27 El Niño across the Americas: how strong it is, where it is hitting, who is most at risk and what comes next.

Live site: https://octavio-iz.github.io/El-nino-americas-/

[![The live dashboard: a globe where weak trade winds and hot water spreading east lead to floods and drought in the Americas](docs/screenshot.jpg)](https://octavio-iz.github.io/El-nino-americas-/)

## What's on it

- **Map:** a globe that opens on a normal year and slides into this El Niño: the trade winds weaken, warm water and storms move east, and the rain shifts. It shows the measured ocean temperature, areas too wet or too dry (solid = reported, striped = expected), a five-step story from the hot water to the people affected, a search by country, U.S. state or city, 20 regions with dated sources, and a view of who is most at risk.
- **Local detail:** zoom in, search a country, or pick South, Central or North America to see rain against normal for each state or province over the last 90 and 30 days, what is reported there and what the national weather service expects. A switch goes back to the areas expected to be wetter or drier.
- **This week:** how strong the event is, deaths by country, dates to watch and a dated weekly briefing, each item linked to its source.
- **Explained:** a 3D model of the Pacific that changes from a normal year to an El Niño year, why agencies publish different numbers, where the event is in its life cycle, dates to watch and early-action funding.
- **History & data:** this event against 1982–83, 1997–98 and 2015–16, plus CSV and JSON downloads.

![Argentina zoomed in: provinces colored by rain against normal, with local flood reports on the map](docs/screenshot-local.jpg)

## Version 1 and what improved

The first version, live until December 25, 2026, was a flat map with a strength gauge and a side list. It is still in the history at [`8716bc8`](https://github.com/octavio-iz/El-nino-americas-/tree/8716bc8dca00ece886bc7cd63efddd334223fb7b).

![Version 1: a dark flat map of the Americas with a strength bar and a list of 20 regions](docs/screenshot-v1.jpg)

- **One message first:** the page opens with what changed and one button, in place of a gauge, 20 markers and a list all at once.
- **Normal year to now:** a short animation compares strong and weak trade winds, so it's clear this is an El Niño. A switch replays it.
- **Cause and effect on the map:** the hot ocean is now visible, and five steps link it to the winds, the rain and the people affected.
- **Real ocean data:** the globe shows NOAA's measured temperatures.
- **3D explainer:** one block of ocean that changes between a normal and an El Niño year replaces two flat drawings.
- **More exact areas:** where only part of a country is affected, only those provinces or states are colored.
- **Corrections:** deaths are listed by country and never added together, hunger figures are updated, and the two NOAA temperature scales are no longer mixed.
- **Phones:** the map now fills the first screen, with the controls in reach below it.

## Sources

Strength and forecasts come from NOAA's Climate Prediction Center (RONI, the relative Oceanic Niño Index, and NOAA's monthly outlook). The ocean on the globe is NOAA's OISST v2.1 (preliminary), compared with 1971–2000. State and province shapes are from Natural Earth. The 3D model and the wind arrows are illustrations, not measurements. Impacts come from national agencies (Ecuador's SNGR, Peru's ENFEN and INDECI, Panama Canal Authority, Colombia's XM, Bolivia's civil defense) and UN agencies (FAO, WFP), as reported directly or by named news outlets. Every figure on the page names its source and date.

## Updating

Everything is in one file, `index.html`, with no build step.

- **Weekly figures:** change the `LIVE`, `FACT`, region and `NEWS` objects near the top of the main script, and every tab updates. The headline and the labels around the globe are `LIVE.headline`, `LIVE.headlineShort` (phones and short screens) and `LIVE.notes`; notes marked `first:1` show on the opening, the rest in step 5. Deaths by country are `LIVE.tolls`; they are never added together.
- **Local reports:** `LOCAL` holds each country's line, figures, place-by-place notes and rain outlook, as English and Spanish pairs, with their sources.
- **Local rain:** `PROV` holds a rain class for each state or province, read from NOAA CPC's percent-of-normal maps (90 and 30 days, 1991–2020 average). It is not automatic yet: when it is redone, change the dates in `RAINMAP` too.
- **Ocean:** run `python3 update_ocean.py` to replace the ocean with NOAA's latest day. It needs Python 3 and an internet connection. It has only been tested with a sample file so far, so check the map before committing.

## English and Spanish

The EN/ES switch picks the language (`?lang=en` or `?lang=es` in the link, then the last choice, then the browser's language). `ES_TEXT`, in the first script of `index.html`, pairs each English sentence with its Spanish.

- When you change or add an English sentence, update its pair in `ES_TEXT`: the exact new English text, then the Spanish.
- Dates and plain numbers convert by themselves.
- A sentence without a matching pair shows in English on the Spanish page, so an old translation never shows old figures.
- To list what still needs Spanish, open the page with `?lang=es` and run `untranslated()` in the browser console. It should return an empty list.

## Accessibility

Keyboard-operable tabs (arrow keys), visible focus rings, screen-reader announcements on selection, a region list that mirrors the map, a pause button for all motion, no motion when the system asks for less, and flat drawings where 3D is not available.
