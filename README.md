About 645 million people, 8% of the world, did not get enough to eat in 2025, by FAO's estimate. That is fewer than at the peak after the pandemic (688 million in 2022) but more than in 2017 (548 million). And for the first time in this series, Africa has more hungry people than Asia: 309 million against 292 million. This dataset gives FAO's prevalence and number of undernourished people and the share facing moderate or severe food insecurity, for 184 countries and areas from 2000 to 2025, with annual totals for the world, regions and country groups.

## What stands out

- **The number of hungry people has halved in Asia and grown by two thirds in Africa.** Asia had 583 million undernourished people in 2002 and 292 million in 2025. Africa had 184 million in 2000 and 309 million in 2025, a fifth of its population. Africa's population has grown fast too, so the share is a little lower than in 2000 (20%, against 22%), though it is up from 16% in 2014.
- **The world made progress, then lost some.** The number of hungry people fell from 836 million in 2002 to 546 million in 2014, rose to 688 million in 2022 after the pandemic, and was 645 million in 2025.
- **China went from 127 million to below FAO's threshold.** Mainland China had 127 million undernourished people in 2000-2002 and fewer than 2.5% of its population in 2023-2025. India's number fell from 195 million to 143 million, still the world's largest. Nigeria's rose from 11 million to 52 million (from 9% of the population to 22%).
- **In Somalia and Haiti, half the population is undernourished**: 57% and 51% in 2023-2025, followed by Madagascar, Zambia and Syria (41-42%).
- **Food insecurity is wider than hunger.** In South Sudan, Sierra Leone, Haiti, the Democratic Republic of the Congo and Malawi more than 80% of people faced moderate or severe food insecurity in 2023-2025 (they had to cut the quality or quantity of their food).

## Data

- `data/undernourishment-by-country.csv`: one row per country and three-year period, 2000-2002 to 2023-2025 (4,097 rows). FAO publishes country values only as three-year averages. Prevalence of undernourishment (%), number undernourished (millions), and moderate-or-severe and severe food insecurity (%, from 2014-2016). Where FAO reports only that a value is small (below 2.5%), the number is blank and the `_below` column gives the threshold.
- `data/undernourishment-regions.csv`: annual values, 2000 to 2025, for the world, FAO's regions and subregions, and groups such as least developed countries and income groups (1,092 rows). Groups overlap: do not add them.

## Caveats

- **These are estimates, and FAO revises the whole series each year.** Undernourishment is modelled from food supply and how unequally it is shared, not counted. Each edition of FAO's State of Food Security and Nutrition in the World revises past years, so do not mix numbers from different editions. The latest years are the least certain.
- **Countries with very low hunger are not given a figure**: 64 of the 166 countries with undernourishment data for 2023-2025 are reported only as below 2.5%.
- **Undernourishment is not malnutrition.** It counts people short of dietary energy (calories), not those lacking vitamins or with poor diets.

## Source and licence

FAO, [FAOSTAT Suite of Food Security Indicators](https://www.fao.org/faostat/en/#data/FS) (domain FS), from FAOSTAT's bulk download (`https://bulks-faostat.fao.org/production/Food_Security_Data_E_All_Data_(Normalized).zip`, file dated 9 November 2026), retrieved 12 December 2026 and archived in `archive/`.

Terms, recorded as published. FAO, [Statistical Database Terms of Use](https://www.fao.org/contact-us/terms/db-terms-of-use/en/), which cover FAOSTAT:

> FAO encourages you to use datasets contained in FAO corporate statistical databases for research, statistical, scientific and evidence-based decision-making purposes. You may access, download, create copies, adapt and re-disseminate datasets subject to these Database terms. Unless specified otherwise in their metadata or webpage, all datasets disseminated through FAO corporate statistical databases (see examples in Annex 1) are licensed under the Creative Commons Attribution-4.0 International licence (CC BY 4.0) available here as complemented by the Terms of Use outlined below.

The additional terms: datasets "shall not be used for or in conjunction with the promotion of a commercial enterprise and/or its product(s) or services (s), and/or in any way that suggests that FAO endorses any specific company, products or services", and you "shall not use FAO datasets in a manner that falsifies or misrepresents their content".

Cite as: FAO. 2026. FAOSTAT: Suite of Food Security Indicators. Accessed on 12 December 2026. https://www.fao.org/faostat/en/#data/FS Licence: CC-BY-4.0.

Changes made here: one row per country and period with the indicators as columns, small-value flags split into their own columns, confidence bounds left out (they are in the archive). FAO has not endorsed these changes.

## Upkeep

Frozen snapshot retrieved on 12 December 2026 (FAOSTAT file of 9 November 2026). `scripts/fetch.mjs` downloads the bulk file again and `scripts/build.py` rebuilds both CSVs with checks.
