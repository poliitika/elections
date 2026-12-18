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

## Party results

Use the national breakdown, not a district, exit poll or comparison column. Preserve election-time labels. Cite the URL in both `sources` and `results.source`.

| Year | National votes and seats |
| --- | --- |
| 2007 | [Votes and mandates](https://www.vvk.ee/varasemad/r07/pv_aken2.html). Read the party labels from the image alt text in column order. The first two figures are votes and seats (`-` means zero); ignore the comparison with 2003. |
| 2011 | [Election chart](https://www.vvk.ee/varasemad/rk2011/chart_0.html). The first mandate number is the result; a dash means no seats. |
| 2015 | [Voting results](https://rk2015.vvk.ee/voting-results.html). Ignore the change in parentheses. |
| 2019 | [Election results](https://rk2019.valimised.ee/et/election-result/election-result.html). Use the combined independent row. |
| 2023 | [Election result JSON](https://rk2023.valimised.ee/resources/election-result/data.json). `districtNr` is 0; read `units[].votes` and `mandates`, not `previousMandates`. |

Match legal IDs in the [party directory](https://ariregister.rik.ee/est/political_party), including deregistered entities. Former names are documented in the register for [80040344](https://ariregister.rik.ee/est/company/80040344), [80243584](https://ariregister.rik.ee/est/company/80243584) and [80060022](https://ariregister.rik.ee/est/company/80060022). Do not merge legal entities on the basis of political succession alone.

Include zero-seat parties. Never treat independent candidates as a party. Check totals against valid ballots and seats; flag disputed figures with `field: "results"` and identify the party and value in the comment. Omit an incomplete breakdown rather than inventing a residual party.

## Proposing a change

Open an issue or commit a fix on a branch and open a pull request. Include the ID, disputed value, official source and date checked. For unresolved questions add a `flags` entry with `checked_on`, a nonblank English `comment`, an HTTPS `source` and optionally the affected `field`. If resolved, remove only that flag and retain supporting sources in `sources`. Do not change `retrieved_on` for a note-only edit. Run the [checks](../README.md#checks) and explain any methodology changes. Do not include personal data in submissions.
