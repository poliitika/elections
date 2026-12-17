# Parliamentary elections

[Production setup and examples: PHP · Node.js · Python](docs/USAGE.md)

National totals by country, without individual candidate records. [Estonia, 1992–2023](data/ee.json) · [JSON Schema](elections.schema.json) · [Sources and corrections](docs/CONTRIBUTING.md)

Each `data/<country_code>.json` contains an `elections` map. Estonia uses `ee:election:parliament:<year>` for its nine elections in this period. Use the complete ID as a string, not the year alone. `term_id` links to the resulting term in [parliaments](https://github.com/poliitika/parliaments/blob/main/data/ee.json). The election date is polling day, not the start of the parliamentary term.

## Comparing turnout

`voters` counts participants, including invalid ballots. `turnout_denominator` is the published base for `turnout_percent`, **not necessarily the full electoral roll**. Check `turnout_basis` before comparing years:

- Through 2019, `excluding_nonvoting_residents_abroad` excludes permanent residents abroad who did not vote.
- From 2023, `all_registered` includes all voters on the unified list, whether or not they voted.

The published 63.7% in 2019 and 63.5% in 2023 are not directly comparable. We retain the official figures rather than substituting estimates. The 1995 record also has a `flags` entry explaining conflicting participation counts.

## Checks

Run `python3 -B -m unittest discover -s tools` from this repository. To verify all `term_id` links and election dates as well, check out `parliaments` alongside this repository. Without it, the link test is skipped. Use the [shared validator](https://github.com/poliitika/.github#dataset-checks) for the schema, source links and flags.
