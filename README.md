# Parliamentary, assembly and municipal elections

[Production setup and examples: PHP · Node.js · Python](docs/USAGE.md)

National and electoral district totals by country. [Estonia](data/ee.json) · [JSON Schema](elections.schema.json) · [Sources and corrections](docs/CONTRIBUTING.md)

[Finland, 1966–2023](data/fi.json) · [Eduskunta sources](docs/FI.md). Turnout uses all registered voters under the rules in force. Constituency returns cover all 16 elections. Advance voting totals start in 1970. The [seat allocations](docs/FI.md#constituency-allocations-in-19661991) agree with the results in every constituency. In [1966](docs/FI.md#1966-initial-winners), [1970](docs/FI.md#1970-initial-winners), [1972](docs/FI.md#1972-initial-winners) and [1975](docs/FI.md#1975-initial-winners), the Åland seat follows its nomination. See the flags for the statistical treatment under RKP. The [1979](docs/FI.md#1979-initial-winners), [1983](docs/FI.md#1983-initial-winners), [1987](docs/FI.md#1987-initial-winners), [1991](docs/FI.md#1991-initial-winners), [1995](docs/FI.md#1995-initial-winners) and [1999](docs/FI.md#1999-constituency-returns) reports group some nominations together. Keep the published categories when adding votes and seats. The number of constituencies fell from 15 to 13 in 2015. The [2003](docs/FI.md#2003-initial-winners), [2007](docs/FI.md#2007-initial-winners), [2011](docs/FI.md#2011-initial-winners), [2015](docs/FI.md#2015-initial-winners), [2019](docs/FI.md#2019-initial-winners) and [2023](docs/FI.md#2023-votes-and-seats-by-list) results include votes, candidacies and initial seats by constituency and ballot list. In 2015 the Ministry counted three more votes in Satakunta than StatFin. Two joint lists shared a name in 2019. Use the constituency to distinguish them.

[Latvia, 1993–2026](data/lv.json) · [Saeima sources and counting rules](docs/LV.md). For [1993](docs/LV.md#5th-saeima-1993) the [official returns](docs/LV.md#initial-allocation-for-5-and-6-june-1993) give votes and seats for 23 lists in all five constituencies. All 100 seats agree with the pre-election allocations. The 4% threshold applied to votes cast. We use `valid_ballot_basis: "credited_list_votes"` and leave the invalid count open. The [1995](docs/LV.md#initial-allocation-for-30-september-and-1-october-1995), [1998](docs/LV.md#initial-allocation-for-the-3-october-1998-election), [2002](docs/LV.md#initial-allocation-for-the-5-october-2002-election), [2006](docs/LV.md#initial-allocation-for-the-7-october-2006-election), [2010](docs/LV.md#initial-allocation-for-the-2-october-2010-election), [2011](docs/LV.md#initial-allocation-for-the-17-september-2011-election), [2014](docs/LV.md#initial-allocation-for-the-4-october-2014-election), [2018](docs/LV.md#initial-allocation-for-the-6-october-2018-election), [2022](docs/LV.md#initial-allocation-for-the-1-october-2022-election) and [2026](docs/LV.md#initial-allocation-for-the-3-october-2026-election) results cover votes and seats for every list across the five constituencies. Through 2006 a person could stand on the same list in several constituencies. Count each person once nationally. In 1995 and from 2002, records report `valid_envelopes` in place of `invalid_ballots`. The 1993 and 1995 turnout rates have `turnout_basis: "unverified"`. The published rolls do not reproduce the reported rates, so we omit `turnout_denominator`. Check `flags` before comparing turnout. The 1998 invalid papers do not account for all voters without a valid paper; the envelope total is unknown. From 1995 the 5% threshold applies to valid envelopes. A positive or negative preference mark is not a separate list vote.

[Lithuania, 1996–2024](data/lt.json) · [Seimas sources and ballot definitions](docs/LT.md). Turnout and ballot counts refer to the nationwide list vote. `mixed_member` separates list and single-member contests, including runoffs and reruns. For all eight elections, `mixed_member.list_results` gives the 70 list seats and `mixed_member.single_member_results` covers all 71 districts. In [1996](docs/LT.md#1996) list keys follow source order. The 1,306,922 votes credited to lists supply `valid_ballots` under `valid_ballot_basis: "credited_list_votes"`. The national invalid count remains unknown. Low turnout left four seats open, giving 137 initial winners. [Repeat elections](docs/LT.md#repeat-elections-after-1996) filled two seats in 1997. In [2000](docs/LT.md#2000) one round decided all 71 district seats. The two tiers share 767 candidates in 1996, 582 in 2000, 534 in [2004](docs/LT.md#2004), 764 in [2008](docs/LT.md#2008), 923 in [2012](docs/LT.md#2012), 644 in [2016](docs/LT.md#lithuania-2016-seimas-election), 728 in 2020 and 680 in 2024. The 2016 results credit 73 fewer votes to lists than the certified count of valid list ballots. Count each person once. Check `candidate_basis`: registered candidates need not all have stood on polling day. In 2012 two districts have `annulled: true`, leaving 139 initial winners. See `mixed_member.rerun.single_member_results` for the two March 2013 results.

Historical municipal surveys cover Finland in [1918](docs/FI-1918-municipal.md), [1919](docs/FI-1919-municipal.md), [1920](docs/FI-1920-municipal.md), [1921](docs/FI-1921-municipal.md), [1922](docs/FI-1922-municipal.md), [1923](docs/FI-1923-municipal.md), [1924](docs/FI-1924-municipal.md), [1925](docs/FI-1925-municipal.md), [1928](docs/FI-1928-municipal.md), [1930](docs/FI-1930-municipal.md), [1933 and 1936](docs/FI-1933-1936-municipal.md) and Latvia in [1920](docs/LV-1920-municipal.md), [1922](docs/LV-1922-municipal.md), [1925](docs/LV-1925-municipal.md), [1928](docs/LV-1928-municipal.md) and [1931](docs/LV-1931-municipal.md). A separate guide traces [the postponement of Finland’s 1939 municipal elections](docs/FI-1939-municipal.md) to 1945. These surveys are separate from the parliamentary JSON files.

Each `data/<country_code>.json` contains an `elections` map. Use the full ID, which distinguishes elections held in the same year. `election_date` is the first regular polling day. `election_end_date`, where present, is the last day of the same poll. In the corresponding [parliamentary snapshot](https://github.com/poliitika/parliaments/tree/main/data), `term_id` points to `terms` and `assembly_id` points to `assemblies`.

## European Parliament in 2024

The [27-country inventory](docs/EP-2024.md) lists polling dates, turnout and all 720 seats. The [Estonian results](#estonia) and the 25 files below cover 624 initial winners. Belgium allocated seats through three electoral colleges. Ireland used three constituencies, Italy five and Poland 13. The other countries in the table allocated seats nationwide. These votes do not start a national parliamentary term. Read list totals in `results.other_lists` and independent results in `results.independents`. Each source note explains candidate counts, ballot rules and the initial allocation.

| Country | Poll | Voters | Credited votes | Candidates | Seats | Checks |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| [Austria](data/at.json) | 9 June | 3,584,456 | 3,523,935 | 255 | 20 | [Sources](docs/AT-EP-2024.md) |
| [Belgium](data/be.json) | 9 June | 7,599,758 | 7,133,784 | 177 | 22 | [Sources](docs/BE-EP-2024.md) |
| [Bulgaria](data/bg.json) | 9 June | 2,073,730 | 1,949,250 | 418 | 17 | [Sources](docs/BG-EP-2024.md) |
| [Croatia](data/hr.json) | 9 June | 752,264 | 740,722 | 300 | 12 | [Sources](docs/HR-EP-2024.md) |
| [Cyprus](data/cy.json) | 9 June | 402,276 | 368,455 | 63 | 6 | [Sources](docs/CY-EP-2024.md) |
| [Czechia](data/cz.json) | 7–8 June | 2,993,252 | 2,968,889 | 674 | 21 | [Sources](docs/CZ-EP-2024.md) |
| [Denmark](data/dk.json) | 9 June | 2,505,381 | 2,447,783 | 169 | 15 | [Sources](docs/DK-EP-2024.md) |
| [Finland](data/fi.json) | 9 June | 1,835,762 | 1,829,249 | 232 | 15 | [Sources](docs/FI-EP-2024.md) |
| [France](data/fr.json) | 8–9 June | 25,470,472 | 24,753,773 | 3,078 | 81 | [Sources](docs/FR-EP-2024.md) |
| [Greece](data/gr.json) | 9 June | 4,062,095 | 3,976,086 | 1,168 | 21 | [Sources](docs/GR-EP-2024.md) |
| [Hungary](data/hu.json) | 9 June | 4,640,398 | 4,569,620 | 306 | 21 | [Sources](docs/HU-EP-2024.md) |
| [Ireland](data/ie.json) | 7 June | 1,800,226 | 1,745,230 | 73 | 14 | [Sources](docs/IE-EP-2024.md) |
| [Italy](data/it.json) | 8–9 June | Unknown | 23,414,083 | 867 | 76 | [Sources](docs/IT-EP-2024.md) |
| [Latvia](data/lv.json) | 8 June | 521,226 | 514,585 | 271 | 9 | [Sources](docs/LV-EP-2024.md) |
| [Lithuania](data/lt.json) | 9 June | 691,572 | 678,319 | 319 | 11 | [Sources](docs/LT-EP-2024.md) |
| [Luxembourg](data/lu.json) | 9 June | 262,676 | 1,384,190 | 78 | 6 | [Sources](docs/LU-EP-2024.md) |
| [Malta](data/mt.json) | 8 June | 270,142 | 260,258 | 39 | 6 | [Sources](docs/MT-EP-2024.md) |
| [Netherlands](data/nl.json) | 6 June | 6,253,467 | 6,232,198 | 497 | 31 | [Sources](docs/NL-EP-2024.md) |
| [Poland](data/pl.json) | 9 June | 11,829,725 | 11,761,994 | 1,019 | 53 | [Sources](docs/PL-EP-2024.md) |
| [Portugal](data/pt.json) | 9 June | 3,951,979 | 3,874,771 | 357 | 21 | [Sources](docs/PT-EP-2024.md) |
| [Romania](data/ro.json) | 9 June | 9,444,894 | 8,942,629 | 494 | 33 | [Sources](docs/RO-EP-2024.md) |
| [Slovakia](data/sk.json) | 8 June | 1,505,176 | 1,476,968 | 292 | 15 | [Sources](docs/SK-EP-2024.md) |
| [Slovenia](data/si.json) | 9 June | 706,204 | 674,759 | 99 | 9 | [Sources](docs/SI-EP-2024.md) |
| [Spain](data/es.json) | 9 June | 17,652,007 | 17,402,783 | 2,074 | 61 | [Sources](docs/ES-EP-2024.md) |
| [Sweden](data/se.json) | 9 June | 4,240,459 | 4,198,011 | 1,340 | 21 | [Sources](docs/SE-EP-2024.md) |

Denmark, Finland, France, Luxembourg, Portugal, Spain and Sweden report registered candidates. Italy counts district list entries, including repeat nominations. The other counts refer to candidates who stood. The Czech, Latvian and Slovak `valid_envelopes` counts refer to returned official envelopes. The participant counts exceed the ballot counts by 224 in Croatia, 4,829 in Hungary and 263 in Slovenia. In Sweden we count distinct candidate numbers nationally and give the number of eligible printed positions for each winning list. Individuals could stand on multiple lists. Portugal and Spain count regular places separately from substitutes.

For Cyprus we aggregated the [Ministry of the Interior’s 2024 returns](https://www.data.gov.cy/el/dataset/episima-apotelesmata-eyroeklogon-2024) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). The 33,821 papers outside the valid count include 8,450 invalid and 25,371 blank papers. The [source note](docs/CY-EP-2024.md) explains how we checked the six winners without original ballot numbers.

Italy’s [3 July declaration](docs/IT-EP-2024.md) identifies 76 distinct winners after multiple winners chose districts and the electoral office filled the resulting vacancies. We count the first complete allocation of one seat per person. The earlier awards cover only 61 people. The turnout rate is provisional. The valid vote total is certified, but `voters` and `invalid_ballots` are absent because no consistent counts were available.

Ireland and Malta used the single transferable vote. The credited totals count first preferences, while seats follow the final transfers. Belgium’s 22 college lists use 21 distinct labels. The 177 principal candidates exclude 148 nominees for substitute positions. In Romania the voter count exceeds the sum of valid and invalid votes by 13,714. The declaration permits this difference.

In Spain the 17,527,438 valid ballots include 124,655 blank votes. The table shows votes credited to lists. The July correction moved 157 votes between two lists and left the seats unchanged. France reports blank and null votes separately. We include both in `invalid_ballots` and preserve the split in a flag.

Bulgaria includes 11,057 votes for an independent in the credited total. Another 63,810 ballots marked “none of the above” count as valid. The valid and invalid counts exceed the recorded signatures by 568. Luxembourg’s 238,602 valid ballots produced 1,384,190 votes. Here `list_vote_target` is `list_or_candidates`. Voters could support a whole list or distribute up to six votes across candidates.

We compared winning lists’ vote shares and seats with the European Parliament’s [published results](https://results.elections.europa.eu/en/tools/download-datasheets/). Use valid envelopes for Latvia and all credited votes for Luxembourg. Finland reports one decimal place. Croatia and Slovakia truncate to two decimals. In Lithuania the European Parliament reports 8.09% and 5.41% for two winning lists where rounding shares of valid votes gives 8.10% and 5.42%. The Lithuanian seat counts agree. The Belgian and Irish comparisons depend on how the returns group regional lists and independents. Use the rows matching the ballot lists. Summing both coalitions and their members counts some seats twice. We use the national returns for the initial winners.

## European Parliament in 2019

The [28-country inventory](docs/EP-2019.md) gives the polling dates, turnout and allocation of all 751 initial seats. We verified 655 initial winners in 27 countries.

| Country | Poll | Voters | Valid ballots | Candidates | Seats | Checks |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| [Austria](data/at.json) | 26 May | 3,834,662 | 3,779,764 | 260 | 18 | [Federal Electoral Authority declaration](docs/AT-EP-2019.md) |
| [Belgium](data/be.json) | 26 May | 7,186,677 | 6,732,157 | 158 | 21 | [College returns and federal XML](docs/BE-EP-2019.md) |
| [Bulgaria](data/bg.json) | 26 May | 2,095,575 | 2,015,341 | 318 | 17 | [CIK decisions and preferences](docs/BG-EP-2019.md) |
| [Croatia](data/hr.json) | 26 May | 1,103,941 | 1,073,954 | 396 | 11 | [DIP returns and decision](docs/HR-EP-2019.md) |
| [Cyprus](data/cy.json) | 26 May | 288,483 | 280,935 | 72 | 6 | [Ministry data under CC BY 4.0](docs/CY-EP-2019.md) |
| [Czechia](data/cz.json) | 24–25 May | 2,388,304 | 2,370,765 | 841 | 21 | [ČSÚ returns and Commission notice](docs/CZ-EP-2019.md) |
| [Denmark](data/dk.json) | 26 May | 2,800,029 | 2,758,855 | 135 | 13 | [Ministry count and ballot](docs/DK-EP-2019.md) |
| [Estonia](data/ee.json) | 26 May | 332,859 | 332,104 | 66 | 6 | [Initial mandates](docs/CONTRIBUTING.md#european-parliament) |
| [Finland](data/fi.json) | 26 May | 1,836,059 | 1,830,045 | 269 | 13 | [Ministry of Justice returns](docs/FI-EP-2019.md) |
| [France](data/fr.json) | 25–26 May | 23,730,740 | 22,655,174 | 2,686 | 74 | [Ministry returns and proclamation](docs/FR-EP-2019.md) |
| [Greece](data/gr.json) | 26 May | 5,920,355 | 5,656,119 | 1,195 | 21 | [Ministry returns and preferences](docs/GR-EP-2019.md) |
| [Hungary](data/hu.json) | 26 May | 3,489,645 | 3,470,566 | 291 | 21 | [NVI results and gazette](docs/HU-EP-2019.md) |
| [Ireland](data/ie.json) | 24 May | 1,751,873 | 1,678,003 | 59 | 11 | [First preferences and declarations](docs/IE-EP-2019.md) |
| [Italy](data/it.json) | 26 May | Unknown | 26,784,578 | 1,076 | 73 | [National return and gazette](docs/IT-EP-2019.md) |
| [Latvia](data/lv.json) | 25 May | 474,390 | 470,460 | 246 | 8 | [CVK results under CC0](docs/LV-EP-2019.md) |
| [Lithuania](data/lt.json) | 26 May | 1,332,020 | 1,259,954 | 301 | 11 | [VRK returns and preference votes](docs/LT-EP-2019.md) |
| [Luxembourg](data/lu.json) | 26 May | 240,444 | 218,177 | 60 | 6 | [Government returns and proclamation](docs/LU-EP-2019.md) |
| [Malta](data/mt.json) | 25 May | 270,022 | 260,212 | 41 | 6 | [First count and elected members](docs/MT-EP-2019.md) |
| [Netherlands](data/nl.json) | 23 May | 5,519,776 | 5,497,813 | 308 | 26 | [Kiesraad register and allocation](docs/NL-EP-2019.md) |
| [Poland](data/pl.json) | 26 May | 13,759,701 | 13,647,311 | 866 | 51 | [PKW returns and proclamations](docs/PL-EP-2019.md) |
| [Portugal](data/pt.json) | 26 May | 3,307,644 | 3,078,901 | 357 | 21 | [Official map and closed lists](docs/PT-EP-2019.md) |
| [Romania](data/ro.json) | 26 May | 9,352,472 | 9,069,822 | 472 | 32 | [BEC register and allocation](docs/RO-EP-2019.md) |
| [Slovakia](data/sk.json) | 25 May | 1,007,398 | 985,680 | 337 | 13 | [Statistical Office returns](docs/SK-EP-2019.md) |
| [Slovenia](data/si.json) | 26 May | 492,618 | 482,075 | 103 | 8 | [DVK returns and seat file](docs/SI-EP-2019.md) |
| [Spain](data/es.json) | 26 May | 22,619,984 | 22,426,066 | 1,728 | 54 | [Electoral board returns and corrections](docs/ES-EP-2019.md) |
| [Sweden](data/se.json) | 26 May | 4,187,848 | 4,151,470 | 556 | 20 | [National decision and ballot](docs/SE-EP-2019.md) |
| [United Kingdom](data/gb.json) | 23 May | Unknown | 17,199,701 | 591 | 73 | [Regional returns and nominations](docs/GB-EP-2019.md) |

The United Kingdom elected 70 members by closed lists in eleven regions and three by single transferable vote in Northern Ireland. The 17,199,701 valid votes include 572,447 first preferences in Northern Ireland. The European Parliament reports turnout of 37.18%. Published participation totals differ.

The Cyprus Ministry of the Interior published the [2019 returns](https://www.data.gov.cy/el/dataset/episima-apotelesmata-eyroeklogon-2019) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We combined invalid and blank papers and summed preference marks across six reporting areas. In Greece we checked every area return. The Ministry’s archive covers all polling stations but lacks final certification.

Italy counts 1,076 list entries in five districts. A person could appear in several districts. We checked 73 distinct initial winners after district choices and waivers. The European Parliament reports 54.5% turnout. The number voting remains unverified. Malta’s votes are first preferences.

Belgium counts principal candidates in three electoral colleges. Ireland counts first preferences in three constituencies. Poland counts valid ballot papers for turnout, including those with invalid votes. The Netherlands allocated seats nationally.

Czech turnout counts voters issued official envelopes. Of 844 nominations, 841 were valid. Portugal’s 357 regular candidates exclude 126 substitutes. In Slovenia the participation count exceeds the number of ballot papers by 161. The DVK reports 10,382 invalid papers.

Luxembourg’s 218,177 valid papers contributed 1,256,624 votes across lists and candidates. The published shares add to 100.17% because their denominator matches the provisional vote total. We used the final counts.

Latvia applied its 5% threshold to 473,260 valid envelopes. Lithuania used the number of participants. In Croatia 1,103,941 register participants exceeded the number of ballot papers by 390. Spain counted 216,736 blank votes as valid, leaving 22,209,330 votes for lists. France counted blank and null ballots separately. The table counts registered candidates in France and regular registrations in Spain, excluding substitutes.

Bulgaria counted 61,029 valid votes for none of the above. The published valid total exceeds the sum of all options by 21. It also reports four more valid and invalid ballots combined than signatures. Hungary counted 1,304 fewer ballots than participants and Romania 8,235 fewer.

Denmark reports registered nominations. In Slovakia 337 candidates remained after 12 withdrawals. Sweden counts 556 valid candidate numbers, including 18 without a printed position. Swedish candidate counts by list cover the eight lists that won seats. The archived national decision and ballots confirm all 20 winners.

The initial counts exclude all seats that took effect on 1 February 2020. Austria, Croatia, Denmark, Estonia, Finland, Poland, Romania, Slovakia and Sweden each gained one seat. The separate `additional_seat` identifies its recipient by `party_id` in Estonia and a unique `other_list_name` elsewhere. The source notes cover two further seats for Ireland, three each for Italy and the Netherlands and five each for France and Spain.

## European Parliament in 2014

The [28-country inventory](docs/EP-2014.md) lists polling dates, turnout and all 751 initial seats. We verified 655 initial winners in 27 countries. In Estonia and Finland a personal vote counted towards a candidate’s electoral group. Latvia allocated seats to lists using a threshold of 5% of the 443,802 valid envelopes. Croatia counts participants here and papers in the turnout inventory. Sweden’s candidate total counts printed positions. Belgium counts principal positions only. The French poll began on 24 May in some overseas territories and at polling stations in the Americas. Italy counts list entries across five districts.

| Country | Poll | Voters | Valid ballots | Candidates | Seats | Checks |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| [Austria](data/at.json) | 25 May | 2,909,497 | 2,823,561 | 348 | 18 | [National returns](docs/AT-EP-2014.md) |
| [Belgium](data/be.json) | 25 May | 7,125,161 | 6,690,711 | 179 | 21 | [National returns](docs/BE-EP-2014.md) |
| [Bulgaria](data/bg.json) | 25 May | 2,361,943 | 2,239,430 | 313 | 17 | [National returns](docs/BG-EP-2014.md) |
| [Croatia](data/hr.json) | 25 May | 951,300 | 921,904 | 275 | 11 | [National returns](docs/HR-EP-2014.md) |
| [Cyprus](data/cy.json) | 25 May | 266,891 | 258,914 | 61 | 6 | [National returns](docs/CY-EP-2014.md) |
| [Czechia](data/cz.json) | 23–24 May | 1,528,250 | 1,515,492 | 849 | 21 | [National returns](docs/CZ-EP-2014.md) |
| [Denmark](data/dk.json) | 25 May | 2,332,217 | 2,276,694 | 100 | 13 | [National returns](docs/DK-EP-2014.md) |
| [Estonia](data/ee.json) | 25 May | 329,766 | 328,493 | 88 | 6 | [Initial mandates](docs/CONTRIBUTING.md#european-parliament) |
| [Finland](data/fi.json) | 25 May | 1,738,037 | 1,728,294 | 251 | 13 | [Ministry of Justice returns](docs/FI-EP-2014.md) |
| [France](data/fr.json) | 24–25 May | 19,747,893 | 18,955,761 | 3,753 | 74 | [National returns](docs/FR-EP-2014.md) |
| [Greece](data/gr.json) | 25 May | 5,941,636 | 5,715,985 | 1,298 | 21 | [National returns](docs/GR-EP-2014.md) |
| [Hungary](data/hu.json) | 25 May | 2,329,304 | 2,319,493 | 274 | 21 | [National returns](docs/HU-EP-2014.md) |
| [Ireland](data/ie.json) | 23 May | 1,701,942 | 1,656,518 | 41 | 11 | [National returns](docs/IE-EP-2014.md) |
| [Italy](data/it.json) | 25 May | Unverified | 27,457,733 | 807 | 73 | [National returns](docs/IT-EP-2014.md) |
| [Latvia](data/lv.json) | 24 May | 445,225 | 440,288 | 170 | 8 | [CVK returns and Decision 50](docs/LV-EP-2014.md) |
| [Lithuania](data/lt.json) | 25 May | 1,211,279 | 1,144,131 | 215 | 11 | [National returns](docs/LT-EP-2014.md) |
| [Luxembourg](data/lu.json) | 25 May | 226,218 | 203,772 | 54 | 6 | [National returns](docs/LU-EP-2014.md) |
| [Malta](data/mt.json) | 24 May | 257,588 | 251,851 | 32 | 6 | [National returns](docs/MT-EP-2014.md) |
| [Netherlands](data/nl.json) | 22 May | 4,782,251 | 4,753,746 | 345 | 26 | [National returns](docs/NL-EP-2014.md) |
| [Poland](data/pl.json) | 25 May | 7,297,490 | 7,069,485 | 1,277 | 51 | [National returns](docs/PL-EP-2014.md) |
| [Portugal](data/pt.json) | 25 May | 3,284,453 | 3,040,772 | 336 | 21 | [National returns](docs/PT-EP-2014.md) |
| [Romania](data/ro.json) | 25 May | 5,911,794 | 5,566,616 | Unverified | 32 | [National returns](docs/RO-EP-2014.md) |
| [Slovakia](data/sk.json) | 24 May | 576,437 | 560,603 | 332 | 13 | [National returns](docs/SK-EP-2014.md) |
| [Slovenia](data/si.json) | 25 May | 419,975 | 402,071 | 118 | 8 | [National returns](docs/SI-EP-2014.md) |
| [Spain](data/es.json) | 25 May | 15,998,141 | 15,710,216 | 2,106 | 54 | [National returns](docs/ES-EP-2014.md) |
| [Sweden](data/se.json) | 25 May | 3,758,951 | 3,716,778 | 376 | 20 | [National returns](docs/SE-EP-2014.md) |
| [United Kingdom](data/gb.json) | 22 May | Unverified | 16,454,949 | 747 | 73 | [National returns](docs/GB-EP-2014.md) |

Romania’s published voter count exceeds the sum of valid and invalid ballots by 167. The declaration confirms all 32 winners and lists substitutes separately. It does not establish the total number of registered candidates.

Czech turnout counts voters issued official envelopes. In Luxembourg, 203,772 valid papers yielded 1,172,614 votes across lists and candidates. In Slovenia the number of participants exceeded the number of papers by 314. We use the final national totals for the allocation.

## European Parliament in 2009

The [27-country inventory](docs/EP-2009.md) covers all 736 initial seats. We verified 637 winners across [Estonia](#estonia) and the 25 countries below. The later allocation under the Lisbon Treaty is separate.

| Country | Poll | Voters | Valid ballots | Candidates | Seats | Checks |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| [Austria](data/at.json) | 7 June | 2,925,132 | 2,864,621 | 272 | 17 | [National returns](docs/AT-EP-2009.md) |
| [Belgium](data/be.json) | 7 June | 7,014,415 | 6,571,802 | 246 | 22 | [National returns](docs/BE-EP-2009.md) |
| [Bulgaria](data/bg.json) | 7 June | 2,601,677 | 2,576,434 | 215 | 17 | [National returns](docs/BG-EP-2009.md) |
| [Cyprus](data/cy.json) | 6 June | 312,479 | 306,325 | 47 | 6 | [National returns](docs/CY-EP-2009.md) |
| [Czechia](data/cz.json) | 5–6 June | 2,371,009 | 2,358,934 | 708 | 22 | [National returns](docs/CZ-EP-2009.md) |
| [Denmark](data/dk.json) | 7 June | 2,415,568 | 2,342,128 | 102 | 13 | [National returns](docs/DK-EP-2009.md) |
| [Finland](data/fi.json) | 7 June | 1,672,434 | 1,664,831 | 241 | 13 | [National returns](docs/FI-EP-2009.md) |
| [France](data/fr.json) | 6–7 June | 17,992,161 | 17,218,614 | 3,089 | 72 | [National returns](docs/FR-EP-2009.md) |
| [Greece](data/gr.json) | 7 June | 5,261,749 | 5,127,896 | Unverified | 22 | [National returns](docs/GR-EP-2009.md) |
| [Hungary](data/hu.json) | 7 June | 2,921,779 | 2,896,179 | 330 | 22 | [National returns](docs/HU-EP-2009.md) |
| [Ireland](data/ie.json) | 5 June | 1,875,920 | 1,829,313 | 44 | 12 | [National returns](docs/IE-EP-2009.md) |
| [Italy](data/it.json) | 6–7 June | Unverified | 30,623,840 | Unverified | 72 | [District totals and declaration](docs/IT-EP-2009.md) |
| [Latvia](data/lv.json) | 6 June | 797,219 | 777,084 | 186 | 8 | [National returns](docs/LV-EP-2009.md) |
| [Lithuania](data/lt.json) | 7 June | 564,803 | 550,017 | 262 | 12 | [National returns](docs/LT-EP-2009.md) |
| [Luxembourg](data/lu.json) | 7 June | 218,423 | 198,364 | 48 | 6 | [National returns](docs/LU-EP-2009.md) |
| [Malta](data/mt.json) | 6 June | 254,039 | 248,169 | 34 | 5 | [National returns](docs/MT-EP-2009.md) |
| [Netherlands](data/nl.json) | 4 June | 4,573,743 | 4,553,864 | 289 | 25 | [National returns](docs/NL-EP-2009.md) |
| [Poland](data/pl.json) | 7 June | 7,497,296 | 7,364,763 | 1,293 | 50 | [National returns](docs/PL-EP-2009.md) |
| [Portugal](data/pt.json) | 7 June | 3,568,943 | 3,333,195 | 286 | 22 | [National returns](docs/PT-EP-2009.md) |
| [Romania](data/ro.json) | 7 June | 5,035,299 | 4,840,033 | Unverified | 33 | [National returns](docs/RO-EP-2009.md) |
| [Slovakia](data/sk.json) | 6 June | 853,533 | 826,782 | 184 | 13 | [National returns](docs/SK-EP-2009.md) |
| [Slovenia](data/si.json) | 7 June | 482,136 | 463,472 | 81 | 7 | [National returns](docs/SI-EP-2009.md) |
| [Spain](data/es.json) | 7 June | 15,935,147 | 15,835,767 | 1,750 | 50 | [National returns](docs/ES-EP-2009.md) |
| [Sweden](data/se.json) | 7 June | 3,227,561 | 3,168,546 | 500 | 18 | [National returns](docs/SE-EP-2009.md) |
| [United Kingdom](data/gb.json) | 4 June | Unverified | 15,621,504 | Unverified | 72 | [Regional checks](docs/GB-EP-2009.md) |

Sweden’s 500 printed list positions represent 488 distinct candidates. Italy’s 72 winners reflect district choices. The Italian vote tables differ from ParlGov by 465 votes for one list. We checked all 72 UK winners in twelve regions against the House of Commons Library’s results and regional returns. The European Parliament reports turnout of 66.47% in Italy and 34.7% in the United Kingdom. Both national voter counts remain unverified.

In Bulgaria the valid and invalid totals exceed participation by two. The options received eight more votes than the official valid count. In Romania participation exceeded the ballot totals by 640. The French candidate count uses the mandatory size of each of the 160 lists.

Czech turnout counts envelopes issued. Of the 740 registered candidates, 708 remained eligible. Luxembourg’s voters could cast up to six votes each. The final count gives 1,126,032 votes on 198,364 valid papers. Spain counts blank ballots as valid. Slovenia’s final count includes a supplementary poll on 5 July.

## European Parliament in 2004

The [25-country inventory](docs/EP-2004.md) covers the dates, turnout and all 732 seats. We verified 633 initial winners across [Estonia](#estonia) and 23 other countries.

| Country | Poll | Voters | Valid ballots | Candidates | Seats | Checks |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| [Austria](data/at.json) | 13 June | 2,566,639 | 2,500,610 | 168 | 18 | [Federal return](docs/AT-EP-2004.md) |
| [Belgium](data/be.json) | 13 June | 6,857,986 | 6,489,991 | 193 | 24 | [Federal return](docs/BE-EP-2004.md) |
| [Cyprus](data/cy.json) | 13 June | 350,387 | 334,268 | 59 | 6 | [Ministry and press](docs/CY-EP-2004.md) |
| [Czechia](data/cz.json) | 11–12 June | 2,346,010 | 2,332,862 | 806 | 24 | [National returns](docs/CZ-EP-2004.md) |
| [Denmark](data/dk.json) | 13 June | 1,921,541 | 1,894,346 | 142 | 14 | [Ministry count](docs/DK-EP-2004.md) |
| [Finland](data/fi.json) | 13 June | 1,666,932 | 1,656,584 | 227 | 14 | [National returns](docs/FI-EP-2004.md) |
| [France](data/fr.json) | 12–13 June | 17,752,603 | 17,167,358 | 3,458 | 78 | [Official declaration](docs/FR-EP-2004.md) |
| [Greece](data/gr.json) | 13 June | 6,283,637 | 6,122,632 | — | 24 | [Ministry and election report](docs/GR-EP-2004.md) |
| [Hungary](data/hu.json) | 13 June | 3,097,657 | 3,075,450 | — | 24 | [OVB declaration](docs/HU-EP-2004.md) |
| [Ireland](data/ie.json) | 11 June | 1,841,335 | 1,780,768 | 44 | 13 | [Constituency returns](docs/IE-EP-2004.md) |
| [Italy](data/it.json) | 12–13 June | 35,717,655 | 32,516,246 | — | 78 | [Official declaration](docs/IT-EP-2004.md) |
| [Latvia](data/lv.json) | 12 June | 577,879 | 571,364 | 245 | 9 | [CVK Decision 37](docs/LV-EP-2004.md) |
| [Lithuania](data/lt.json) | 13 June | 1,284,050 | 1,207,070 | 241 | 13 | [VRK results](docs/LT-EP-2004.md) |
| [Luxembourg](data/lu.json) | 13 June | 209,689 | 192,185 | 84 | 6 | [Final count](docs/LU-EP-2004.md) |
| [Malta](data/mt.json) | 12 June | 250,691 | 245,722 | 27 | 5 | [Transfer counts](docs/MT-EP-2004.md) |
| [Netherlands](data/nl.json) | 10 June | 4,777,121 | 4,765,677 | 276 | 27 | [Kiesraad and preference votes](docs/NL-EP-2004.md) |
| [Poland](data/pl.json) | 13 June | 6,258,550 | 6,091,531 | 1,887 | 54 | [PKW protocol](docs/PL-EP-2004.md) |
| [Portugal](data/pt.json) | 13 June | 3,404,782 | 3,270,116 | 311 | 24 | [CNE map](docs/PT-EP-2004.md) |
| [Slovakia](data/sk.json) | 13 June | 714,508 | 701,595 | — | 14 | [Statistical Office](docs/SK-EP-2004.md) |
| [Slovenia](data/si.json) | 13 June | 461,879 | 435,869 | 91 | 7 | [DVK results](docs/SI-EP-2004.md) |
| [Spain](data/es.json) | 13 June | 15,666,507 | 15,512,282 | 1,674 | 54 | [BOE returns](docs/ES-EP-2004.md) |
| [Sweden](data/se.json) | 13 June | 2,584,464 | 2,512,069 | 372 | 19 | [National decision](docs/SE-EP-2004.md) |
| [United Kingdom](data/gb.json) | 10 June | Unknown | 17,007,880 | — | 78 | [Commons and ARK counts](docs/GB-EP-2004.md) |

Latvia’s figures count registered positions and votes credited to lists. CVK Decision 37 names all nine winners. The number of valid envelopes and individual preference scores remain unverified.

Czech turnout counts envelopes issued. Three exclusions left 806 eligible candidates in 809 positions. The Finnish totals include voters abroad. The Irish valid ballots count first preferences, with the outcomes determined after transfers.

Denmark reports all candidates who stood. Hungary’s declaration gives the 24 winning positions. The full candidate count remains unverified. Hungary recorded 1,478 fewer ballot papers than voters. Portugal’s published lists contain 311 regular entries and 89 substitutes. We counted only the regular entries.

Slovenia counted 72 fewer papers than voters. Spain counted 95,014 blank ballots as valid. Its national total of voters exceeds the ballot count by 16. The difference comes from Murcia.

Lithuania counted two valid votes separately from its 60 reporting areas. In Luxembourg the 192,185 valid papers carried 1,089,936 votes. We used the final count of 26 June. Sweden reports 372 nominees nationally and separate counts for the eight winning lists, covering 232 nominees.

Belgium’s count covers principal candidates only. Cyprus had 52 candidates on lists and seven independents. Malta counted 27 candidates over 18 rounds. Slovakia’s five winning lists had 67 candidates. The total for all 17 lists remains unverified.

France’s amended register contains 169 constituency lists. We used the constituency returns that agree with the proclamation. Poland’s 203 district lists include two different nominations numbered 20 in separate districts. The voter count excludes 3,145 invalid ballot papers.

In Greece the five winning lists returned 24 members in list order. In Italy the 15 July declaration identifies 78 winners after district choices and withdrawals. The valid total counts votes credited to lists. The national and district figures differ by one voter and by 152 blank and invalid papers.

In the Netherlands the 7,260 municipal rows reproduce all 15 list totals. The 276 individual vote counts also reproduce these totals. We reconstructed 21 awards by preference and six in list order. The original declaration remains unchecked.

The United Kingdom returned 75 members from closed lists and three by single transferable vote in Northern Ireland. The 688,289 votes left unclassified by the regional tables could not change any seat.

## European Parliament in 1999

The [15-country inventory](docs/EP-1999.md) accounts for all 626 seats. Fourteen national results cover 527 initial winners.

| Country | Poll | Voters | Valid ballots | Candidates | Seats | Checks |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| [Austria](data/at.json) | 13 June | 2,888,733 | 2,801,353 | 238 | 21 | [Allocation from preferences and list order](docs/AT-EP-1999.md) |
| [Belgium](data/be.json) | 13 June | Unknown | 6,223,142 | Unknown | 25 | [Three colleges and the July declaration](docs/BE-EP-1999.md) |
| [Denmark](data/dk.json) | 10 June | 2,023,306 | 1,970,276 | 205 | 16 | [Alliances and personal votes](docs/DK-EP-1999.md) |
| [Finland](data/fi.json) | 13 June | 1,248,122 | 1,242,303 | 140 | 16 | [Candidate totals and alliances](docs/FI-EP-1999.md) |
| [France](data/fr.json) | 13 June | 18,766,155 | 17,647,172 | 1,740 | 87 | [Register and national proclamation](docs/FR-EP-1999.md) |
| [Greece](data/gr.json) | 13 June | 6,712,684 | 6,428,696 | Unknown | 25 | [National allocation and reported winners](docs/GR-EP-1999.md) |
| [Ireland](data/ie.json) | 11 June | 1,438,287 | 1,391,740 | 42 | 15 | [Four constituencies and 23 counts](docs/IE-EP-1999.md) |
| [Italy](data/it.json) | 13 June | 34,376,467 | 31,062,426 | Unknown | 87 | [Five districts and two declarations](docs/IT-EP-1999.md) |
| [Luxembourg](data/lu.json) | 13 June | 199,597 | 180,839 | 84 | 6 | [Two allocations and provisional rankings](docs/LU-EP-1999.md) |
| [Netherlands](data/nl.json) | 10 June | 3,560,764 | 3,544,408 | 252 | 31 | [Registered positions and two preference changes](docs/NL-EP-1999.md) |
| [Portugal](data/pt.json) | 13 June | 3,467,085 | 3,353,951 | Unknown | 25 | [National declaration](docs/PT-EP-1999.md) |
| [Spain](data/es.json) | 13 June | 21,334,125 | 21,164,836 | 2,304 entries | 64 | [Nominations and national return](docs/ES-EP-1999.md) |
| [Sweden](data/se.json) | 13 June | 2,588,514 | 2,529,437 | 374 nominees | 22 | [Official results and printed positions](docs/SE-EP-1999.md) |
| [United Kingdom](data/gb.json) | 10 June | Unknown | 10,681,083 | Unknown | 87 | [Regional allocations and Northern Ireland count](docs/GB-EP-1999.md) |

In Austria we calculated the 21 initial awards from official returns. The separate declaration remains unchecked. In Luxembourg both sets of list votes give the same allocation. The provisional return and European Parliament agree. STATEC’s seat table assigns one seat differently. We used STATEC’s turnout and list vote totals and flagged the six provisional winners.

Belgium’s three college returns include 36,900 valid votes from the German-speaking college missing from the federal valid total. We used the winners declared on 1 July. In France the national commission counted 7,227 fewer valid votes than the Ministry. Both counts give the same allocation.

In Finland the national voter total agrees with the regional and municipal returns. The voter subgroups add to one more. In Portugal the court excluded list 2 after the draw. We retained the other eleven numbers.

In Greece the Ministry’s rows exceed the valid total by 340 votes. The seven other counts in Ikaria News reconcile the difference. Its list of winners agrees with the European Parliament decision. In Italy we used ParlGov for turnout and summed credited list votes across all five districts. The sources differ by 17,128 voters and 997 valid votes. We used both July notices to account for a winner who chose one of five districts.

In the Netherlands the local returns fall twelve votes short on list 8. We used the national figure. The European Parliament confirmed the 31 names we reconstructed. Individual votes remain unverified. For Great Britain we used secondary regional tables. The UK total includes 84,872 votes that we could not split between lists and individual nominations.

In Spain the valid and invalid papers account for 607 fewer voters than reported. In Barcelona the 36 lists add to 236 fewer votes than the summary reports. This difference cannot affect a seat. The valid total includes 357,567 blanks.

## European Parliament in 1996

[Austria](data/at.json) and [Finland](data/fi.json) held their first direct European elections in October. Their 37 seats are separate from the [June 1994 results](docs/EP-1994.md).

| Country | Poll | Voters | Valid ballots | Candidates | Seats | Checks |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| [Austria](docs/AT-EP-1996.md) | 13 October | 3,928,538 | 3,794,145 | 288 | 21 | [Calculated from nominations and preferences](docs/AT-EP-1996.md#initial-allocation) |
| [Finland](docs/FI-EP-1996.md) | 20 October | 2,366,504 | 2,249,411 | 207 | 16 | [Ministry declaration and candidate totals](docs/FI-EP-1996.md#initial-awards) |

Austria’s national preference counts agree with the nine state totals. We flagged differences within two states and have yet to check the separate proclamation. Finland used the same nominations in all four electoral areas. We checked two transcription errors in the Finnish web text against the Swedish notice and Statistics Finland.

## European Parliament in 1995

[Sweden](data/se.json) voted on [17 September](docs/SE-EP-1995.md) after joining the European Union. The 2,727,317 voters cast 2,683,151 valid ballots. Six parties won the 22 seats. We checked the allocation, 704 nominations and all 22 winners against Statistics Sweden’s tables. Eleven winners met the 5% personal threshold.

## European Parliament in 1994

The [twelve-country inventory](docs/EP-1994.md) accounts for all 567 seats. Eleven national results cover 468 initial winners, including 31 Dutch awards from secondary tables.

| Country | Poll | Voters | Valid ballots | Candidates | Seats | Checks |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| [Belgium](data/be.json) | 12 June | 6,537,968 | 5,966,755 | Unknown | 25 | [Three colleges and reported winners](docs/BE-EP-1994.md) |
| [Denmark](data/dk.json) | 9 June | 2,113,780 | 2,079,937 | 183 | 16 | [Three alliances and 183 personal vote totals](docs/DK-EP-1994.md) |
| [France](data/fr.json) | 12 June | 20,603,735 | 19,502,840 | 1,740 | 87 | [Closed lists and gaps in the electronic notices](docs/FR-EP-1994.md) |
| [Greece](data/gr.json) | 12 June | 6,803,884 | 6,532,591 | Unknown | 25 | [Two quotas and the list of winners](docs/GR-EP-1994.md) |
| [Ireland](data/ie.json) | 9 June | 1,157,296 | 1,137,490 | 52 | 15 | [Four constituencies and 36 counts](docs/IE-EP-1994.md) |
| [Italy](data/it.json) | 12 June | 35,667,440 | 32,949,725 | Unknown | 87 | [Five districts and two declarations](docs/IT-EP-1994.md) |
| [Luxembourg](data/lu.json) | 12 June | 198,370 | 178,643 | 120 | 6 | [Government bulletin and personal votes](docs/LU-EP-1994.md) |
| [Netherlands](data/nl.json) | 9 June | 4,146,730 | 4,133,557 | 246 | 31 | [National allocation, 6,908 local rows and reported winners](docs/NL-EP-1994.md) |
| [Portugal](data/pt.json) | 12 June | 3,044,001 | 2,949,765 | Unknown | 25 | [Fourteen admitted lists and national declaration](docs/PT-EP-1994.md) |
| [Spain](data/es.json) | 12 June | 18,664,053 | 18,578,415 | 2,042 entries | 64 | [Nominations, 52 reporting areas and proclamation](docs/ES-EP-1994.md) |
| [United Kingdom](data/gb.json) | 9 June | Unknown | 15,852,232 | 554 | 87 | [84 single-member constituencies and the Northern Ireland count](docs/GB-EP-1994.md) |

In Belgium we checked all 208 cantons and recalculated seats by language college. In France we used the Ministry’s 106 reporting areas. They give 52.76% turnout against the European Parliament’s 52.71%. The electronic proclamation omits 39 winning names. In Luxembourg the government bulletin supplies all 120 personal vote counts.

The Greek count gives 71.24% turnout against Parliament’s 73.18%. Italy’s five districts balance and give 35,769 more valid votes than ParlGov. In the United Kingdom the constituency totals fall 357 votes short of the national compilation. We used the district figures in both cases.

The Dutch national and local totals agree. The European Parliament decision lists 30 Dutch mandates as of 25 October. The candidate tables mark 31 winners. Their lists match the official seat counts. The individual votes fall 27,307 short across the eleven lists, so we omitted them.

Ireland’s cumulative totals balance in all 36 counts. Individual transfers differ by one vote in Dublin and 500 in Munster. In Spain the papers exceed the voter count by two. We traced the difference to Albacete, Alicante and Ávila. The return reports votes for 32 of the 35 numbered lists. We counted regular positions on those 32 lists.

## European Parliament in 1989

The [twelve-country inventory](docs/EP-1989.md) separates 515 seats chosen by voters from three Berlin seats chosen by the local parliament. National returns and individual winners still need checking.

## Estonia

The following coverage and counting rules apply to Estonia only.

- `ee:election:assembly:1919` covers the 5–7 April Asutav Kogu election in one nationwide constituency. It links to `ee:assembly:asutav-kogu`, which opened on 23 April. The approved returns give votes and seats for all ten lists. The turnout figures include the armed forces, and reported participation exceeds classified ballot papers by 396. The final candidate count is unverified. [Constituent Assembly sources and counting rules](docs/CONTRIBUTING.md#1919-constituent-assembly)
- `ee:election:municipal:<year>`: ten regular municipal council elections, 1993–2025. `municipal.municipalities` counts councils in the published summary. `seats` counts mandates across these councils, not necessarily filled seats. `municipal.independent_candidates` is available throughout; separate `party_candidates` and `alliance_candidates` begin in 2005. These count nominations, not memberships. A local district number alone does not identify a constituency nationally.
- `ee:election:parliament:<year>` covers five elections from 1920 to 1932 and nine from 1992 to 2023. The prewar records use district names as keys and report the number of people returned from each district under `elected_candidates`. The national candidate counts for 1920 (1,655), 1929 (2,258) and 1932 (1,890) are list entries, including repeat appearances. Candidate counts for 1923 and 1926 remain unverified. [Prewar sources and counting rules](docs/CONTRIBUTING.md#prewar-riigikogu)
- `ee:election:european-parliament:<year>`: five European Parliament elections, 2004–2024. No national `term_id`. Estonia is one constituency, represented by `districts["1"]`. The national results already describe that constituency, so the per-list district maps are omitted.

For the 2019 European Parliament election, `seats` counts the six seats at the opening of the term. The seventh seat took effect on 2020-02-01 after the UK's withdrawal. `additional_seat` records its date, party ID and evidence. Count it once from that date, not as a second election or as a seventh initial seat.

`list_vote_target` records what a voter selected on the ballot. When the rules differ within an election, read the field on each district instead. The [United Kingdom in 2019](docs/GB-EP-2019.md) uses both `list` and `candidate`. In 1919 voters selected a list. Prewar Riigikogu voters selected a list and could mark a candidate preference. In the 2009 European election voters chose a list or an independent, so candidates on party lists have no individual vote count. In the other Estonian elections here voters selected a candidate.

## Municipal councils

For 2013, 2017, 2021 and 2025, `municipal.councils` maps the election authority's four-character codes to the council size and counts by nomination type and local district. Keep leading zeros. Use the election ID, council code and district number together. For example, `ee:election:municipal:2025` → `municipal.councils["0784"]` gives Tallinn's 79 seats and 1,121 candidacies, with 140 in `district_candidates["1"]`. The district and nomination breakdowns count the same candidacies.

For local turnout divide `voters` by `turnout_denominator` within the same council. In Tallinn in 2025, 196,596 of 324,716 registered voters participated (60.5%). For a combined rate, sum each count before dividing rather than averaging council percentages.

Check the code at each election. Tartu city used `0795` in 2013 and `0793` in 2017. For mergers, the 2021 Jõhvi (`0251`) and Toila (`0803`) councils have a single 2025 election entry (`0250`). Use the election-time source label, not a current directory name.

`municipal.results` covers 2013, 2017, 2021 and 2025. Sum votes, candidacies and seats across `parties` (by registry ID), `alliances` (all local alliances combined) and `independents`. Seats are summed across local contests. For all four elections, `mandates_by_type` groups the same seats by how they were won. The [2017 calculation](docs/CONTRIBUTING.md#initial-council-mandates-in-2017) explains why Tartu’s 41 list mandates count as district seats. See the [initial results](docs/CONTRIBUTING.md#initial-council-mandates-in-2021-and-2025) for the correction to the 2021 Narva and Narva-Jõesuu totals.

In 2013, the [215 council reports](docs/CONTRIBUTING.md#2013-municipal-group-coverage) give 625,334 votes for candidates. The statistical volume records 625,336 valid ballots. Use the former for group shares and keep the two-vote difference separate. The published votes reproduce all 2,951 mandates.

## Parliamentary and assembly results

Where present, `results` gives the source and vote totals by nomination type. For [mixed-member elections](docs/LT.md#definitions-and-ballot-coverage), read each ballot separately.

In Finland from 1966 and Latvia from 1993, `district_votes` and `district_seats` split each result by constituency. The `district_candidates` counts start in 1966 for Finland and 1995 for Latvia. Finland in 1966 has 1,038 nominations for 1,020 candidates (`candidate_basis: list_entries`). Latvia in 2010 has 1,234 registrations after one exclusion in Kurzeme. The published results retain all 1,235 original positions. Latvia recorded 1,765 entries for 1,007 candidates in 1995 and 1,958 entries for 1,081 candidates in 1998. Distinct counts by list remain unknown. For Latvia in 2002 and 2006, sum `district_candidates` for constituency entries and `candidates` across lists for distinct people. The Latvian `list_number` applies nationally. For 1993 the [official draw](docs/LV.md#initial-allocation-for-5-and-6-june-1993) confirms all 23 numbers. The rows retain the archive order. A Finnish joint list number applies within its constituency.

- `parties` contains Estonian results keyed by [registration ID](https://github.com/poliitika/parties/blob/main/data/ee.json) from 1999 onward.
- `other_lists` contains election-time lists without a verified registration ID. The `kind` can be `alliance`, `joint_list`, `party` or `party_or_association`. The last covers historical groups and the combined category in Estonia's 1992 source, as well as Latvian ballot lists and two Finnish categories, KESK/LKP in 1983 and Vihreät in 1987. In Finland in 2023, keep the 22 party labels and five joint lists separate. Parties can pool votes for seat allocation within a constituency.
- `independents` gives the combined results of independent candidates. Where Finland groups other nominations together, `combined_nominations` replaces `independents`. It counts as one category when summing the results. It cannot identify a specific ballot list.
- In Greece, `unclassified_nominations` covers 25,736 valid votes in [1994](docs/GR-EP-1994.md#national-return) and 56,879 in [1999](docs/GR-EP-1999.md#national-return) outside the 24 named rows in each return. In the United Kingdom in [1994](docs/GB-EP-1994.md#great-britain) it covers 19 nominations with 50,403 votes. In [1999](docs/GB-EP-1999.md) and [2004](docs/GB-EP-2004.md) it covers votes grouped together for smaller lists and individual nominations. Count these separately from known independent votes. None of these groups received seats.

Sum `votes` and `seats` across all reported groups to reproduce credited votes and initial seats. See the [2024 election notes](#european-parliament-in-2024) for valid votes outside the lists and ballots with several votes. Sum `candidates` when the group counts are available. `results.candidates_source` cites the candidate counts. These count candidacies, not party members or distinct people across elections. The absence of an ID does not imply zero votes.

Use the election's `name` for display, not the current register name. The same legal entity can run under different names. `seats` counts mandates won at the election, not later parliamentary membership. For a party's vote share, divide `votes` by `valid_ballots`.

```js
const { elections } = require('./data/ee.json');
const result = elections['ee:election:parliament:2023'].results;
const party = result.parties['ee:reg:80043147'];
console.log(party.seats); // 37
console.log(party.district_votes['4']); // 42277
console.log(party.district_candidates['4']); // 18
```

## Electoral districts

`electoral_districts` counts constituencies that elect representatives. `voting_districts` counts administrative voting districts, and `polling_places_abroad` preserves the election archive’s overseas polling indicator. In 2023 these were 12, 405 and 40 respectively. The [overseas schedule](docs/CONTRIBUTING.md#riigikogu) lists 41 venues in 38 countries. The Election Office groups the Toronto session under the Ottawa embassy. Do not add these counts together. `districts` maps each district key to its name. `allocated_seats`, when present, gives the seats apportioned before voting. Use the election ID and district key together. For example, `districts["10"]` included both Tartu city and county in 1992, but only Tartu city in 2023.

For all 106 Riigikogu district records, `turnout_denominator` is the published electorate for turnout and `turnout_percent` is rounded to one decimal place. The denominators sum to the national basis. Exact district `voters` are available for 2023. Do not recover missing counts by multiplying rounded percentages by electorates.

`elected_candidates` counts people elected who stood in that district, including recipients of nationwide compensation mandates. In 2023, district 1 had 10 allocated seats but 13 successful candidates. Both measures separately sum to 101. National `mandates_by_type` instead describes **how** those 101 seats were won: `personal`, `district` or `compensation`. Do not add these measures together.

For the Riigikogu, each party, historical group and combined independent result has a `district_votes` map using the keys in `districts`. A zero records no valid votes and leaves ballot presence unknown. `results.district_votes_source` links to the source table. For 1923, the 26 group rows use the historical columns of the 1926 comparison, with the reconstructed Vene ühendatud count for Tartumaa documented in `flags`. [1923 constituency sources](docs/CONTRIBUTING.md#1923-constituency-votes)

For 1932 and the modern Riigikogu elections except 1999, each group also has `district_candidates`, cited in `results.district_candidates_source`. In 1999 the detailed returns show 1,884 candidates against 1,885 in the final summary. We retain the official summary and omit that district breakdown. A zero here means the group had no candidates in that district. Never infer that from zero votes alone.

All 14 parliamentary elections include district seats and `valid_ballots`. For 1995 we use the parliamentary totals; the archive's district quotas differ by 16 votes (see `flags`). District `candidates` counts are available for 1932, the modern Riigikogu elections except 1999, and all five single-constituency European elections. Missing counts are unknown, not zero.

## Home voting and voting abroad

`home_voting.total` counts people who voted at home, not all voters in their area of residence. Counts are available from 1999. For the 2023 Riigikogu election, the detailed results and parliamentary report give 3,663; the archive gives 3,502, the number of invalid ballots. See `flags`.

`voting_abroad` gives the election archive’s `total`, `paper` and, where applicable, `electronic` figures for Riigikogu and European Parliament elections. This is not a measure of all voters temporarily outside the country. The electronic component overlaps `internet_voting`. Neither home nor overseas figures should be added to turnout.

## Advance voting

`advance_voting.total` covers 23 Estonian elections. Advance polling took place for the 1992 Riigikogu election, and its nationwide total remains unverified. Only the total is available for municipal elections in 1993 and 1996 and the 1995 Riigikogu election. For the 2025 municipal election the derived total of 433,233 adds 162,415 advance paper voters and 270,818 electronic ballots that entered the count. The paper split by residence is unavailable. [Advance-voting sources](docs/CONTRIBUTING.md#advance-voting)

`at_residence` and `outside_residence` classify paper voting by area of residence, not voting at home. The 2024 European election also has 495 paper voters with `residence_unspecified`. The total already includes `electronic` where reported. In 2024, the advance total of 254,887 includes the 153,269 electronic ballots that entered the count. [European Parliament advance-voting table](https://www.valimised.ee/et/valimiste-arhiiv/euroopa-parlamendi-valimised/toimunud-euroopa-parlamendi-valimised)

## Internet voting

Municipal internet voting starts in 2005 and covers national totals. In 2013, subtracting 146 cancellations from 133,808 internet voters gives 133,662 counted votes. The footnote on invalid votes applies to 2011. The 2013 figures leave the treatment of one invalid vote and the number of paper overrides unclear. In 2021, 1,966 paper-ballot overrides and one invalid ballot were excluded before counting, leaving 273,620 counted and valid ballots. In 2025, 270,818 ballots entered the count. Three were invalid, leaving 270,815 valid. [Municipal sources and counting rules](docs/CONTRIBUTING.md#municipal-councils)

From 2007 for the Riigikogu and 2009 for the European Parliament, each group's `internet_votes` is the valid online **subset** of its `votes`. For example, in 2023 Eesti Reformierakond received 130,072 of its 190,632 votes online. Subtract, rather than add, to get its 60,560 paper votes.

`internet_voting.voters` counts people who voted online, not submissions. `repeat_votes` counts earlier online votes replaced online. Where available, subtract `cancelled_ballots` from `voters` to get `counted_ballots`, then subtract any `invalid_ballots` found during counting to get `valid_ballots`. In 2015 and 2023, one counted ballot was invalid each year. `invalid_in_cancelled` records invalid ballots already included in `cancelled_ballots`, as with one ballot in 2011. The sum of groups' `internet_votes` gives `internet_voting.valid_ballots`.

In the 2024 European election, 578 paper overrides and one invalid online ballot accounted for 579 exclusions from 153,848 internet voters. Of the 153,269 ballots that entered the count, one was invalid, leaving 153,268 valid online votes. [Final audit, p. 5](https://www.valimised.ee/sites/default/files/2024-08/Aruanne%20EP2024%20e-valimiste%20audit_0.pdf#page=5)

## Comparing turnout

When the authority publishes a rate and valid votes without verified participation counts, check `turnout_basis` and `flags` before using `voters` or `invalid_ballots`. Both counts can be absent, as in Italy in [2019](docs/IT-EP-2019.md) and [2024](docs/IT-EP-2024.md).

`voters` counts participants, including invalid ballots. `turnout_denominator` is the published base for `turnout_percent`, **not necessarily the full electoral roll**. Check `turnout_basis` before comparing years:

- Parliamentary elections from 1992 through 2019 use `excluding_nonvoting_residents_abroad` and exclude permanent residents abroad who did not vote.
- The 1919 Asutav Kogu electorate includes the armed forces. The national turnout uses the credentials report's participant count, which is 396 higher than the sum of valid list votes and invalid papers.
- From 1923 through 1932, `all_registered` includes the armed forces in the national electorate and voter count.
- Parliamentary elections from 2023 and municipal elections: `all_registered` includes everyone on the relevant voter lists. For municipal elections these are local rolls. Eligibility rules change over time; identical bases do not imply identical electorates.

The published Riigikogu rates of 63.7% in 2019 and 63.5% in 2023 are not directly comparable. We retain the official figures rather than substituting estimates. The 1995 record also has a `flags` entry explaining conflicting participation counts.

## Checks

With `jsonschema` installed, run `python3 -B -m unittest discover -s tools` from this repository. Check out `parties` and `parliaments` alongside this repository to verify legal entity IDs, `term_id` links and election dates. Each link test is skipped if its corresponding repository is absent. The shared validator checks schema and flags. The shared timeline checks `assembly_id` links and polling dates against assembly openings. [Dataset checks](https://github.com/poliitika/.github#dataset-checks)

## License

For 1996 we checked the [Austrian Interior Ministry’s returns](docs/AT-EP-1996.md#reuse), [Statistics Finland and the Finnish Ministry of Justice](docs/FI-EP-1996.md#reuse). Statistics Finland publishes its tables under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

For 1994 we used [Ikaria News and ParlGov](docs/GR-EP-1994.md#reuse), the [Italian declarations and district returns](docs/IT-EP-1994.md#identity-and-reuse) and [British constituency tables and the ARK count](docs/GB-EP-1994.md#identity-and-reuse). Adaptations of the cited Wikipedia tables remain under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). For 1995 we selected election facts from [Statistics Sweden](docs/SE-EP-1995.md). Källa: SCB.

For 1994 we checked the [Belgian federal returns and CRISP studies](docs/BE-EP-1994.md#reuse), the [French Ministry, DILA and France Politique](docs/FR-EP-1994.md#identity-and-reuse) and [Luxembourg’s government bulletin, election portal and STATEC tables](docs/LU-EP-1994.md#reuse). The French ministry workbooks and DILA texts use Licence Ouverte 1.0 and 2.0 respectively. We compared [Dutch list totals, order and reported winners](docs/NL-EP-1994.md) using the Kiesraad (CC0), DNPP and the cited revisions by Wikipedia contributors. Adaptations of those tables remain under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

For 1994 we recalculated seat allocations and checked the winners against the returns of [Denmark’s Ministry of the Interior](docs/DK-EP-1994.md#reuse), [Portugal’s Comissão Nacional de Eleições](docs/PT-EP-1994.md#sources-and-reuse) and [Spain’s Junta Electoral Central](docs/ES-EP-1994.md#reuse). Basado en datos de la Agencia Estatal Boletín Oficial del Estado. Checked on 31 December 2026. Seat totals and directory checks © European Union – Source: European Parliament.

For 1999 we checked the [Greek Ministry return and Ikaria News](docs/GR-EP-1999.md#national-return) and the [Italian declarations in the Gazzetta Ufficiale](docs/IT-EP-1999.md#allocation-and-declared-winners). We compared [ParlGov and the national and district tables by Italian Wikipedia contributors](docs/IT-EP-1999.md#district-votes-and-turnout). Adaptations of those tables remain under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

For 1999 we used the [Belgian Chamber and federal election returns](docs/BE-EP-1999.md#reuse), [France’s Ministry of the Interior and DILA](docs/FR-EP-1999.md#identity-and-reuse) (Licence Ouverte 1.0 and 2.0 respectively), the [Kiesraad](docs/NL-EP-1999.md#comparing-elections) (CC0) and [ARK](docs/GB-EP-1999.md#identity-and-reuse). We checked [Dutch preference changes](docs/NL-EP-1999.md#individual-awards) and recalculated [British regional results](docs/GB-EP-1999.md#regional-votes-and-seats) using the cited revisions by Wikipedia contributors. Adaptations of those tables remain under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

For 1999 we also checked the returns of [Austria’s Federal Electoral Authority](docs/AT-EP-1999.md#reuse), [Denmark’s Ministry of the Interior](docs/DK-EP-1999.md#reuse), [Luxembourg’s election portal and STATEC](docs/LU-EP-1999.md#reuse) and [Statistics Sweden](docs/SE-EP-1999.md#reuse). We selected election facts, compared sources and recalculated the allocations.

For the 1999 European elections we checked and reformatted the results of [Statistics Finland](docs/FI-EP-1999.md#reuse) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), [Portugal’s Comissão Nacional de Eleições](docs/PT-EP-1999.md#sources-and-reuse) and [Spain’s Junta Electoral Central](docs/ES-EP-1999.md#reuse). Basado en datos de la Agencia Estatal Boletín Oficial del Estado. Checked on 31 December 2026. Seat totals and directory checks © European Union – Source: European Parliament.

For the 2004 European elections we recalculated seat allocations and checked the initial awards against [Český statistický úřad (ČSÚ)](docs/CZ-EP-2004.md#identity-and-reuse) and [Statistics Finland and the Finnish Ministry of Justice](docs/FI-EP-2004.md#reuse). The ČSÚ statistical publications and StatFin tables are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

For the same election we checked [Denmark’s Ministry of the Interior and Health](docs/DK-EP-2004.md#reuse), [Hungary’s National Election Committee in Magyar Közlöny](docs/HU-EP-2004.md#identity-and-reuse) and [Portugal’s National Election Commission and Ministry of Internal Administration](docs/PT-EP-2004.md#sources-and-reuse). We transcribed the electoral facts and checked the allocation of seats.

We also verified the 2004 awards against [Austria’s Federal Electoral Authority](docs/AT-EP-2004.md#reuse), [Slovenia’s Državna volilna komisija](docs/SI-EP-2004.md#identity-and-reuse) and [Spain’s Junta Electoral Central](docs/ES-EP-2004.md#reuse). We checked the preferences in Austria and Slovenia and the order on the Spanish closed lists.

For 2004 we checked the national decisions and vote tables of [Lithuania’s Central Electoral Commission](docs/LT-EP-2004.md#identities-and-reuse), [Luxembourg’s electoral bureau](docs/LU-EP-2004.md#identity-and-reuse) and [Sweden’s Valmyndigheten](docs/SE-EP-2004.md#repeat-winners-and-reuse). We recalculated the seats and checked the original list positions of the winners.

We used the 2004 returns of [Belgium’s federal election authority](docs/BE-EP-2004.md#identities-and-reuse), [Poland’s National Electoral Commission](docs/PL-EP-2004.md#reuse) and the [Statistical Office of the Slovak Republic](docs/SK-EP-2004.md#reuse). For [France](docs/FR-EP-2004.md#identity-and-reuse) we checked the Ministère de l’intérieur’s constituency returns under Licence Ouverte 1.0 and DILA’s Journal officiel under Licence Ouverte 2.0.

For [Cyprus in 2004](docs/CY-EP-2004.md#reuse) we combined polling centre returns from the Ministry of the Interior under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and used the Cyprus Mail’s report of the winners. We checked all 18 counts in the [University of Malta’s Malta Elections project](docs/MT-EP-2004.md#identity-and-reuse). The university requests credit for research and non-commercial use and permission for commercial use of project material.

For [Greece in 2004](docs/GR-EP-2004.md#identity-check) we used the Ministry of the Interior’s results preserved by Arquivo.pt and the election report in Ta Nea. For the [United Kingdom](docs/GB-EP-2004.md#identity-and-reuse) we checked the House of Commons Library’s Research Paper 04/50 and ARK’s Northern Ireland count. [Italy’s declaration](docs/IT-EP-2004.md#identity-and-reuse) comes from the Gazzetta Ufficiale. We checked the Italian Wikipedia contributors’ national and district vote tables against ParlGov. See the [cited revisions](docs/IT-EP-2004.md#district-votes-and-turnout) and [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

For [Latvia in 2004](docs/LV-EP-2004.md#sources-and-reuse) we checked the Central Election Commission’s returns, the nominations and Decision 37 published in Latvijas Vēstnesis. For the [Netherlands](docs/NL-EP-2004.md#individual-awards) we compared the Kiesraad’s CC0 results with the candidate tables by English and Dutch Wikipedia contributors. Adaptations of those tables remain under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

We selected and reformatted election facts from the Department of Housing, Local Government and Heritage’s [1994](https://data.gov.ie/dataset/1994-european-parliament-election-results), [1999](https://data.gov.ie/dataset/1999-european-parliament-election-results), [2004](https://data.gov.ie/dataset/2004-european-parliament-election-results), [2009](https://data.gov.ie/dataset/2009-european-parliament-election-results) and [2024 European Parliament election results](https://data.gov.ie/dataset/2024-european-parliament-election-results). The department publishes the data under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The same licence applies to adaptations of that material.

For Cyprus in 2009 we summed polling centre returns from the [Ministry of the Interior](https://www.data.gov.cy/el/dataset/episima-apotelesmata-eyroeklogon-2009) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The Cyprus Mail reported the winners and three personal vote totals.

For [Sweden in 2009](docs/SE-EP-2009.md) we used Valmyndigheten’s decision, results and archived ballots and checked the counts against Statistics Sweden. The [Italian declaration](docs/IT-EP-2009.md) comes from the Gazzetta Ufficiale. The [UK results](docs/GB-EP-2009.md) credit the House of Commons Library, the Electoral Office for Northern Ireland and the returning officers for East of England, West Midlands, South East and Scotland. The declarations come from the council archives of Southend-on-Sea, Bromsgrove, Dover and Edinburgh. Contains Greater London Authority information © Greater London Authority 2009 under the [Open Government Licence v2.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/2/).

The Italian and UK notes link the specific results tables by Wikipedia contributors. We checked and reformatted vote totals, corrected two UK figures and recalculated seats. Adaptations of the tables remain under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

For France in 2009 we checked the [national proclamation](https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000020735390) in the DILA archive under [Licence Ouverte 2.0](https://www.etalab.gouv.fr/wp-content/uploads/2017/04/ETALAB-Licence-Ouverte-v2.0.pdf). The Ministry of the Interior’s [results](https://www.data.gouv.fr/datasets/elections-europeennes-2009-resultats-571327), updated 19 May 2014, use [Licence Ouverte 1.0](https://www.etalab.gouv.fr/wp-content/uploads/2014/05/Licence_Ouverte.pdf).

For Belgium we used the Service public fédéral Intérieur / Federale Overheidsdienst Binnenlandse Zaken college returns. For Romania we used the Central Electoral Bureau’s returns and declarations. The returns for 2009 and 2014 establish the order of winners within each list. For Malta in 2009 we used the University of Malta’s [Malta Elections project](https://www.um.edu.mt/r/projects/maltaelections/elections/mep/elect2009). For later elections we checked the first counts reported by the Times of Malta, the TVM declaration report and the European Parliament’s [election confirmation](https://valletta.europarl.europa.eu/home/meps.html).

[![License: MITNC-1.0](https://img.shields.io/badge/license-MITNC--1.0-blue)](LICENSE)

The [MIT + NO CLAUDE License](LICENSE) covers original contributions to this repository, including the selection and arrangement of data where protected. It does not restrict reuse of public-domain facts or change the terms of third-party material. See `sources` in each country file for the original sources.

We selected and reformatted data from the Estonian State Electoral Office’s [election open data](https://www.valimised.ee/et/valimiste-arhiiv/valimiste-avaandmed) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). The source data remains under CC BY 4.0.

Basado en datos de la [Agencia Estatal Boletín Oficial del Estado](https://www.boe.es). See the [Spanish corrections and sources](docs/ES-EP-2024.md).

The [2024 election notes](#european-parliament-in-2024) credit each national authority and document reuse terms and calculations.

We calculated the Lithuanian ballot breakdowns from [VRK returns](docs/LT.md) under the [open data terms](https://pre-prod.vrk.lt/lt/atviri-duomenys). The calculations are our own. See the [Finnish Ministry of Justice](docs/FI.md) and [Latvian CVK](docs/LV.md) sources for each election. Latvia’s 2014, 2018 and 2022 open data carry CC0. Check the terms for each election separately.
