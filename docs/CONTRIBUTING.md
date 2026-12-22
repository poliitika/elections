# Sources and corrections

## Estonia

Match the election series as well as the year. For the modern series, use the election authority's published national totals and aggregate tables. The historical section identifies the tables used for prewar counts.

### Prewar Riigikogu

The State Central Bureau of Statistics grouped affiliated district lists for national seat allocation. Its tables supply the group labels and votes, in `results.other_lists`, and the number of candidates returned from each constituency, in `districts.elected_candidates`. Each election used ten constituencies. Voters chose a list and could mark a candidate preference. The reports tabulate list votes and preferences separately.

| Election | National turnout and ballots | Lists, votes and seats |
| --- | --- | --- |
| 27–29 November 1920 | The official history gives 653,618 eligible voters and 474,527 participants. Subtract the 471,228 valid list votes to obtain 3,299 invalid ballots. [Riigikogu history](https://www.riigikogu.ee/tutvustus-ja-ajalugu/riigikogu-ajalugu/i-riigikogu-koosseis/) | The comparison in the 1923 report gives 18 groups, including the two separate Russian entries. [1923 report, table 5](https://www.digar.ee/viewer/et/nlib-digar:378888/327057/page/59) · [Päevaleht, 17 December 1920](https://dea.digar.ee/?a=d&d=paevalehtew19201217.2.19) |
| 5–7 May 1923 | Table 1 adds 5,914 participants whose sex was unrecorded to 471,370 in the sex breakdown. The later series gives 702,542 electors and 67.9% turnout. [1923 report, table 1](https://www.digar.ee/viewer/et/nlib-digar:378888/327057/page/14) · [1932 report p. 8](https://www.digar.ee/viewer/et/nlib-digar:378891/327056/page/10) | Use the 25 May allocation for all 26 groups and the 1926 comparison for revised constituency totals. The printed cells for `Vene ühendatud` sum to 15,829, against 18,829 nationwide. The record leaves the group-by-district breakdown absent. [1923 report pp. 74–75](https://www.digar.ee/viewer/et/nlib-digar:378888/327057/page/62) · [1926 report, table 4](https://www.digar.ee/viewer/et/nlib-digar:378886/327080/page/36) |
| 15–17 May 1926 | 715,783 electors and 526,901 participants include the armed forces. [1926 report p. 7](https://www.digar.ee/viewer/et/nlib-digar:378886/327080/page/9) · [Table 1](https://www.digar.ee/viewer/et/nlib-digar:378886/327080/page/25) | Take seats returned by district from the 1926 report. Its ten counts sum to 100. The comparison printed in 1929 sums to 104 for 1926. [1926 report p. 20](https://www.digar.ee/viewer/et/nlib-digar:378886/327080/page/19) · [Table 4](https://www.digar.ee/viewer/et/nlib-digar:378886/327080/page/36) |
| 11–13 May 1929 | 733,250 electors and 508,106 participants include the armed forces. [1929 report p. 7](https://www.digar.ee/viewer/et/nlib-digar:378882/327079/page/9) · [Table 1](https://www.digar.ee/viewer/et/nlib-digar:378882/327079/page/27) | Take the 11 groups from the allocation table and use the 1929 columns of the district comparison. [1929 report p. 22](https://www.digar.ee/viewer/et/nlib-digar:378882/327079/page/21) · [Table 4](https://www.digar.ee/viewer/et/nlib-digar:378882/327079/page/38) |

#### 1932 Riigikogu

The State Central Bureau of Statistics report records voting on 21–23 May in ten constituencies. Printed p. 8 gives 747,528 eligible voters including the armed forces. Table 1 gives 503,900 voters, 500,512 valid ballots, 3,388 invalid ballots and 1,371 voting districts including 36 military districts. The civilian-only figures are 737,930 eligible voters and 495,313 voters. [Report p. 5](https://www.digar.ee/viewer/et/nlib-digar:378891/327056/page/7) · [Report p. 8](https://www.digar.ee/viewer/et/nlib-digar:378891/327056/page/10) · [Table 1](https://www.digar.ee/viewer/et/nlib-digar:378891/327056/page/22)

Use the nine groups' national votes from table 2 and their seats and district votes from table 4. Each group can combine several district lists. Voters selected a list and could underline a preferred candidate. Table 5 counts preferences separately and its Valga–Võru–Petseri valid-vote sum differs by one from table 4. The table 4 group and district sums reconcile with the national totals, so use them throughout. `elected_candidates` comes from the bottom row of table 4. [Table 2](https://www.digar.ee/viewer/et/nlib-digar:378891/327056/page/23) · [Tables 5 and 6](https://www.digar.ee/viewer/et/nlib-digar:378891/327056/page/35) · [Table 4](https://www.digar.ee/viewer/et/nlib-digar:378891/327056/page/41)

Count each occupied candidate position in table 6, printed pp. 45–50, once per list. Count a wrapped name as one position and skip dashes. The 1,890 entries include people appearing on more than one list. The label `candidate_basis: list_entries` applies to the national, group and district counts. [Table 6](https://www.digar.ee/viewer/et/nlib-digar:378891/327056/page/35)

For `list_vote_target`, check the [Riigikogu system](https://www.valimised.ee/en/estonian-elections-nutshell/ascertaining-results/ascertaining-election-results-riigikogu-elections) and [historical rules](https://www.valimised.ee/sites/default/files/uploads/misc/Valimised_Eestis_1992-2015.pdf#page=27), PDF pp. 27–34. For European elections, [PDF pp. 116–118](https://www.valimised.ee/sites/default/files/uploads/misc/Valimised_Eestis_1992-2015.pdf#page=116) document the open lists in 2004, closed lists in 2009 and return to candidate votes in 2014. See the 2019 detailed table headings and current European rules below for 2019 and 2024. The value describes the ballot, not the method of distributing seats.

#### 1938 Riigivolikogu

The 24–25 February poll elected the lower chamber in single-member constituencies. Voting took place in 72 constituencies. In the other eight, the sole candidate was returned under §§ 40 and 71 of the election act. Use only the contested constituencies when checking a turnout denominator tied to voting. The upper chamber had its own selection rules. [Election act](https://dea.digar.ee/?a=d&d=AKriigiteataja19370903.2.5) · [Riigikogu history](https://www.riigikogu.ee/tutvustus-ja-ajalugu/riigikogu-ajalugu/vi-riigikogu-riigivolikogu-ja-riiginoukogu/) · [Ühisuudised, 4 March](https://dea.digar.ee/?a=d&d=uhisuudised19380304.2.18)

The national totals remain unverified. *Päevaleht* of 28 February reports 640,060 eligible voters in the contested constituencies and 446,147 ballots found valid so far. The 10 March committee report still lists seven pending constituency decisions. *Elu* of 4 April uses the same electorate but gives 446,142 participants and describes its numbers as preliminary. The National Archives catalog lists the consolidated returns under ERA.84.1.1794. Check those tables for the final counts and treatment of uncontested constituencies before adding a result. [Päevaleht](https://dea.digar.ee/?a=d&d=paevalehtew19380228.2.20) · [Meie Maa, 10 March, PDF p. 1](https://dea.digar.ee/?a=is&oid=meiemaaew19380310&type=staticpdf#page=1) · [Elu](https://dea.digar.ee/?a=d&d=eluvoruvalgapetseri19380404.1.5) · [Archive inventory](https://ais.ra.ee/et/description-unit/view?id=110700230065)

### Municipal councils

Use the [calendar](https://www.valimised.ee/en/previous-elections) for the regular election day and the [municipal archive](https://www.valimised.ee/et/valimiste-arhiiv/kohaliku-omavalitsuse-volikogu-valimised/toimunud-kohaliku-omavalitsuse-volikogu) for the national summary. Use *Valijaid*, not population, as the denominator. Preserve the archive's count of councils, constituencies, voting districts, candidates and mandates. In 2021, 448 voting districts used 524 rooms. Neither measure counts constituencies. In 2025, the [aggregate tree](https://kov2025.valimised.ee/resources/candidates/election-tree.json) has 78 municipalities and 85 constituencies; [detailed results](https://kov2025.valimised.ee/resources/detailed-voting-result/data.json) show 356 reporting polling stations. Check candidate voting against [historical rules](https://www.valimised.ee/sites/default/files/uploads/misc/Valimised_Eestis_1992-2015.pdf#page=90), PDF pp. 90, 92–95, and [current rules](https://www.valimised.ee/et/valimiste-meelespea/tulemuste-kindlakstegemine/valimistulemuste-kindlakstegemine-kohaliku).

For 1993–2013 compare the [consolidated tables](https://www.valimised.ee/sites/default/files/uploads/misc/Valimised_Eestis_1992-2015.pdf#page=99). Use PDF pp. 99 and 104 for 1996 ballot counts, pp. 99 and 107 for 1999 participation, and pp. 99 and 115 for 2013 valid ballots. For 2021 use the [detailed count](https://kov2021.valimised.ee/resources/detailed-voting-result/data.json) and [list totals](https://kov2021.valimised.ee/resources/election-result/data.json) rather than the conflicting archive split. See `flags` for alternatives. Never assign a difference to a list or municipality by subtraction.

For `municipal.councils`, use the *Kandidaate kokku* and *Mandaate* table in the [2021](https://www.valimised.ee/et/valimiste-arhiiv/kohaliku-omavalitsuse-volikogu-valimised/kohaliku-omavalitsuse-volikogu-valimised-2021) and [2025](https://www.valimised.ee/et/valimiste-arhiiv/kohaliku-omavalitsuse-volikogu-valimised/kohaliku-omavalitsuse-volikogu-valimised-2025) archives. Join each row exactly once by full name to the matching aggregate `candidates/election-tree.json` linked in `council_sources`. Tallinn and Tartu city appear directly under the country; other municipalities are under counties. Keep source `code` as a string. Check blank cells against `numberOfCandidatesByPolAssocType` and the row total before using zero.

For council turnout use the [2021](https://opendata.valimised.ee/api/KOV_2021/POSTELECTION_PARTICIPATION_INFO.xml) and [2025](https://opendata.valimised.ee/api/KOV_2025/POSTELECTION_PARTICIPATION_INFO.xml) post-election XML. Match council codes and check names. Read `totalVotersInList` and `votedCount` from each council’s `participationInfoRow`. Include the two top-level cities, but not the county subtotals or `0000`. Check the 15 county sums, then both national totals. The 2025 national *Eelhääletanuid* count (162,415) excludes online voting; the report does not publish a combined advance total. Do not substitute the preliminary figure.

Sum only `electoral_district` nodes by `nr`, excluding Tallinn's overlapping `citywide_lists`. Viimsi's district count is blank in the second 2025 mandate table; its tree has one district. Compare all candidate counts, district counts and seats against the country totals.

For `municipal.results` use the national [2017 vote table](https://kov2017.valimised.ee/valimistulemus.html) and the [2017 archive](https://www.valimised.ee/et/valimiste-arhiiv/kohaliku-omavalitsuse-volikogu-valimised) for candidacies and seats. In 2021 and 2025 use `election-result/data.json` (not the party-only summary) and aggregate the candidate tree's district children by type. Match only party labels to legal names in force on polling day. Do not retain local alliance or independent names. No nationwide seat allocation is inferred from national vote shares.

**Scope and eligibility.** A regular election date need not cover every council vote. The [archive of additional elections](https://www.valimised.ee/et/toimunud-valimiste-arhiiv) documents the deferred Kihelkonna election (1995), Püssi's delayed 2002 vote and a repeat in Vinni district 1. Do not count repeat voting as an extra constituency. The 2025 [Jõhvi and Toila merger](https://www.valimised.ee/et/volikogu-liikmete-arv-sugisestel-valimistel-veidi-vaheneb) produced one 21-seat council.

Use the electoral rolls in force at each poll. The registration and residence rules for noncitizens differed in [1996](https://www.riigiteataja.ee/akt/28535) and [1999](https://www.riigiteataja.ee/akt/77620). The [voting age change](https://www.riigiteataja.ee/akt/122012016007) first applied in the 2017 regular election. Compare [2021](https://www.riigiteataja.ee/akt/103012020011) with [2025](https://www.riigiteataja.ee/akt/120052025003): in 2025 third-country citizens were no longer eligible, but qualifying stateless residents were. The change in roll size is not a count of people losing voting rights.

**Online ballots.** Use KOV rows in the [internet voting statistics](https://www.valimised.ee/et/valimiste-arhiiv/elektroonilise-haaletamise-statistika) and the published group sums through 2021. These are not always the same measure as the advance-voting column. The 2013 and 2021 group totals do not support subtracting the separately listed invalid ballot again. Check the 2025 [participation notice](https://www.valimised.ee/et/tapsustatud-andmetel-osales-kohalikel-valimistel-592-valijatest) against `status.eVoters` and `status.eVotes` in the detailed result: 270,818 before removing invalid ballots and 270,815 after.

### European Parliament

Use the [previous elections calendar](https://www.valimised.ee/en/previous-elections) for polling dates and [European election statistics](https://www.valimised.ee/et/valimiste-arhiiv/euroopa-parlamendi-valimised/toimunud-euroopa-parlamendi-valimised) for turnout (one decimal), ballot totals, administrative units and candidate totals. Estonia forms [one electoral district](https://www.valimised.ee/en/estonian-elections-nutshell/ascertaining-results/ascertaining-election-results-european-parliament); `1` is the dataset's sole district key, not a county code. Match each party to the contemporary registration code and preserve the source label.

| Year | Votes and seats | Candidate counts by list |
| --- | --- | --- |
| 2004 | [National results, PDF p. 122](https://www.valimised.ee/sites/default/files/uploads/misc/Valimised_Eestis_1992-2015.pdf#page=122) | [Candidate statistics](https://vvk.ee/varasemad/ep04/statistika1.html), sum both columns |
| 2009 | [National results, PDF p. 126](https://www.valimised.ee/sites/default/files/uploads/misc/Valimised_Eestis_1992-2015.pdf#page=126) | [Registration notice](https://vvk.ee/varasemad/ep09/index.php?id=11112) |
| 2014 | [National results](https://ep2014.vvk.ee/voting-results.html) | [National list groups](https://ep2014.vvk.ee/detailed.html) |
| 2019 | [National results](https://ep2019.valimised.ee/et/election-result/index.html), subject to the timing below | [National list groups](https://ep2019.valimised.ee/et/voting-result/index.html) |
| 2024 | [National results](https://ep2024.valimised.ee/resources/election-result/main-et.html) | [Election tree](https://ep2024.valimised.ee/resources/candidates/election-tree.json), `details.numberOfCandidates` |

Combine independents only for reporting. They do not form a list for mandate allocation. One independent won a seat in each of 2009 and 2014. For 2019 the national archive includes all seven seats. Use the [constitutive session](https://results.elections.europa.eu/en/national-results/estonia/2019-2024/constitutive-session/) for the initial six. Compare the [outgoing Parliament](https://results.elections.europa.eu/en/national-results/estonia/2019-2024/outgoing-parliament/) and [Article 3 of Decision 2018/937](https://www.legislation.gov.uk/eudn/2018/937/adopted). The [redistribution](https://www.europarl.europa.eu/news/en/press-room/20200130IPR71407/redistribution-of-seats-in-the-european-parliament-after-brexit) took effect on 1 February 2020. Record Isamaa's additional seat separately from both national and party seat totals.

Turnout: the 2004, 2009 and 2014 *Välisriigid* rows (PDF pp. 119, 123, 127) use overseas voters who participated as the overseas base. The 2019 table incorporates overseas participants in Tallinn. Compare the election authority's methodology notice below with the [2024 detailed result](https://ep2024.valimised.ee/resources/detailed-voting-result/main-et.html), where the overseas row has 94,487 on the roll and 2,980 voting. Do not assume the two reported rates of 37.6% use identical bases.

For internet votes use **EP** rows and the corresponding European election tables in the internet statistics below. In 2014 use the detailed *Nimekiri kokku* subtotals to split the three parties grouped together (33 + 418 + 1,566). In 2024 both the party sum and national detailed result give 153,268 valid online votes. The reported cancellations, counted and invalid figures do not reconcile; keep the `internet_voting` flag and omit those intermediate fields pending clarification.

### Riigikogu

For each polling year, use these sources:

| Field | Source and calculation |
| --- | --- |
| `election_date` | [Previous elections](https://www.valimised.ee/en/previous-elections), Riigikogu rows only. |
| `term_id` | Match that date to the [parliamentary snapshot](https://github.com/poliitika/parliaments/blob/main/data/ee.json). Never infer a term from the year alone. |
| `turnout_denominator`, `voters`, `turnout_percent` | [Riigikogu election statistics](https://www.valimised.ee/en/archive/riigikogu-parliament-elections/riigikogu-elections), Voter turnout: Voters, Voted, Voter turnout (%), respectively. |
| `turnout_basis` | [Methodology change for 2023](https://www.valimised.ee/et/riigikogu-valimistest-muutub-valimisaktiivsuse-arvestamise-metoodika). This is a known change, not a disputed value. |
| `valid_ballots`, `invalid_ballots` | Tally of ballot papers in the same statistics. |
| `electoral_districts`, `voting_districts`, `polling_places_abroad` | Election unit indicators, in column order. Cross-check [Valimisüksuste näitajad](https://www.valimised.ee/et/valimiste-arhiiv/riigikogu-valimised/toimunud-riigikogu-valimised): *Valimisringkondi*, *Valimisjaoskondi*, *Hääletamiskohti välisriikides*. Only the first counts `districts` entries. |
| `candidates` | Participation in elections: Candidates in total, including independents. |
| `mandates_by_type`, `seats` | [Types of mandates](https://www.valimised.ee/en/archive/riigikogu-parliament-elections/riigikogu-elections): read personal, district and compensation counts and sum them for seats. Exclude the last column (lists elected). |
| 1995 discrepancy | [XI Riigikogu statistical volume, p. 51](https://www.riigikogu.ee/wp-content/uploads/2014/11/XIstatistikakogumik.pdf#page=51). The election archive's total reconciles with the ballot counts. |

## Electoral districts

Use the official district number as a string key, not an archive file number. `name` is an Estonian display label for the areas covered at the election, not a boundary definition. Tallinn went from four districts to three in 1995, when Tartu city became separate. Lääne-Viru and Ida-Viru formed one district in 1995 and 1999 and separate districts from 2003.

For `allocated_seats`, use *Mandaate kokku* in *Mandaatide jaotus* in [Valimised Eestis 1992–2015](https://www.valimised.ee/sites/default/files/uploads/misc/Valimised_Eestis_1992-2015.pdf#page=36), PDF pages 36, 43, 49, 55, 61–62, 68–69 and 76–77 in election order. See p. 39 for Tartu city in 1992. The [commission's 2023 allocation](https://www.valimised.ee/et/vabariigi-valimiskomisjon-jaotas-riigikogu-valimiste-mandaadid) also describes the two changes from 2019. Check 2019 against the district quota denominators.

For `elected_candidates`, use *Valituks osutunud kandidaate* in the parliamentary *Valimisringkonnad* tables. Count all winners by the district where they stood, including compensation mandates. Read the actual count, not the change from the previous election. PDF pages in election order: [1992–2003](https://www.riigikogu.ee/wp-content/uploads/2014/11/VII_VIII_IXstatistikakogumik.pdf#page=10) 10, 11, 11, 12; [2007–2011](https://www.riigikogu.ee/wp-content/uploads/2014/11/XIstatistikakogumik.pdf#page=54) 54, 56; [2015–2019](https://www.riigikogu.ee/wp-content/uploads/2014/11/XIII-Riigikogu-statistikakogumik.pdf#page=44) 44, 46; [2023](https://www.riigikogu.ee/wp-content/uploads/2023/12/XIV-Riigikogu-koosseis.pdf#page=49) 49.

In the same tables, take *Nimekirjadesse kantud valijaid* and *Osavõtu %* for district turnout. Match district number, allocation and elected count, ignoring columns showing changes since the previous election. Sum electorates and compare the weighted rate to the national voter count divided by the national denominator, allowing 0.05 percentage points for district rounding. In 2003, the gap is 0.0534 points. The [next statistical volume, PDF p. 52](https://www.riigikogu.ee/wp-content/uploads/2014/11/X_statistikakogumik.pdf#page=52) repeats the same 12 rates. Keep the published rates and flag the difference. Do not convert rounded percentages to counts.

For `valid_ballots`, follow the numbered district links from each archive index below. Use the numerator in *Kvoot* (valid votes / allocated seats), not the rounded quotient, turnout or county totals that may list votes abroad separately.

- [1992](https://www.vvk.ee/varasemad/r92/htl_start.stm), [1995](https://www.vvk.ee/varasemad/r95/htl_start.stm), [1999](https://www.vvk.ee/varasemad/r99/htl_start.stm), [2003](https://www.vvk.ee/varasemad/r03/tulemus/eesti_tulemus.html), [2007](https://www.vvk.ee/varasemad/r07/tulemus/eesti_tulemus.html), [2019](https://rk2019.valimised.ee/et/voting-result/voting-result-main.html): use the quota. The 1992 district sum agrees with national statistics, not the legacy overview. For 1995 use the **Kokku** row in [parliamentary table 1.4.2, p. 19](https://www.riigikogu.ee/wp-content/uploads/2014/11/VII_VIII_IXstatistikakogumik.pdf#page=19) instead. Districts 8, 9 and 10 account for the full 16-vote discrepancy; see `flags`.
- [2011](https://www.vvk.ee/varasemad/rk2011/chart_0.html) and [2015](https://rk2015.vvk.ee/voting-results.html): use *Hääli kokku* on each district page. For district `candidates`, the [parliamentary comparison, p. 2](https://www.riigikogu.ee/wpcms/wp-content/uploads/2015/01/Teemaleht_1_2015.pdf#page=2) gives 789 in 2011. Do not use the preliminary 2015 column (874 rather than the final 872).
- 2023: join [results](https://rk2023.valimised.ee/resources/election-result/data.json) `subunits[].votes` to [candidate counts](https://rk2023.valimised.ee/resources/candidates/election-tree.json) `subunits[].details.numberOfCandidates` by `nr`. Only count `electoral_district` rows, never the overlapping `countrywide_list`.

For 1992, 1995, 2003 and 2007 use the numbered results above, not the nationwide lists. The count is per registration number, with personal totals before the equals sign. In 1992 and 1995 match short list labels to election-time lists and verify every district vote subtotal. For 1992 the [final independent table, p. 38](https://www.valimised.ee/sites/default/files/uploads/misc/Valimised_Eestis_1992-2015.pdf#page=38) confirms 25 entries; a further district 12 row is not in the table. This is not a general rule to drop zero-vote candidates. In 1995 the individual totals agree with the corrected parliamentary figures even in districts 8–10.

For 2011–2019 `results.district_candidates_source`, follow the numbered districts in the [2011 results](https://www.vvk.ee/varasemad/rk2011/election_result.html), [2015 detailed results](https://rk2015.vvk.ee/detailed.html) and [2019 voting results](https://rk2019.valimised.ee/et/voting-result/voting-result-main.html). Count distinct registration numbers per group and district, including zero-vote results, excluding subtotals and duplicate mobile views. Check all vote sums against `district_votes` and group sizes against final `candidates`. Retain only aggregate counts here.

For 2023 `results.district_candidates_source`, use the same [election tree](https://rk2023.valimised.ee/resources/candidates/election-tree.json). Within each electoral district read the party and combined independent `subunits[].details.numberOfCandidates`. Join parties by exact election-time label, not array position. Compare the party sum and independent count with `numberOfCandidatesByPolAssocType`. A missing group in a complete district is zero only when all remaining counts reconcile, its vote count is zero and every national group total also agrees. Do not fetch individual candidate pages.

Check each breakdown against the national total. Omit an unreconciled measure for the whole election rather than assigning a residual to a district. Flag it with `field: "districts"` and identify the measure and any affected district numbers in the comment.

## Party results

Use the national breakdown, not a district, exit poll or comparison column. Preserve election-time labels. Cite the URL in both `sources` and `results.source`.

| Year | National votes and seats |
| --- | --- |
| 1992 | [National results, p. 40](https://www.valimised.ee/sites/default/files/uploads/misc/Valimised_Eestis_1992-2015.pdf#page=40) and [list types, p. 37](https://www.valimised.ee/sites/default/files/uploads/misc/Valimised_Eestis_1992-2015.pdf#page=37). The nine non-alliance lists are grouped as parties or associations. |
| 1995 | [National results, p. 45](https://www.valimised.ee/sites/default/files/uploads/misc/Valimised_Eestis_1992-2015.pdf#page=45) and [list types, p. 44](https://www.valimised.ee/sites/default/files/uploads/misc/Valimised_Eestis_1992-2015.pdf#page=44). `VL` means electoral alliance. The other nine lists are parties. |
| 1999 | [National results, p. 51](https://www.valimised.ee/sites/default/files/uploads/misc/Valimised_Eestis_1992-2015.pdf#page=51). Use all twelve lists, not just the seven receiving seats. |
| 2003 | [National results, p. 57](https://www.valimised.ee/sites/default/files/uploads/misc/Valimised_Eestis_1992-2015.pdf#page=57). Isamaaliit and Res Publica were separate entities. |
| 2007 | [Votes and mandates](https://www.vvk.ee/varasemad/r07/pv_aken2.html). Read the party labels from the image alt text in column order. The first two figures are votes and seats (`-` means zero); ignore the comparison with 2003. |
| 2011 | [Election chart](https://www.vvk.ee/varasemad/rk2011/chart_0.html). The first mandate number is the result; a dash means no seats. |
| 2015 | [Voting results](https://rk2015.vvk.ee/voting-results.html). Ignore the change in parentheses. |
| 2019 | [Election results](https://rk2019.valimised.ee/et/election-result/election-result.html). Use the combined independent row. |
| 2023 | [Election result JSON](https://rk2023.valimised.ee/resources/election-result/data.json). `districtNr` is 0; read `units[].votes` and `mandates`, not `previousMandates`. |

Match legal IDs in the [party directory](https://ariregister.rik.ee/est/political_party), including deregistered entities. Former names are documented in the register for [80040344](https://ariregister.rik.ee/est/company/80040344), [80243584](https://ariregister.rik.ee/est/company/80243584) and [80060022](https://ariregister.rik.ee/est/company/80060022). For 1999 and 2003, the register also documents [Mõõdukad](https://ariregister.rik.ee/est/company/80052459), [Eestimaa Ühendatud Rahvapartei](https://ariregister.rik.ee/est/company/80022725), [Res Publica](https://ariregister.rik.ee/est/company/80131035), [Eesti Kristlik Rahvapartei](https://ariregister.rik.ee/est/company/80060832), [Põllumeeste Kogu](https://ariregister.rik.ee/est/company/80051862), [Arengupartei](https://ariregister.rik.ee/est/company/80010691) and [Eesti Sinine Erakond](https://ariregister.rik.ee/est/company/80053499).

Do not infer a legal ID from a later party's name or political succession. For 1992 and 1995, preserve every list in `other_lists`. Cross-check the numbers of lists, alliances and lists winning seats against the election archive's Participation in elections and Types of mandates tables.

Include zero-seat parties. Never treat independent candidates as a party. Check totals against valid ballots and seats; flag disputed figures with `field: "results"` and identify the party and value in the comment. Omit an incomplete breakdown rather than inventing a residual party.

## Votes by electoral district

Use the *Valimistulemused ringkonniti* tables in the parliamentary statistics below. Cite the first PDF page of the election's table in `results.district_votes_source` and `sources`.

| Elections | PDF pages in election order |
| --- | --- |
| 1992, 1995, 1999, 2003 | [VII–IX](https://www.riigikogu.ee/wp-content/uploads/2014/11/VII_VIII_IXstatistikakogumik.pdf#page=16): 16–17, 18–19, 19–20, 20–21 |
| 2007, 2011 | [XI](https://www.riigikogu.ee/wp-content/uploads/2014/11/XIstatistikakogumik.pdf#page=55): 55, 57 |
| 2015, 2019 | [XIII](https://www.riigikogu.ee/wp-content/uploads/2014/11/XIII-Riigikogu-statistikakogumik.pdf#page=45): 45, 47 |
| 2023 | [XIV](https://www.riigikogu.ee/wp-content/uploads/2023/12/XIV-Riigikogu-koosseis.pdf#page=50): 50 |

Match each row to the election-time list and check the national vote total. Read vote counts, not percentages. Keep alliances intact and use the combined independent row. Preserve column positions: the 2007 independent row has blank cells for zero votes, and later tables use dashes. Check every row against `votes` and every column against the district's `valid_ballots`. Never treat an unavailable breakdown as zero.

## Candidate totals by list

Cite the final counts in `results.candidates_source` and `sources`. Use the same groups as votes and seats. Count an alliance once, not once per member party.

- The [parliamentary comparison, table 1.1](https://www.riigikogu.ee/wp-content/uploads/2014/11/VII_VIII_IXstatistikakogumik.pdf#page=9) gives 1,884 candidates in 1999. The [district results](https://www.vvk.ee/varasemad/r99/htl_start.stm) also give 1,884. Eesti Maarahva Erakond has 166 entries instead of 167, with no difference in vote totals. Keep the final election authority figure of 1,885, confirmed by the sum of all groups. Do not assign the difference to a district. The [commission's final table, p. 50](https://www.valimised.ee/sites/default/files/uploads/misc/Valimised_Eestis_1992-2015.pdf#page=50) already subtracts 31 withdrawals before registration and 16 afterwards from 1,932, including 1 and 2 respectively from this group's 170. The [Riigikogu history](https://www.riigikogu.ee/tutvustus-ja-ajalugu/riigikogu-ajalugu/ix-riigikogu-koosseis/) also gives 1,884. No further withdrawal is established. For 2007 do not use the 977 nominations instead of the final 975.
- 1992–2007: [Valimised Eestis 1992–2015](https://www.valimised.ee/sites/default/files/uploads/misc/Valimised_Eestis_1992-2015.pdf#page=37), *Osalejad*, PDF pages 37, 44, 50, 56 and 62 respectively. Use final counts, not nominations. Take independent totals from the [participation table](https://www.valimised.ee/en/archive/riigikogu-parliament-elections/riigikogu-elections).
- [2011](https://www.valimised.ee/et/valimiste-arhiiv/riigikogu-valimised/riigikogu-valimised-2011), [2015](https://www.valimised.ee/et/valimiste-arhiiv/riigikogu-valimised/riigikogu-valimised-2015), [2019](https://www.valimised.ee/et/valimiste-arhiiv/riigikogu-valimised/riigikogu-valimised-2019) and [2023](https://www.valimised.ee/et/valimiste-arhiiv/riigikogu-valimised/riigikogu-valimised-2023): use the *Kokku* column in the candidate breakdown by party, including *Üksikkandidaadid*. For 2023, [the election tree](https://rk2023.valimised.ee/resources/candidates/election-tree.json) confirms 10 independents, not the 12 in the multi-year participation table.

## Home voting and voting abroad

In the archives below, read *Kodus hääletanuid* as an absolute count. Omit *statistika puudub*. Check the counts against the [commission report](https://www.valimised.ee/sites/default/files/uploads/misc/Valimised_Eestis_1992-2015.pdf#page=35), PDF pages 35, 99, 115, 119, 123 and 127. In 2023 use `status.atHomeVoters` from the [detailed result](https://rk2023.valimised.ee/resources/detailed-voting-result/data.json), confirmed by the [parliamentary table](https://www.riigikogu.ee/wp-content/uploads/2023/12/XIV-Riigikogu-koosseis.pdf#page=44). The separate `status.invalidVotes` is not a home voting count. For exact 2023 district turnout, match `participation.units` by `districtNr` and use `votes`, not the valid-ballot total.

For *Välisriigis hääletanuid kokku*, reconcile paper and electronic counts. In the [electronic voting statistics](https://www.valimised.ee/et/valimiste-arhiiv/elektroonilise-haaletamise-statistika), the *Alaliselt välisriigis* row matches the archive’s electronic component for the 2007–2019 Riigikogu and 2009–2024 European elections. The percentage of online votes cast abroad also includes temporary stays; do not use it to reconstruct these counts.

## Advance voting

Use *Eelhääletanuid kokku* in the [Riigikogu](https://www.valimised.ee/et/valimiste-arhiiv/riigikogu-valimised/toimunud-riigikogu-valimised), [European Parliament](https://www.valimised.ee/et/valimiste-arhiiv/euroopa-parlamendi-valimised/toimunud-euroopa-parlamendi-valimised) or [municipal](https://www.valimised.ee/et/valimiste-arhiiv/kohaliku-omavalitsuse-volikogu-valimised/toimunud-kohaliku-omavalitsuse-volikogu) archive. Cite that table in `advance_voting.source`. Its last column is a share of participants, not `turnout_percent`.

Omit blanks and dashes. Where a breakdown exists, check that *Elukohas*, *Väljaspool elukohta*, *Puudub elukoha täpsus* (if present) and *Elektrooniliselt* sum to the published total. Flag differences from `internet_voting.voters` rather than replacing the electronic component. Do not infer a missing category by subtraction.

## Internet voting

Use the election authority's [internet voting statistics](https://www.valimised.ee/et/valimiste-arhiiv/elektroonilise-haaletamise-statistika), linked in `internet_voting.source` and `sources`. In the voting-method table select **RK** rows for the Riigikogu or **EP** rows for the European Parliament. Never join these tables by year alone. Read `voters`, `cancelled_ballots`, `counted_ballots`, `invalid_ballots` and `repeat_votes` in column order. Omit a dash rather than recording a measured zero. The 2011 footnote explicitly includes one invalid ballot in cancellations (`invalid_in_cancelled`). This is not an additional invalid ballot within the counted total.

Read `internet_votes` by exact election-time list name in *E-hääletamise tulemus* for each parliamentary election. Use *Üksikkandidaadid kokku* once. Take `valid_ballots` from *Kõik kokku*, not the number of people who voted online or the advance-voting table. Check the sum of all groups and that no online count exceeds its corresponding all-channel vote count.

## Proposing a change

Open an issue or commit a fix on a branch and open a pull request. Include the ID, disputed value, official source and date checked. For unresolved questions add a `flags` entry with `checked_on`, a nonblank English `comment`, an HTTPS `source` and optionally the affected `field`. If resolved, remove only that flag and retain supporting sources in `sources`. Do not change `retrieved_on` for a note-only edit. Run the [checks](../README.md#checks) and explain any methodology changes. Do not include personal data in submissions.

## Licensing

By contributing, you agree to license your original work under [MITNC-1.0](../LICENSE). For third-party material, verify redistribution rights, cite the source and preserve its license and required notices.
