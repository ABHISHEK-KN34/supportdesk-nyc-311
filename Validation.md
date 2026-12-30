# Validation record

All checks use the frozen 3–9 February 2025 intake. Run [validate.py](validate.py) with Python assertions enabled.

| Check | Observed result |
|---|---|
| Source integrity | Seven fields matched the original archived extract across 6,054 rows. Additional spreadsheet columns were removed. |
| Keys and dates | 6,054 unique IDs. No negative measured durations. No closures at exactly 48 hours. |
| Excel | Saved PivotTable counts were 6,038 closed, 15 in progress and one open. Total 6,054. |
| Category SQL | Python independently counted all 21 categories using timedeltas. Counts and one-decimal percentages matched. |
| Borough SQL | All five groups matched. 776 measured, 491 over 48 hours. |
| Embedded summaries | Both Power Query inputs decoded to the corresponding CSV content. |
| Power BI Desktop | Opened a clean project copy and refreshed. Requests displayed 6,054, 6,038, 2,297 and 38.0%. Missed collections displayed 776, 776, 491 and 63.3%. The leading bars read 123, 121 and 115. |

The automated live model inspection could not locate the Desktop server. Desktop checks were made in the report interface. No Power BI Service deployment or service-level compliance assessment was performed.
