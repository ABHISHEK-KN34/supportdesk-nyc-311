# SupportDesk | NYC 311 closure times

**Which requests should a sanitation supervisor review first?** Missed collections and snow or ice accounted for **976 of 2,297 long waits (42.5%)**. Only six cases separated them. Start with five case histories from each category and check where residents stopped receiving updates.

![Top five categories by long waits, including 491 missed collections and 485 snow or ice cases](docs/results.png)

[Walkthrough](Walkthrough.md) · [Executed notebook](analysis.ipynb) · [Excel PivotTable](Status.xlsx) · [DAX](Measures.dax) · [Validation](Validation.md)

## Explore the report

1. Choose **Code → Download ZIP** and extract the complete folder.
2. Open **SupportDesk.pbip** in Power BI Desktop on Windows. Select **Home → Refresh** to load the two embedded summaries. No database connection or path changes are required.
3. On **Requests**, compare the two charts. Select **Graffiti** to see why 299 long waits can represent a larger share than 491 missed collections. Clear the selection by clicking empty space.
4. Open **Missed collections** to compare the five boroughs. Hover over a bar to check the number of measured closures.

Without Power BI, open [Mind-Map.html](Mind-Map.html) locally after extraction. Choose any phase for its explanation, chart and source file. GitHub shows the HTML source. The static map below works directly on GitHub.

## Project mind map

![Six phases covering the decision, intake, preparation, measurement, evidence and follow-up](docs/mind-map.png)

## Phase 1 · Define a long wait

The question is how often a request took more than 48 calendar hours to close. Exactly 48 hours counts as within the benchmark. This is an illustrative threshold. NYC service commitments may differ by request type. Closure time alone cannot establish when a resident first heard back or whether the issue was resolved.

## Phase 2 · Check the intake

The [snapshot](requests.csv) contains **6,054 distinct requests** created for the NYC Department of Sanitation from 3 through 9 February 2025, local time. Closures may occur later. The seven fields include request ID, creation and closure times, category, borough, status and intake channel. Addresses and free text are excluded.

## Phase 3 · Separate intake from measured closures

[Python](pipeline.py) checks required fields, creation dates and negative durations. A SQLite primary key rejects duplicate IDs. The [status breakdown](status.csv) explains why the denominator changes.

| Status | Requests | Used for the rate |
|---|---:|---:|
| Closed | 6,038 | 6,038 |
| In Progress | 15 | 0 |
| Open | 1 | 0 |
| **Total** | **6,054** | **6,038** |

The 16 unfinished requests could also have long waits. Counting them as quick closures would understate waiting time.

## Phase 4 · Calculate volume and rate

[Category SQL](analysis.sql) counts requests and measured durations separately. **2,297 ÷ 6,038 = 38.0%** of measured closures took over 48 hours. The [Power BI measures](Measures.dax) divide summed counts so a category with one case does not carry the same weight as one with 1,076.

Graffiti had **299 of 363** long waits (82.4%). Missed collections had **491 of 776** (63.3%). Prioritize the former to investigate a high rate and the latter to examine more affected requests.

## Phase 5 · Test whether the ranking changes

![Brooklyn recorded 123 long waits, Staten Island 121 and Queens 115. The Bronx recorded 62 of 85, or 72.9%.](docs/borough.png)

[The borough query](borough.sql) narrows the analysis to missed collections. Queens ranked second by requests (197), ahead of Staten Island (175). Staten Island moved into second place by long waits (121 versus 115). All five boroughs sum to **491** long waits. Population, collection schedules and reporting habits could affect comparisons.

## Phase 6 · Turn the findings into a review

Sample five missed collections and five snow or ice requests that took over 48 hours. Record the first assignment, handoffs, attempted visits and resident updates from internal histories. Those histories are absent from this extract. Compare several weeks and service-specific targets before changing staffing.

See the [sample resident reply and review checklist](Walkthrough.md#resident-reply) for a practical follow-up.

## Reproduce the analysis

Run from the extracted directory with Python 3.10 or newer. All three scripts use the standard library. Close Power BI before re-embedding the summaries.

~~~powershell
python pipeline.py
python embed.py
python validate.py
~~~

The pipeline rebuilds the local tickets table and three CSV summaries. The second command embeds the two report summaries in the model. The last checks this fixed snapshot against the CSVs, Excel counts and embedded data. The charts in this README are static.

## Source and scope

[NYC Open Data · 311 Service Requests](https://data.cityofnewyork.us/d/erm2-nwe9). The [source query](Walkthrough.md#source-query) may return revised records. This single winter week cannot describe year-round demand.

AI assistance was used to prepare code, documentation, visuals and checks. The [validation record](Validation.md) distinguishes calculations from proposed operational actions.
