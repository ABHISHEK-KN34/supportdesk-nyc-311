# SupportDesk walkthrough

## Reproduce the two decisions

**Category review.** On Requests, start with 6,054 received, 6,038 measured, 2,297 over 48 hours and 38.0%. Read the left chart for workload and the right chart for rates. Highway Condition has 19 long waits in 19 closures. Institution Disposal Complaint has one in one. Their identical rates conceal very different sample sizes.

**Borough comparison.** Switch to Missed collections. The two pages use separate summaries, so category selections do not carry over. Check [borough.csv](borough.csv) for both rank columns. Brooklyn leads by long waits, while the Bronx has the highest share. Each borough has complete closure times for this category.

## Follow a record

The [pipeline](pipeline.py) converts each timestamp pair into elapsed hours. SQLite stores one row per request. Missing durations stay NULL. The three SQL files group by status, complaint type or borough. The last grouping only covers missed collections. Never add the two report tables together.

Open [analysis.ipynb](analysis.ipynb) for the executed queries. To run them again, use a Python kernel in the project folder. The first code cell rebuilds the local database.

## Excel PivotTable

Download [Status.xlsx](Status.xlsx) and open the Status sheet. The PivotTable counts unique_key by status from the Requests sheet. IDs are unique, so a simple count is sufficient. Compare with [status.sql](status.sql). The optional [Windows script](BuildStatus.ps1) regenerates the workbook with locally installed Excel. Save a copy of any edits before rebuilding.

## Resident reply

> I’m sorry your collection was missed. Please send your 311 reference through our private support channel so I can check the latest service notes, any attempted pickup and the next scheduled collection. I’ll share the next confirmed step once I’ve checked the record.

This is a sample reply. No resident was contacted.

| Review field | What to check |
|---|---|
| Assignment | How long before a team accepted the case? |
| Handoffs | Did responsibility change without an update? |
| Service attempt | Was there an access problem or a rescheduled visit? |
| Communication | When did the resident last receive a confirmed next step? |

## Source query

NYC Open Data provides one row per service request. [Download the same selection](https://data.cityofnewyork.us/resource/erm2-nwe9.csv?%24select=unique_key,created_date,closed_date,complaint_type,borough,status,open_data_channel_type&%24where=created_date%20%3E%3D%20'2025-02-03T00%3A00%3A00'%20AND%20created_date%20%3C%20'2025-02-10T00%3A00%3A00'%20AND%20agency%3D'DSNY'&%24order=unique_key&%24limit=50000).
