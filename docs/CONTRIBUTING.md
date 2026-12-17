# Sources and corrections

## Estonia

Use the election authority's published national totals. Do not fetch candidate rosters. For each polling year, use these sources:

| Field | Source and calculation |
| --- | --- |
| `election_date` | [Previous elections](https://www.valimised.ee/en/previous-elections), Riigikogu rows only. |
| `term_id` | Match that date to the [parliamentary snapshot](https://github.com/poliitika/parliaments/blob/main/data/ee.json). Never infer a term from the year alone. |
| `turnout_denominator`, `voters`, `turnout_percent` | [Riigikogu election statistics](https://www.valimised.ee/en/archive/riigikogu-parliament-elections/riigikogu-elections), Voter turnout: Voters, Voted, Voter turnout (%), respectively. |
| `turnout_basis` | [Methodology change for 2023](https://www.valimised.ee/et/riigikogu-valimistest-muutub-valimisaktiivsuse-arvestamise-metoodika). This is a known change, not a disputed value. |
| `valid_ballots`, `invalid_ballots` | Tally of ballot papers in the same statistics. |
| `electoral_districts` | Election unit indicators: Electoral districts, not Voting districts. |
| `candidates` | Participation in elections: Candidates in total, including independents. |
| `seats` | Types of mandates: sum of personal, district and compensation mandates. |
| 1995 discrepancy | [XI Riigikogu statistical volume, p. 51](https://www.riigikogu.ee/wp-content/uploads/2014/11/XIstatistikakogumik.pdf#page=51). The election archive's total reconciles with the ballot counts. |

## Proposing a change

Open an issue or commit a fix on a branch and open a pull request. Include the ID, disputed value, official source and date checked. For unresolved questions add a `flags` entry with `checked_on`, a nonblank English `comment`, an HTTPS `source` and optionally the affected `field`. If resolved, remove only that flag and retain supporting sources in `sources`. Do not change `retrieved_on` for a note-only edit. Run the [checks](../README.md#checks) and explain any methodology changes. Do not include personal data in submissions.
