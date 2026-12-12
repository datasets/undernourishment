# Provenance

Retrieved 2026-12-12 by `scripts/fetch.mjs`. No key or login. Request header `User-Agent: datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)`.

## What was fetched

| File here | Source | Notes |
|---|---|---|
| `fs.zip` | https://bulks-faostat.fao.org/production/Food_Security_Data_E_All_Data_(Normalized).zip | FAOSTAT Suite of Food Security Indicators, normalized CSV (52 MB unzipped; inner files dated 2026-11-09) plus area, item, element and flag code lists. Kept zipped, byte for byte. |
| `fao-statistical-database-terms-of-use.html`, `fao-terms-and-conditions.html` | https://www.fao.org/contact-us/terms/db-terms-of-use/en/ and https://www.fao.org/contact-us/terms/en/ | Copied from github.com/datasets/forest-area (retrieved there 2026-12-05; scripts emptied, a social-profile token redacted). FAOSTAT is one of FAO's corporate statistical databases these terms cover. |

`sources.json` records the zip's URL, size, sha256 and retrieval date.

## What the build does

`scripts/build.py` keeps four items for countries (3-year averages: 210041 prevalence of undernourishment, 210011 number undernourished, 210091 moderate or severe food insecurity, 210401 severe food insecurity) and two for regions and groups (annual values: 210040, 210010), element "Value" only (confidence bounds stay in the archive). Areas with FAOSTAT code 5000 or above are regions and groups, plus 420 (Sub-Saharan Africa) and 351 (China including Hong Kong, Macao and Taiwan); 41 (China, mainland) and the separate territories stay as countries. Values like "<2.5" become a blank value and a threshold in the `_below` column.

Checks (the build stops if any fails): no duplicate area-period-item; periods span three years; percentages not above 100; severe food insecurity not above moderate-or-severe; world series from 2000 to at least 2025; world 2024 undernourished between 500 and 800 million; at least 180 countries.

## Licence

FAO Statistical Database Terms of Use: CC BY 4.0 as complemented by additional terms (no endorsement; no use with the promotion of a commercial enterprise; no misrepresentation; citation in a set form). Quoted in the README.
