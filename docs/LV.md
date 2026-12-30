# Latvia: Saeima elections

For local elections, see Latvia’s municipal elections in [1920](LV-1920-municipal.md), [1922](LV-1922-municipal.md), [1925](LV-1925-municipal.md), [1928](LV-1928-municipal.md) and [1931](LV-1931-municipal.md).

## 5th Saeima, 1993

The [Saeima overview](https://www.saeima.lv/lv/sasaukumi/5-saeima/) and [parliamentary history](https://www.saeima.lv/arhivs/8_saeima/likumdev_vesture.htm) date the election to **5 and 6 June 1993**. The term record uses the first day. The [opening transcript](https://www.saeima.lv/steno/st_93/060793.html) dates the first sitting to **6 July 1993**. The term ends at the [6th Saeima's first sitting on 7 November 1995](https://www.saeima.lv/steno/st_95/st0711.html). The [online election notice](https://likumi.lv/ta/id/62990-par-5-saeimas-velesanu-izsludinasanu) reads “5. un 3. jūnijā”, which conflicts with both parliamentary accounts.

The [CVK results archive](https://arhivs.cvk.lv/lv/5-saeimas-velesanas/) lists 23 national totals adding to **1,118,316 list votes**. The eight successful lists won all 100 seats. The [CVK's 2011 briefing](https://www.vestnesis.lv/ta/id/236136) reports 879 candidates, 18,413 overseas voters and 1,118,316 participants nationwide. The Saeima also gives 1,118,316 voters and 89.9% turnout. The briefing's electorate of 1,245,124 gives 89.82%, or 89.8% to one decimal place. We retain the published 89.9% with `turnout_basis: "unverified"` and leave the denominator open. We use the credited list votes for `valid_ballots` and set `valid_ballot_basis` to `credited_list_votes`. The voter count equals the sum of list votes. The number of invalid papers remains unknown. Sections 45–47 of the election law and the [CVK's counting instructions of 27 April 1993](https://likumi.lv/ta/id/235785-par-instrukcijas-par-balsu-skaitisanu-velesanu-iecirknos-apstiprinasanu) require separate counts for valid and invalid envelopes and papers.

The [20 October 1992 law for the 5th Saeima](https://likumi.lv/ta/id/66524-par-5-saeimas-velesanam) adapted the 1922 election law. Sections 10 and 17 divided 100 seats among Rīga, Vidzeme, Latgale, Kurzeme and Zemgale by registered voters on the election announcement date, using largest remainders. [CVK Decision No. 11 of 19 February 1993](https://likumi.lv/ta/id/286158-par-velesanu-apgabalos-ievelamo-deputatu-skaita-noteiksanu) assigned **24, 26, 20, 14 and 16 seats**, respectively. Sections 62–67 included overseas returns in Rīga. Under the [amendment to section 39](https://likumi.lv/ta/id/60004-par-papildinajumu-latvijas-republikas-likuma-par-5-saeimas-velesanam), citizens registered abroad could also vote by post.

Sections 18–20 required written consent and at least 100 voter signatures per district list. A candidate could run under one list name in multiple districts. Each district list was limited to the number of seats there. Section 28 assigned the same number across districts, drawing first among lists running in all five. Section 35 allowed positive marks and deletions on one selected list.

Section 51 set a **4% national threshold** based on total votes cast. The generic 5% column heading in the 2011 briefing does not describe the 1993 rule. District seats went to the highest Sainte-Laguë quotients using successive odd divisors, limited by each list's candidate count. Sections 56¹–56² ranked candidates by list votes plus positive marks minus deletions, with ties settled by submitted order. A multiple winner kept the district with the highest personal score and the next candidate took each other seat.

The [CVK national return](https://arhivs.cvk.lv/lv/5-saeimas-velesanas/) gives the vote share for each of the 23 lists. All shares agree to five decimal places with the list totals divided by 1,118,316. The eight lists above the 4% threshold received **36, 15, 13, 12, 7, 6, 6 and 5 seats** in archive order. The last of these lists received 53,303 votes (4.76636%). Applying the later 5% threshold would wrongly exclude it.

### Initial allocation for 5 and 6 June 1993

The [19 June 1993 issue of *Latvijas Vēstnesis*, no. 40, pp. 1–2](https://www.vestnesis.lv/url/2461?laikraksts=1) prints the elected deputies and the [results for the 5th Saeima](https://digitalabiblioteka.lv/?id=A24038821). On 30 December 2026 we checked all 115 entries in the vote table on page 2. Each list's five figures add up to its published national total, and all 23 totals are distinct and agree with the CVK archive. We retain the archive's names, quotation marks and row order. The district `valid_ballots` figures sum credited list votes on the same basis as the nationwide figure.

The numbered columns below follow the list references in the gazette. The seat table gives both a national rank and a separate list reference. For example, the top list has rank 1 and reference 22. The CVK archive's `Npk` column gives only row order. [CVK Decision 170 of 3 May 1993](https://www.vestnesis.lv/ta/id/235797) records the draw of all 23 list numbers under § 28. We compared the [second publication](https://likumi.lv/ta/id/235797) with the gazette and matched all 23 printed references to the archive using the distinct national vote totals. The snapshot records the drawn number in `list_number`. We preserved the archive labels even where wording varies, as on list 9. The draw gives no individual candidate positions.

| Constituency | List votes | 1 | 4 | 11 | 12 | 15 | 19 | 21 | 22 | Seats |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Rīga | 275,242 | 2 | 2 | 5 | 1 | 2 | 4 | 2 | 6 | 24 |
| Vidzeme | 298,346 | 2 | 3 | 4 | 2 | 1 | 2 | 1 | 11 | 26 |
| Latgale | 211,541 | 0 | 2 | 1 | 0 | 1 | 5 | 4 | 7 | 20 |
| Kurzeme | 158,439 | 1 | 2 | 1 | 1 | 1 | 1 | 0 | 7 | 14 |
| Zemgale | 174,748 | 1 | 3 | 4 | 1 | 1 | 1 | 0 | 5 | 16 |
| Total | 1,118,316 | 6 | 12 | 15 | 5 | 6 | 13 | 7 | 36 | 100 |

Page 2 records the seats awarded by district (`elected_candidates`) and by list in each district (`district_seats`). All five district totals match the pre-election apportionment (`allocated_seats`). Applying the 4% threshold and successive odd divisors reproduced every allocation without a tie at the cutoff. The check used as many quotients per eligible list as there were seats in the district. The actual district list lengths remain unknown.

The eight groups of elected deputies on page 1 contain **36, 15, 13, 12, 7, 6, 6 and 5 entries**. Their sum agrees with the 100 elected deputies in the [opening transcript](https://www.saeima.lv/steno/st_93/060793.html). The third group continues in the second column. The entries give residence. They leave the constituency of each win and the treatment of multiple wins unverified.

[Sections 68 and 69 of the election law](https://likumi.lv/ta/id/66524-par-5-saeimas-velesanam) required a separate publication of the complete results within six months, with votes for each candidate on each list in every polling station. It had to be freely available in state libraries. After publication all commissions had to send their protocols to the Latvian State Archives.

The [Latvian union catalogue, record LNC04 000001471](https://kopkatalogs.lv/F/?func=direct&doc_number=000001471&local_base=lnc04) identifies the Central Election Commission's *Latvijas Republikas 5. Saeimas vēlēšanas* (*5. Saeimas vēlēšanu oficiālie rezultāti*), Rīga, 1993. The [National Library of Latvia, Grāmatu krātuve](https://kopkatalogs.lv/F/?func=item-global&doc_library=LNC04&doc_number=000001471&sub_library=NBAGK) lists both volumes under shelf mark **L94-4/83**. The record gives no digital copy of these volumes. Check the candidate returns and the disposition of multiple wins before assigning the 100 seats to individual election entries.

## 6th Saeima, 1995

The [Saeima overview](https://www.saeima.lv/lv/sasaukumi/6-saeima/) dates the election to **30 September and 1 October 1995**. The term data use the first polling day. The 6th Saeima [first sat on 7 November 1995](https://www.saeima.lv/steno/st_95/st0711.html); its term ends at the [7th Saeima's first sitting on 3 November 1998](https://www.saeima.lv/steno/1998/st0311.html).

The [final CVK results in the gazette](https://www.vestnesis.lv/ta/id/37396) report **955,392 valid envelopes**. The 19 list totals sum to **951,007 valid papers**, matching the [CVK results archive](https://arhivs.cvk.lv/lv/6-saeimas-velesanas/). In Rīga, Vidzeme, Latgale, Kurzeme and Zemgale, respectively, the archive gives 244,366, 259,911, 166,902, 135,992 and 143,836 valid papers; every list's district votes reconcile nationally. The final allocations of 27, 25, 19, 14 and 15 seats sum to 100. The [CVK's 1998 apportionment report](https://www.vestnesis.lv/ta/id/48652) confirms the same allocations for 1995. Nine lists cleared the 5% threshold, which [section 38 of the law in force](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=30.09.1995#p38) based on valid envelopes. The [CVK's 2011 briefing](https://www.vestnesis.lv/ta/id/236136) counts 1,007 candidates nationally.

The [unofficial count](https://www.vestnesis.lv/ta/id/37046) prints 942,722 valid envelopes nationally, but its five district counts sum to 942,771 (49 more). The [final approval report](https://www.vestnesis.lv/ta/id/37397) attributes a seat transfer from list 10 to list 2 to the overseas results; the final seat counts are five and eight, respectively. Section 48 assigned overseas votes to Rīga. The [Saeima's historical account](https://www.saeima.lv/arhivs/8_saeima/likumdev_vesture.htm) gives 12,501 voters abroad; the 2011 CVK briefing gives 12,525. Neither is added to the final nationwide envelope count. Final district envelope counts were not verified.

**Data gap:** The law counted valid envelopes as participation, and both the Saeima and the [1998 gazette fact sheet](https://www.vestnesis.lv/ta/id/218321) report **955,392 voters (71.9%)**. The 2011 CVK briefing's electorate of 1,312,638 gives 72.78%; the [CVK's 1998 referendum report](https://www.vestnesis.lv/ta/id/51461) cites 1,311,446 eligible citizens for the 6th Saeima, which gives 72.85%. The 1,334,345 from the apportionment report is a register count from four months before polling, not the polling-day electorate (it would give 71.60%). The 1998 fact sheet also reports 14,331 invalid papers. Adding those to the 951,007 valid papers yields 965,338 papers, 9,946 more than the valid-envelope count; the 4,385 envelope–paper gap is not an invalid-paper count. No exact nationwide electorate matching the published turnout was verified from a primary source. Keep the reported percentage with `turnout_basis: "unverified"` and omit `turnout_denominator`. Do not back-calculate an exact roll from a rounded percentage.

### Initial allocation for 30 September and 1 October 1995

The [CVK results and 19 linked lists](https://arhivs.cvk.lv/lv/6-saeimas-velesanas/) give **1,765 entries for 1,007 people**. Under [sections 9–11](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=30.09.1995#p9) parties and associations could nominate candidates with written consent. Several parties could submit a joint list. A candidate could appear under one list name in multiple constituencies. Each district list was limited to the number of seats there. We counted entries in each constituency and left distinct candidate counts by list open.

On 29 December 2026 we checked all 95 district list returns by summing votes both by list and by constituency. The 19 list totals and all seat counts agree with the [official results](https://www.vestnesis.lv/ta/id/37396). Nine lists reached 5% of the 955,392 valid envelopes. Dividing their votes by successive odd numbers under [section 38](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=30.09.1995#p38) reproduced all 100 seats with no cutoff ties. The numbered columns give seats by list.

| Constituency | Entries | Valid papers | 2 | 4 | 6 | 9 | 10 | 13 | 14 | 17 | 18 | Seats |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Rīga | 472 | 244,366 | 2 | 1 | 3 | 4 | 2 | 3 | 5 | 4 | 3 | 27 |
| Vidzeme | 438 | 259,911 | 2 | 3 | 1 | 5 | 0 | 4 | 4 | 4 | 2 | 25 |
| Latgale | 333 | 166,902 | 2 | 2 | 2 | 3 | 3 | 2 | 1 | 3 | 1 | 19 |
| Kurzeme | 251 | 135,992 | 1 | 1 | 0 | 3 | 0 | 3 | 2 | 3 | 1 | 14 |
| Zemgale | 271 | 143,836 | 1 | 1 | 0 | 3 | 0 | 4 | 2 | 3 | 1 | 15 |
| Total | 1,765 | 951,007 | 8 | 8 | 6 | 18 | 5 | 16 | 14 | 17 | 8 | 100 |

[CVK Decision No. 162 of 21 October](https://www.vestnesis.lv/ta/id/37396) identifies all **100 initial winners**. The alphabetical and list summaries contain the same 100 spellings. Each entry in the list summary matches exactly one winner by list and full spelling in our reconstruction.

Under [sections 39–40](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=30.09.1995#p39) the score was list votes plus positive marks minus deletions, with ballot order breaking ties. A candidate winning several seats retained the seat with the highest score. The next candidate took each remaining seat. We processed each list in descending score order while seats remained open. We skipped 93 entries with the same spelling and list as a higher-scoring winner elsewhere. Using either the published scores or the scores recomputed from marks and deletions reproduced the same 100 winners in the same constituencies. This is a consistency check without establishing personal identities across returns.

The [list 9 return](https://arhivs.cvk.lv/lv/demokratiska-partija-saimnieks/) marks the fifth entry in Latgale as elected in Rīga. The other 99 local winner markers agree with both reconstructions. The official allocation gives list 9 three seats in Latgale, and the fifth entry fills the seat missing from the local markers. The extracted returns contain 15 score discrepancies, three ordering exceptions and two tables with irregular ballot numbers. One row in Zemgale list 13 lacks a separate ballot number cell. These issues limit verification of individual scores and ranks.

## 7th Saeima, 1998

The [Saeima overview](https://www.saeima.lv/lv/sasaukumi/7-saeima/) dates the election to **3 October 1998**. The [gazette report on the CVK's final results](https://www.vestnesis.lv/ta/id/218323) gives 964,667 voters and **71.89%** turnout. That rate matches the [contemporaneous gazette fact sheet](https://www.vestnesis.lv/ta/id/218321): 1,341,942 eligible voters, including 29,930 abroad. The [CVK's 2011 briefing](https://www.vestnesis.lv/ta/id/236136) instead lists 1,318,317 eligible voters, which would give 73.17% for the same participation count.

The [CVK results archive](https://arhivs.cvk.lv/lv/7-saeimas-velesanu-rezultati/) sums to **955,581 valid papers** across 21 lists. In Rīga, Vidzeme, Latgale, Kurzeme and Zemgale, respectively, the district totals are 256,139, 259,395, 162,486, 134,239 and 143,322 papers, and 28, 25, 18, 14 and 15 seats. Each list's five district vote and seat counts reconcile nationally. The six winning lists' seat totals agree with [CVK Decision No. 119](https://www.vestnesis.lv/ta/id/218319). The [CVK aggregate candidate tables](https://arhivs.cvk.lv/lv/7-saeimas-kandidatu-statistika/) count 1,081 candidates nationally; they do not give counts by constituency.

**Data gap:** The gazette fact sheet reports 5,283 invalid papers. Together with the valid papers, these total 960,864, not 964,667. The [election law in force](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=03.10.1998#p38) uses valid envelopes for the 5% threshold, but the turnout announcement does not label its figure as the envelope count. The CVK's [Rīga city return](https://arhivs.cvk.lv/lv/7-saeimas-velesanu-iecirkni-riga/) has no envelope column. The [overseas return](https://arhivs.cvk.lv/lv/7-saeimas-velesanu-iecirkni-arzemes/) gives 10,080 envelopes, without specifying validity; the 2011 briefing gives 10,602 voters abroad. Use `invalid_ballots` for the published invalid papers only. The remaining 3,803 participants are not classified here. Do not infer a `valid_envelopes` count or calculate the statutory threshold from these numbers. Under [section 8](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=03.10.1998#p8), each district elected a fixed number of members set before polling. The [CVK’s June 1998 report](https://www.vestnesis.lv/ta/id/48652) confirms the 28, 25, 18, 14 and 15 seats before polling, and compares them with 1995.

The 7th Saeima [first sat on 3 November 1998](https://www.saeima.lv/steno/1998/st0311.html); its term ends at the [8th Saeima's first sitting on 5 November 2002](https://www.saeima.lv/steno/2002_8/st0511.htm).

### Initial allocation for the 3 October 1998 election

The [CVK statistics](https://arhivs.cvk.lv/lv/7-saeimas-kandidatu-statistika/) count **1,081 people**. The [21 lists](https://arhivs.cvk.lv/lv/7-saeimas-kandidatu-saraksti/) link to detailed returns for [Rīga](https://arhivs.cvk.lv/lv/7-saeimas-kandidatu-balsis-rigas/), [Vidzeme](https://arhivs.cvk.lv/lv/7-saeimas-kandidatu-balsis-vidzemes/), [Latgale](https://arhivs.cvk.lv/lv/7-saeimas-kandidatu-balsis-latgales/), [Kurzeme](https://arhivs.cvk.lv/lv/7-saeimas-kandidatu-balsis-kurzemes/) and [Zemgale](https://arhivs.cvk.lv/lv/7-saeimas-kandidatu-balsis-zemgales/). We counted **1,958 constituency entries**, including 877 additional appearances. Under [sections 9–11](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=03.10.1998#p9) a party or association of parties could nominate the same candidate in multiple constituencies under one list name. Each candidate had to agree in writing. A district list could include at most as many candidates as seats. The tables give no set of constituencies for each candidate, so we record `district_candidates` and leave distinct candidate counts by list open.

On 29 December 2026 we checked all 105 combinations of list and constituency against the [CVK results](https://arhivs.cvk.lv/lv/7-saeimas-velesanu-rezultati/). The five district totals for list 20, Helsinki - 86, are 565, 569, 180, 444 and 330 votes. They agree with the detailed national figure of 2,088. The [overview](https://arhivs.cvk.lv/lv/7-saeimas-velesanas/) puts the last two digits of the list name in the votes column and displays 862088. The list index also truncates list 8. We used the full labels from the results.

[Decision No. 119](https://www.vestnesis.lv/ta/id/218319) identifies the six lists awarded seats. We could not independently check the 5% threshold because the number of valid envelopes remains unknown. Using those six lists and the [section 38](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=03.10.1998#p38) divisors of 1, 3, 5 and successive odd numbers up to the number of quotients allowed by each district list’s length reproduced all seat counts without a tie at the cutoff. The numbered columns give seats by ballot list.

| Constituency | Entries | Valid papers | 4 | 6 | 7 | 14 | 15 | 17 | Seats |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Rīga | 532 | 256,139 | 4 | 7 | 2 | 6 | 3 | 6 | 28 |
| Vidzeme | 480 | 259,395 | 6 | 1 | 2 | 7 | 4 | 5 | 25 |
| Latgale | 356 | 162,486 | 5 | 7 | 1 | 2 | 2 | 1 | 18 |
| Kurzeme | 285 | 134,239 | 3 | 0 | 1 | 5 | 2 | 3 | 14 |
| Zemgale | 305 | 143,322 | 3 | 1 | 2 | 4 | 3 | 2 | 15 |
| Total | 1,958 | 955,581 | 21 | 16 | 8 | 24 | 14 | 17 | 100 |

[CVK Decision No. 120 of 23 October](https://www.vestnesis.lv/ta/id/218320) and its [legal database copy](https://likumi.lv/ta/id/218320) agree on all 100 initial winners. Each entry matched exactly one result by constituency, list and full spelling. We reproduced all 1,958 [section 39](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=03.10.1998#p39) scores and ranks using list votes minus deletions plus positive marks, breaking ties in ascending `Nr` order. In each district list `Nr` runs from 1 to the full length without gaps. The first column gives the resulting rank.

Under [section 40](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=03.10.1998#p40), a candidate who won in several constituencies kept the seat with the highest score. The next candidate on the same list took the seat in each other constituency. Of the 100 winners, 58 ranked below the initial seat cutoff on their district list. Processing each list in descending score order while seats remained open, we found 94 skipped entries. Every skipped entry shared a spelling and list with a higher-scoring winner in another constituency. This checks consistency with the decision. It does not establish identity across returns. Section 41 governed subsequent vacancies.

## 8th Saeima, 2002

The [CVK overview](https://arhivs.cvk.lv/lv/8-saeimas-velesanas/) dates the election to **5 October 2002**. The [detailed turnout table](https://arhivs.cvk.lv/lv/8-saeimas-velesanu-aktivitate/) gives 1,398,156 eligible voters (including 32,315 abroad), 997,754 voters and **71.36%** turnout. That percentage matches the counts and the [CVK's 2011 briefing](https://www.vestnesis.lv/ta/id/236136). The overview instead prints 71.51% nationally and 25.44% abroad (the detailed table gives 23.18% abroad); the [2006 final notice](https://www.vestnesis.lv/ta/id/146624) retrospectively gives 71.9% for 2002.

The [CVK results](https://arhivs.cvk.lv/lv/8-saeimas-velesanu-rezultati/) show 995,085 valid envelopes and 990,249 valid papers, the sum of all 20 list vote totals. The five district totals reconcile to both national counts. [CVK Decision No. 2](https://www.vestnesis.lv/ta/id/63464) apportioned 28, 26, 17, 14 and 15 seats in Rīga, Vidzeme, Latgale, Kurzeme and Zemgale, matching the district results. The turnout table puts Latgale at 148,570 voters, fewer than its 158,044 valid envelopes. The Latgale and Zemgale turnout rows appear transposed; their electorates and voters are omitted rather than swapped. The [aggregate candidate statistics](https://arhivs.cvk.lv/lv/8-saeimas-kandidatu-statistika/) count 1,019 people nationally. District counts include candidates who stood in more than one district and do not sum to that national count.

The 8th Saeima [first sat on 5 November 2002](https://www.saeima.lv/steno/2002_8/st0511.htm); its term ends at the 9th Saeima's first sitting on 7 November 2006.

### Initial allocation for the 5 October 2002 election

The [CVK statistics](https://arhivs.cvk.lv/lv/8-saeimas-kandidatu-statistika/) distinguish **1,019 people** from **1,897 constituency entries**. Of these candidates 624 stood in one constituency, 156 in two, 92 in three, 50 in four and 97 in all five. Under [sections 9–11](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=05.10.2002#p9) a party or association of parties could nominate the same candidate in multiple constituencies under one list name. Each candidate had to agree in writing. District lists could have at most as many candidates as seats.

The [20 lists](https://arhivs.cvk.lv/lv/8-saeimas-kandidatu-saraksti/) link to returns for [Rīga](https://arhivs.cvk.lv/lv/8-saeimas-kandidatu-balsis-rigas/), [Vidzeme](https://arhivs.cvk.lv/lv/8-saeimas-kandidatu-balsis-vidzemes/), [Latgale](https://arhivs.cvk.lv/lv/8-saeimas-kandidatu-balsis-latgales/), [Kurzeme](https://arhivs.cvk.lv/lv/8-saeimas-kandidatu-balsis-kurzemes/) and [Zemgale](https://arhivs.cvk.lv/lv/8-saeimas-kandidatu-balsis-zemgales/). We grouped each list’s entries by the set of constituencies in `Kur kandidēja`. Each set had the same count in every constituency it included. Counting that group once gives the list’s contribution to the national `candidates` total without matching names. The `district_candidates` fields count every entry. Original positions in `Num. sarakstā` run from 1 to the full length of each district list.

On 29 December 2026 we checked all 100 combinations of list and constituency against the [district results](https://arhivs.cvk.lv/lv/8-saeimas-velesanu-rezultati/), [national totals](https://arhivs.cvk.lv/lv/8-saeimas-balsis-un-vietas/) and [overview](https://arhivs.cvk.lv/lv/8-saeimas-velesanas/). Six lists reached 5% of the 995,085 valid envelopes nationwide. Dividing their votes in each constituency by 1, 3, 5 and successive odd numbers under [section 38](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=05.10.2002#p38) reproduced every seat count without a tie at the cutoff. The numbered columns give seats by ballot list.

| Constituency | Entries | Valid papers | 1 | 2 | 7 | 8 | 9 | 20 | Seats |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Rīga | 519 | 284,626 | 2 | 10 | 8 | 4 | 2 | 2 | 28 |
| Vidzeme | 484 | 265,240 | 2 | 3 | 8 | 6 | 3 | 4 | 26 |
| Latgale | 328 | 156,835 | 1 | 9 | 2 | 2 | 1 | 2 | 17 |
| Kurzeme | 272 | 136,089 | 1 | 1 | 4 | 4 | 2 | 2 | 14 |
| Zemgale | 294 | 147,459 | 1 | 2 | 4 | 4 | 2 | 2 | 15 |
| Total | 1,897 | 990,249 | 7 | 25 | 26 | 20 | 10 | 12 | 100 |

We reproduced all 1,897 [section 39](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=05.10.2002#p39) scores and ranks using list votes minus deletions plus positive marks, breaking ties in original list order. Under [section 40](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=05.10.2002#p40), a candidate winning in several constituencies kept the seat with the highest score. We checked each list in descending score order, filling seats where vacancies remained and verifying repeated winners by list, spelling, constituency set and explicit election markers. All 100 assignments agreed. In 53 cases a winner ranked below the district list’s original seat cutoff because higher-ranked candidates won elsewhere. These are initial seats. Section 41 governed subsequent vacancies.

[CVK Decision No. 45 of 22 October](https://www.vestnesis.lv/ta/id/67573) and the [legal database copy](https://likumi.lv/ta/id/67573) agree on all 100 winners. They restart numbering in each constituency. The separate candidate returns match 98 spellings exactly. Two entries each differ by one diacritic and have a unique corresponding winner on the same list in the same constituency. Keep the two spelling differences open for any identity review.

## 9th Saeima, 2006

The [final CVK notice](https://www.vestnesis.lv/ta/id/146624) records **7 October 2006**, 1,490,636 eligible voters on polling day, 908,979 voters (**60.98%**), 907,460 valid envelopes and 901,665 valid papers. The [CVK overview](https://arhivs.cvk.lv/lv/9-saeimas-velesanas/) confirms 1,024 registered candidates on 19 lists; the [aggregate candidate statistics](https://arhivs.cvk.lv/lv/9-saeimas-kandidatu-statistika/) give district counts that include repeat candidacies. The [district results](https://arhivs.cvk.lv/lv/9-saeimas-velesanu-rezultati/) sum to the national paper and envelope totals. [CVK Decision No. 7](https://likumi.lv/ta/id/137698) apportioned 29, 26, 16, 14 and 15 seats in the same district order, matching the final results.

The [CVK turnout table](https://arhivs.cvk.lv/lv/9-saeimas-velesanu-aktivitate/) covers only the 953 domestic polling stations (901,173 voters), not the additional 53 stations abroad. Its 62.23% domestic turnout uses the 7 June electorate, not the polling-day electorate; the CVK overview gives 61.88% domestically. The four non-Rīga districts' voter counts are recorded; Rīga's domestic count is not the full constituency total. District polling-day electorates and Rīga's full voter count are omitted.

The 9th Saeima [first sat on 7 November 2006](https://www.saeima.lv/lv/sasaukumi/9-saeima/stenogrammas/latvijas-republikas-9-saeimas-rudens-sesijas-pirma-sede-2006-gada-7-novembri/); its term ends at the [10th Saeima's first sitting on 2 November 2010](https://www.saeima.lv/lv/sasaukumi/10-saeima/stenogrammas/latvijas-republikas-10-saeimas-rudens-sesijas-pirma-sede-2010-gada-2-novembri/).

### Initial allocation for the 7 October 2006 election

The [CVK statistics](https://arhivs.cvk.lv/lv/9-saeimas-kandidatu-statistika/) distinguish **1,024 people** from **1,954 constituency entries**. Of these candidates 604 stood in one constituency, 168 in two, 86 in three, 74 in four and 92 in all five. Under [sections 9–11](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=07.10.2006#p9) a party or association of parties could nominate the same candidate in multiple constituencies under one list name. Each candidate had to agree in writing. District lists could have up to three more candidates than seats.

The [19 lists](https://arhivs.cvk.lv/lv/9-saeimas-kandidatu-saraksti/) link to returns for [Rīga](https://arhivs.cvk.lv/lv/9-saeimas-kandidatu-balsis-rigas/), [Vidzeme](https://arhivs.cvk.lv/lv/9-saeimas-kandidatu-balsis-vidzemes/), [Latgale](https://arhivs.cvk.lv/lv/9-saeimas-kandidatu-balsis-latgales/), [Kurzeme](https://arhivs.cvk.lv/lv/9-saeimas-kandidatu-balsis-kurzemes/) and [Zemgale](https://arhivs.cvk.lv/lv/9-saeimas-kandidatu-balsis-zemgales/). We grouped each list’s entries by the set of constituencies in `Kur kandidēja`. Each set had the same count in every constituency it included. Counting that group once gives the list’s contribution to the national `candidates` total without matching names. The `district_candidates` fields count every entry. Original positions in `Num. sarakstā` run from 1 to the full length of each district list.

On 29 December 2026 we checked all 95 combinations of list and constituency against the [district results](https://arhivs.cvk.lv/lv/9-saeimas-velesanu-rezultati/), [final notice](https://www.vestnesis.lv/ta/id/146624) and [overview](https://arhivs.cvk.lv/lv/9-saeimas-velesanas/). Seven lists reached 5% of the 907,460 valid envelopes nationwide. Dividing their votes in each constituency by 1, 3, 5 and successive odd numbers under [section 38](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=07.10.2006#p38) reproduced every seat count without a tie at the cutoff. The numbered columns give seats by ballot list.

| Constituency | Entries | Valid papers | 2 | 5 | 7 | 9 | 14 | 15 | 19 | Seats |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Rīga | 535 | 272,958 | 8 | 3 | 3 | 3 | 4 | 5 | 3 | 29 |
| Vidzeme | 487 | 246,403 | 2 | 1 | 5 | 2 | 8 | 6 | 2 | 26 |
| Latgale | 326 | 132,524 | 5 | 1 | 2 | 3 | 3 | 1 | 1 | 16 |
| Kurzeme | 295 | 119,762 | 1 | 0 | 4 | 1 | 4 | 3 | 1 | 14 |
| Zemgale | 311 | 130,018 | 1 | 1 | 4 | 1 | 4 | 3 | 1 | 15 |
| Total | 1,954 | 901,665 | 17 | 6 | 18 | 10 | 23 | 18 | 8 | 100 |

We reproduced all 1,954 [section 39](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=07.10.2006#p39) scores and ranks using list votes minus deletions plus positive marks, breaking ties in original list order. Under [section 40](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=07.10.2006#p40), a candidate winning in several constituencies kept the seat with the highest score. We checked each list in descending score order, filling seats where vacancies remained and verifying repeated winners by list, spelling, constituency set and explicit election markers. All 100 assignments agreed. In 49 cases a winner ranked below the district list’s original seat cutoff because higher-ranked candidates won elsewhere. These are initial seats. Section 41 governed subsequent vacancies.

[CVK Decision No. 53 of 25 October](https://www.vestnesis.lv/ta/id/146657) and the [legal database copy](https://likumi.lv/ta/id/146657) agree on all 100 winners. The separate candidate returns match each entry by list, constituency and full spelling. Two winners on different lists share the same spelling. Keep those entries separate. The decision numbers winners from 1 to 100.

## 10th Saeima, 2010

The [CVK annual report](https://arhivs.cvk.lv/faili/gada-apkopojumi/cvk-publiskais-gada-parskats-2010.pdf#page=5) gives **2 October 2010**, 1,532,319 eligible voters (including 42,724 abroad), 967,162 voters (63.12%), 965,538 valid envelopes and 944,841 valid papers. It records 1,234 registered candidates on 13 lists, as does the CVK's [2011 election briefing](https://www.vestnesis.lv/ta/id/236136). The [pre-election order](https://likumi.lv/ta/id/211421) and [final seat decision](https://likumi.lv/ta/id/219791) agree on 29, 27, 16, 13 and 15 seats in Rīga, Vidzeme, Latgale, Kurzeme and Zemgale, respectively. The [district results](https://arhivs.cvk.lv/lv/10-saeimas-velesanu-rezultati/) verify valid papers; district electorates, voters and valid envelopes were not verified and are omitted.

The 10th Saeima [first sat on 2 November 2010](https://www.saeima.lv/lv/sasaukumi/10-saeima/stenogrammas/latvijas-republikas-10-saeimas-rudens-sesijas-pirma-sede-2010-gada-2-novembri/). After the July 2011 dissolution referendum, [Constitution article 49](https://likumi.lv/ta/en/en/id/57980-latvijas-republikas-satversme) kept members' mandates in force until the next Saeima convened on 17 October. The [Saeima annual report](https://www.saeima.lv/files/PP/Saeimasgadaparskats2011.pdf#page=5) gives 16 October as the last day; the term data use the successor's first sitting as the boundary, as for 2018.

### Initial allocation for the 2 October 2010 election

On 29 December 2026 we checked the [CVK constituency results](https://arhivs.cvk.lv/lv/10-saeimas-velesanu-rezultati/) against the [national vote totals](https://arhivs.cvk.lv/lv/10-saeimas-velesanas/). Votes on the 13 lists sum to 944,841 valid papers. Five lists reached 5% of the 965,538 valid envelopes nationally. Applying the [section 38 divisors](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=02.10.2010#p38) of 1, 3, 5 and so on to constituency votes reproduced all 65 seat counts. The numbered columns identify the winning lists by ballot number in [CVK Decision No. 68](https://likumi.lv/ta/id/219791).

| Constituency | Candidates | 2 | 4 | 6 | 8 | 12 | Elected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Rīga | 375 | 9 | 13 | 3 | 2 | 2 | 29 |
| Vidzeme | 297 | 12 | 4 | 6 | 2 | 3 | 27 |
| Latgale | 207 | 2 | 8 | 3 | 2 | 1 | 16 |
| Kurzeme | 164 | 4 | 2 | 5 | 1 | 1 | 13 |
| Zemgale | 191 | 6 | 2 | 5 | 1 | 1 | 15 |
| **Total** | **1,234** | **33** | **29** | **22** | **8** | **8** | **100** |

The five denominators in the [CVK candidate statistics](https://arhivs.cvk.lv/lv/10-saeimas-kandidatu-statistika/) add up to the annual report’s 1,234 registered candidates. The [13 list counts](https://arhivs.cvk.lv/lv/10-saeimas-kandidatu-saraksti/) and the detailed candidate returns both total 1,235. The difference is in [Kurzeme](https://arhivs.cvk.lv/lv/10-saeimas-kandidatu-balsis-kurzemes/), with 165 result rows against 164 in the statistics. The counts agree in [Rīga](https://arhivs.cvk.lv/lv/10-saeimas-kandidatu-balsis-rigas/) (375), [Vidzeme](https://arhivs.cvk.lv/lv/10-saeimas-kandidatu-balsis-vidzemes/) (297), [Latgale](https://arhivs.cvk.lv/lv/10-saeimas-kandidatu-balsis-latgales/) (207) and [Zemgale](https://arhivs.cvk.lv/lv/10-saeimas-kandidatu-balsis-zemgales/) (191).

[CVK Decision No. 52 of 8 September](https://www.vestnesis.lv/ta/id/217505) removed one candidate from list 13 in Kurzeme. The [original list](https://www.vestnesis.lv/ta/id/217476) and the results agree on all 83 positions and spellings nationwide. Exactly one entry matches the decision in that constituency and list. Excluding position 9 on list 13 in Kurzeme from registration counts gives 12 in Kurzeme on list 13, 82 on that list nationwide and 1,234 across all 13 lists. All five district counts now agree with the registration statistics. Preserve the published positions in the results. List 13 won no seats. The sources do not explain why the result remains in the archive.

Under [sections 9–11](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=02.10.2010#p9), parties and associations of parties could submit lists. Each candidate had to agree in writing to stand on a single list in one constituency. [Decision No. 69](https://www.vestnesis.lv/ta/id/219792) and the [CVK elected returns](https://arhivs.cvk.lv/lv/10-saeima-ieveletie-deputati/) agree on all 100 winners by list, constituency and full spelling. The 100 entries have 99 distinct full names. One list contains the same spelling in two different constituencies. Keep these entries separate.

Both elected tables number winners from 1 to the seat count on each winning list. For original positions use `Numurs sarakstā` in the detailed candidate returns. Within each of the 65 district lists those numbers run from 1 to the number of entries without gaps. On 29 December 2026 we reproduced all 1,235 scores using district list votes minus deletions plus positive marks under [section 39](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=02.10.2010#p39). In 17 tables some tied entries appear out of original list order. No tie crossed a seat cutoff. Ranking by score and breaking ties in original list order reproduced all 100 election markers.

The official gazette published the numbered lists from 24 August to 9 September 2010 ([1](https://www.vestnesis.lv/ta/id/215545), [2](https://www.vestnesis.lv/ta/id/215643), [3](https://www.vestnesis.lv/ta/id/215709), [4](https://www.vestnesis.lv/ta/id/215780), [5](https://www.vestnesis.lv/ta/id/215905), [6](https://www.vestnesis.lv/ta/id/215985), [7](https://www.vestnesis.lv/ta/id/216067), [8](https://www.vestnesis.lv/ta/id/216107), [9–10](https://www.vestnesis.lv/ta/id/217308), [11–12](https://www.vestnesis.lv/ta/id/217407), [13](https://www.vestnesis.lv/ta/id/217476)). We matched all 1,235 original positions to the detailed results by list and constituency. Of the 1,232 exact spelling matches, 100 were winners. Three other entries differ in spelling and need review. The [list 2 ballot](https://www.vestnesis.lv/ta/id/215643) and the detailed results agree on a hyphen that the elected table and Decision No. 69 surround with spaces. Preserve the ballot spelling. For 66 winners, the original position differs from the rank calculated under section 39.

## 11th Saeima, 2011

The early election was held on **17 September 2011**. The [CVK annual report](https://arhivs.cvk.lv/faili/gada-apkopojumi/cvk-publiskais-gada-parskats-2011.pdf#page=8) records 1,543,785 eligible on polling day (1,491,810 in Latvia and 51,975 abroad), 917,713 voters (59.45%), 916,469 valid envelopes, 908,214 valid papers and 1,092 registered candidates. The [CVK results archive](https://arhivs.cvk.lv/lv/11-saeimas-velesanu-rezultati/) sums to the same voters, envelopes and papers across the five districts. The [CVK gazette notice](https://www.vestnesis.lv/ta/id/237313) instead gives 917,714 voters and 59.49%; the [CVK briefing](https://www.vestnesis.lv/ta/id/236136) identifies 1,542,700 as the **26 July** register, not the polling-day electorate. A later [municipal referendum briefing](https://www.jelgavasnovads.lv/lv/media/1265/download?attachment=) cites 1,543,786; the CVK annual report's electorate is used. The annual report also gives 8,256 ballot-box envelopes without a valid paper; the valid-envelope and valid-paper totals differ by 8,255. No category breakdown or `invalid_ballots` count is inferred.

The [pre-election order](https://likumi.lv/ta/id/233680) and [final seat decision](https://likumi.lv/ta/id/237205) agree on 30, 27, 15, 13 and 15 seats in the same district order. The July district registers used to allocate seats are not polling-day electorates, so district turnout denominators are omitted. The [first-sitting transcript](https://www.saeima.lv/lv/sasaukumi/11-saeima/stenogrammas/latvijas-republikas-11-saeimas-rudens-sesijas-pirma-sede-2011-gada-17-oktobri/) confirms **17 October 2011**, not 17 November as the Saeima annual report's overview says. The term ends at the next first sitting on 4 November 2014.

### Initial allocation for the 17 September 2011 election

On 29 December 2026 we counted the numbered entries under each constituency heading in the [13 lists published on 5 September](https://www.vestnesis.lv/laidiens/2011/09/05/nr/139). Within each of the 63 published constituency lists the positions run from one to the number of candidates without gaps. They reconcile to the [CVK list counts](https://arhivs.cvk.lv/lv/11-saeimas-kandidatu-saraksti/), the five constituency totals and 1,092 candidates nationally. For the constituency totals, use the denominators in the [CVK candidate statistics](https://arhivs.cvk.lv/lv/11-saeimas-kandidatu-statistika/) for the districts where candidates stood. The separate residence table groups candidates differently. [Sections 9–11 of the election law](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=17.09.2011#p9) allowed parties and associations of parties to submit lists. Each candidate had to agree in writing to stand on a single list in one constituency.

The [CVK results](https://arhivs.cvk.lv/lv/11-saeimas-velesanu-rezultati/) account for all 908,214 valid papers. List 13 stood only in Rīga, Kurzeme and Zemgale. Its blank vote cells in Vidzeme and Latgale correspond to dashes in the [gazette results](https://www.vestnesis.lv/ta/id/237313). Both districts therefore have zero candidates, votes and seats for that list.

Five lists reached 5% of the 916,469 valid envelopes nationally. Applying the [section 38 divisors](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=17.09.2011#p38) of 1, 3, 5 and so on to constituency votes reproduced all 65 seat counts. The [CVK overview](https://arhivs.cvk.lv/lv/11-saeimas-velesanas/) sorts its national vote table by votes. The columns below use the ballot numbers in [Decision No. 84](https://likumi.lv/ta/id/237205).

| Constituency | Candidates | 1 | 3 | 6 | 8 | 11 | Elected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Rīga | 331 | 6 | 5 | 13 | 4 | 2 | 30 |
| Vidzeme | 259 | 7 | 7 | 5 | 5 | 3 | 27 |
| Latgale | 171 | 2 | 2 | 8 | 1 | 2 | 15 |
| Kurzeme | 165 | 2 | 4 | 2 | 2 | 3 | 13 |
| Zemgale | 166 | 3 | 4 | 3 | 2 | 3 | 15 |
| **Total** | **1,092** | **20** | **22** | **31** | **14** | **13** | **100** |

We compared [Decision No. 85 of 4 October](https://www.vestnesis.lv/ta/id/237206) with the [CVK elected returns](https://arhivs.cvk.lv/lv/11-saeima-ieveletie-deputati/). All 100 initial winners agree by constituency, list and exact full spelling. The elected returns give a running number for the winners. For original ballot positions use the published lists or `Numurs sarakstā` in the detailed candidate results.

On 29 December 2026 we checked all 63 district lists in [Rīga](https://arhivs.cvk.lv/lv/11-saeimas-kandidatu-balsis-rigas/), [Vidzeme](https://arhivs.cvk.lv/lv/11-saeimas-kandidatu-balsis-vidzemes/), [Latgale](https://arhivs.cvk.lv/lv/11-saeimas-kandidatu-balsis-latgales/), [Kurzeme](https://arhivs.cvk.lv/lv/11-saeimas-kandidatu-balsis-kurzemes/) and [Zemgale](https://arhivs.cvk.lv/lv/11-saeimas-kandidatu-balsis-zemgales/). Every count matched the published lists. District list votes minus deletions plus positive marks reproduced all 1,092 scores. Applying [section 39](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=17.09.2011#p39) in descending score order with ties broken by original list position reproduced every one of the 100 election markers. The only tie at a seat cutoff was on list 3 in Kurzeme. The earlier ballot position won the seat.

Matching the published lists to the results by list, constituency and original position gave 1,089 exact spelling matches among 1,092 entries. All 100 winners matched. In the other three cases the sources differ by a space versus a hyphen. Keep those entries for separate review. For 60 winners the original position differs from the final rank.

## 12th Saeima, 2014

The [CVK turnout archive](https://arhivs.cvk.lv/lv/12-saeimas-velesanu-aktivitate/) and [results archive](https://arhivs.cvk.lv/lv/12-saeimas-velesanu-rezultati/) give **4 October 2014**, 1,552,235 eligible voters, 913,491 voters (58.85%), 912,553 valid envelopes and 906,538 valid papers. The [CVK fact sheet](https://lvportals.lv/dienaskartiba/265682-12-saeimas-velesanas-faktu-lapa-2014) gives 1,156 registered candidates on 13 lists. All five district totals and all 13 district-by-list vote sums in the [CVK results XML](https://data.gov.lv/dati/dataset/2014-gada-12-saeimas-velesanu-rezultati-un-veletaju-aktivitate) agree with the national results. The [pre-election order](https://likumi.lv/ta/id/266854) and [final decision](https://www.vestnesis.lv/op/2014/211.14) agree on 32, 26, 15, 13 and 14 seats in the same order. The June seat-allocation registers are not the October turnout denominators. District keys for all three years follow CVK result order; the 2014 XML's `RegID` values are offset by one.

The 12th Saeima [first sat on 4 November 2014](https://www.saeima.lv/lv/sasaukumi/12-saeima/stenogrammas/latvijas-republikas-12-saeimas-rudens-sesijas-pirma-sede-2014-gada-4-novembri/), and its term ends at the 13th Saeima's first sitting on 6 November 2018.

### Initial allocation for the 4 October 2014 election

On 29 December 2026 we checked the [CVK results XML](https://data.gov.lv/dati/dataset/2014-gada-12-saeimas-velesanu-rezultati-un-veletaju-aktivitate) (CC0) against the [national returns](https://arhivs.cvk.lv/lv/12-saeimas-velesanu-rezultati/). The [CVK fact sheet](https://lvportals.lv/dienaskartiba/265682-12-saeimas-velesanas-faktu-lapa-2014) reports 1,156 candidates. All 1,156 entries in the XML ballot table have a distinct `KandID` and exactly one corresponding constituency result. [Sections 9–11 of the election law](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=04.10.2014#p9) allowed parties and associations of parties to submit lists. Each candidate had to agree in writing to stand on a single list in one constituency. A list could include up to three more candidates than its constituency had seats.

The 13 lists account for 906,538 valid papers. Six lists reached 5% of the 912,553 valid envelopes nationally. Applying the [section 38 divisors](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=04.10.2014#p38) of 1, 3, 5 and so on to constituency votes reproduced all 65 allocations. The numbered columns identify the winning lists by ballot number (`Loze`).

| Constituency | Candidates | 4 | 7 | 8 | 11 | 12 | 13 | Elected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Rīga | 365 | 7 | 5 | 3 | 12 | 3 | 2 | 32 |
| Vidzeme | 292 | 7 | 6 | 2 | 3 | 6 | 2 | 26 |
| Latgale | 176 | 3 | 1 | 1 | 6 | 3 | 1 | 15 |
| Kurzeme | 152 | 3 | 2 | 1 | 1 | 5 | 1 | 13 |
| Zemgale | 171 | 3 | 3 | 1 | 2 | 4 | 1 | 14 |
| **Total** | **1,156** | **23** | **17** | **8** | **24** | **21** | **7** | **100** |

The XML uses `NrSar` twice. In `PamatTabulas/Kandidati` it gives the original position, from 1 to the candidate count on each constituency list. In `PartijasRegionos/PartReg/Kandidati` it gives the final rank. Under [section 39](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=04.10.2014#p39), the constituency list vote total plus `Plusi` minus `Svitrojumi` gives a score (`Punkti`) for ranking candidates. It cannot serve as a personal vote count. We reproduced all 1,156 ranks, breaking ties by original position. No tie crossed a seat boundary. Final rank differed from original position for 982 candidates, including 60 winners.

Every constituency result has `Statuss` set to `Nav info`. We checked the winning ranks against [CVK Decision No. 116 of 22 October](https://www.vestnesis.lv/op/2014/211.14) and the [CVK elected returns](https://arhivs.cvk.lv/lv/12-saeima-ieveletie-deputati/). Both confirm all 100 winners by constituency, list and full spelling. The elected returns also confirm both name fields. The winners have only 17 distinct original positions and 45 distinct pairs of constituency and position. Adding the list distinguishes all 100. The remaining 1,056 candidacies were unsuccessful in the initial allocation.

## 13th Saeima, 2018

The [CVK overview](https://arhivs.cvk.lv/lv/13-saeimas-velesanas/) reports 1,461 registered candidates on 16 lists. The [results archive](https://arhivs.cvk.lv/lv/13-saeimas-velesanu-rezultati/) gives turnout to three decimal places (54.558%). Each list's five district vote counts sum to its national total. The district results also match the [pre-election seat allocation](https://www.vestnesis.lv/op/2018/117.10). The June register used to allocate seats counted 1,548,100 electors; the October turnout denominator was 1,548,673.

### Initial allocation for the 6 October 2018 election

On 29 December 2026 we checked the [16 ballot lists](https://arhivs.cvk.lv/lv/13-saeimas-kandidatu-saraksti/) against the CVK’s [open data](https://data.gov.lv/dati/dataset/13-saeimas-velesanas) (CC0). The [registered total](https://arhivs.cvk.lv/lv/13-saeimas-velesanas/), the sum of the list counts and the number of distinct candidate result IDs all equal **1,461**. [Sections 9–11 of the election law](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=06.10.2018#p9) allowed parties and associations of parties to submit lists. Each candidate had to agree in writing to stand on a single list in one constituency. Each list could have up to three more candidates than its constituency had seats.

The [constituency returns](https://arhivs.cvk.lv/lv/13-saeimas-velesanu-rezultati/) account for all 839,000 valid papers. Seven lists reached 5% of the 843,920 valid envelopes nationally. Applying the [section 38 divisors](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=06.10.2018#p38) of 1, 3, 5 and so on to constituency votes reproduced all 80 seat counts. The numbered columns identify the winning ballot lists.

| Constituency | Candidates | 2 | 4 | 9 | 10 | 13 | 15 | 16 | Elected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Rīga | 500 | 5 | 4 | 11 | 5 | 3 | 5 | 2 | 35 |
| Vidzeme | 350 | 5 | 4 | 3 | 4 | 2 | 4 | 3 | 25 |
| Latgale | 217 | 2 | 1 | 6 | 1 | 1 | 1 | 2 | 14 |
| Kurzeme | 182 | 2 | 2 | 1 | 1 | 1 | 3 | 2 | 12 |
| Zemgale | 212 | 2 | 2 | 2 | 2 | 1 | 3 | 2 | 14 |
| **Total** | **1,461** | **16** | **13** | **23** | **13** | **8** | **16** | **11** | **100** |

In each of the 16 `candidate-list-results-nr-*.json` files, count each candidate once. `Region.Code` matches the district key. In `LocationResults` the constituency entry (`Location.Type` 1) and the national entry (type 0) give identical marks and scores for that candidate. The [section 39](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=06.10.2018#p39) score (`Points.Count`) equals constituency list votes plus `PlusCount.Count` minus `MinusCount.Count` for all 1,461 entries. This score determines rank and cannot serve as a personal vote count. We broke ties by original position (`Number`). No tie crossed a seat boundary.

The 100 highest qualifying entries within their constituency lists matched [`electedCandidates.json`](https://data.gov.lv/dati/dataset/cb8d1838-4edc-465c-865c-0f6574f74029/resource/5c7e6b4a-b732-468d-8237-5461a8ef9bf8/download/electedcandidates.json) by result ID, constituency, list, original position and both name fields. The [CVK elected returns](https://arhivs.cvk.lv/lv/13-saeima-ieveletie-deputati/) confirm the constituency, list and exact full spelling for all 100. Original positions run from 1 to the candidate count on each constituency list. The winners have only 16 distinct positions and 40 distinct pairs of constituency and position. Adding the list distinguishes all 100. For 54 winners the final rank differs from the original position. The other 1,361 candidacies were unsuccessful in the initial allocation.

## 14th Saeima, 2022

The CVK [overview](https://arhivs.cvk.lv/lv/14-saeimas-velesanas/) gives the polling day and national turnout. The [results archive](https://arhivs.cvk.lv/lv/14-saeimas-velesanu-rezultati/) gives the five district rolls, participation, valid envelopes and valid papers. Each of the 19 list vote totals matches the sum across the five districts, which elected 36, 26, 13, 12 and 13 MPs respectively. The [CVK comparison](https://www.cvk.lv/jaunums/izlozeti-15-saeimas-velesanam-registreto-deputatu-kandidatu-sarakstu-kartas-numuri) confirms 1,829 candidates. [Decision No. 17 of 2 June](https://likumi.lv/ta/id/332998) confirms the same seat allocations **before** voting. Its May register counts are not the October turnout denominators. District keys follow the order in the CVK results, not polling station IDs. As in 2026, do not interpret the gap between voters and valid ballot papers as a count of physical invalid papers.

### Initial allocation for the 1 October 2022 election

[Constitution articles 5–6](https://likumi.lv/ta/id/57980-latvijas-republikas-satversme?version_date=01.10.2022#p5) provide for 100 members elected directly by proportional representation. Under the [election law in force](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=01.10.2022#p10), section 10(3) limited each candidate to one list in one constituency. Section 11, point 1 required each candidate's signed agreement to stand.

On 2026-12-29 we compared the CVK's [elected returns](https://arhivs.cvk.lv/lv/14-saeima-ieveletie-deputati/) with its [open data](https://data.gov.lv/dati/dataset/14-saeimas-velesanas-sv2022) (CC0). The columns below use ballot list numbers. Seven lists reached 5% of the 914,022 valid envelopes nationally. Applying the [section 38 divisors](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=01.10.2022#p38) of 1, 3, 5 and so on to constituency list votes reproduced all 95 district-by-list allocations, including zero seats for the other 12 lists.

The [19 ballot lists](https://arhivs.cvk.lv/lv/14-saeimas-kandidatu-saraksti/) appear in ballot number order. [Section 9](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=01.10.2022#p9) allowed a party or an association of parties to submit a list. We use `party_or_association` and the election-time label because we have not verified registration IDs. The [CVK list file](https://data.gov.lv/dati/dataset/b89db791-7f89-4969-87ac-0700b2f541a0/resource/186c246d-3adc-4c88-86a3-2eabf979f41a/download/candidatelists.json) gives the eligible candidate count in each constituency. All 95 counts match the detailed returns. The list votes sum to 903,639 valid papers.

| Constituency | Candidates | 1 | 3 | 8 | 11 | 12 | 15 | 18 | Elected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Rīga | 649 | 11 | 3 | 5 | 4 | 4 | 5 | 4 | 36 |
| Vidzeme | 440 | 8 | 4 | 1 | 4 | 2 | 2 | 5 | 26 |
| Latgale | 264 | 2 | 3 | 4 | 1 | 1 | 1 | 1 | 13 |
| Kurzeme | 229 | 2 | 3 | 0 | 2 | 1 | 1 | 3 | 12 |
| Zemgale | 247 | 3 | 3 | 1 | 2 | 1 | 1 | 2 | 13 |
| **Total** | **1,829** | **26** | **16** | **11** | **13** | **9** | **10** | **15** | **100** |

Count the national summary in each of the 19 `candidate-list-results-nr-*.json` files once. Excluding three rows marked `IsStrikedOut` leaves 1,829 distinct result IDs. Within each constituency and list, we reproduced every `PlaceNumber` by ranking the list vote total plus `PlusCount.Count` minus `MinusCount.Count`, highest first, breaking ties by ascending `Number`. Keep this [section 39](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=01.10.2022#p39) score separate from personal votes. No tie crossed a seat boundary.

All 100 rows with `IsElected` set to true matched [`electedcandidates.json`](https://data.gov.lv/dati/dataset/b89db791-7f89-4969-87ac-0700b2f541a0/resource/0cdfc497-baa6-425d-adb1-104e77cf9188/download/electedcandidates.json) by `Id`, constituency, list number, `Number`, rank, marks and score. We also checked each winner's full spelling against the district list and the elected returns. The 100 winners have just 19 distinct ballot numbers and 40 distinct pairs of constituency and number. Adding the ballot list distinguishes all 100. Preserve the original `Number` even where an exclusion left a gap. The three gaps are on list 9 in Latgale and Kurzeme and list 17 in Rīga.

The 1,729 remaining results were unsuccessful in the initial allocation. The result files have no separate substitute field. [Sections 41–42](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=01.10.2022#p41) govern later replacements. The checks above establish identity only for the 2022 contest.

## 15th Saeima, 2026

The latest completed and confirmed national Saeima election as of 21 December 2026 was held on **3 October 2026**. The Central Election Commission (CVK) [approved the final results on 16 October](https://www.cvk.lv/jaunums/cvk-apstiprina-15-saeimas-velesanu-rezultatus); [decision No. 83](https://www.vestnesis.lv/op/2026/201.5) was published in the official gazette on 19 October. The 15th Saeima [first sat on 3 November](https://www.saeima.lv/lv/sasaukumi/15-saeima/stenogrammas/latvijas-republikas-15-saeimas-rudens-sesijas-pirma-sede-2026-gada-3-novembri/), so `lv:parliament:15` identifies the resulting term, not the polling date. Under [Constitution articles 10–13](https://likumi.lv/ta/en/en/id/57980-latvijas-republikas-satversme), the regular term is four years, elections are on the first Saturday in October, and the new Saeima first sits on the first Tuesday in November. Dissolution has separate timing rules.

## National totals

- **Turnout:** The [final CVK results](https://www.cvk.lv/saeima-2026-rezultati) give 1,557,615 eligible voters, including those registered abroad (`all_registered`), and 806,648 who voted. Their ratio rounds to **51.79%**, as in the CVK approval notice; the results snapshot shows 51.78%.
- **Ballots:** `valid_ballots` counts the 793,846 valid ballot papers, equal to the sum of all 14 list totals. `valid_envelopes` records the separately reported 804,490. We omit `invalid_ballots` because voters without a valid paper are not a count of physical invalid papers: 2,158 is the gap between voters and valid envelopes, and 10,644 is the gap between the 804,490 valid envelopes and valid papers. These gaps sum to 12,802. The approval notice's three categories for valid envelopes without a valid paper sum to 10,645, one more than the national totals imply; no category breakdown is recorded. Under [Saeima Election Law sections 31–38](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums), the national 5% threshold uses **valid envelopes**, not valid papers.
- **Constituencies and seats:** The five electoral constituencies are not polling stations. Voters abroad are assigned to Rīga under section 8. The [pre-election CVK notice](https://www.cvk.lv/jaunums/3-oktobri-latvija-un-arvalstis-notiks-15-saeimas-velesanas) gives the allocation (38, 26, 12, 11, 13). Both the five constituency totals and the national list allocations sum to 100. District keys in 2026 are CVK result IDs, not the table positions used for 2018 and 2022.
- **Candidacies:** The final CVK snapshot's district-by-list `candidateCount` metadata sum to 1,428 (522 + 347 + 180 + 172 + 207). This is not the 1,434 reported in the [July submission notice](https://www.cvk.lv/jaunums/noslegusies-kandidatu-sarakstu-iesniegsana-15-saeimas-velesanam).

## Initial allocation for the 3 October 2026 election

On 29 December 2026 we checked the [final CVK snapshot](https://www.cvk.lv/saeima-2026-rezultati) (sequence 1072, dated 16 October) against the [archived returns](https://arhivs.cvk.lv/lv/15-saeimas-velesanu-rezultati/) and the [14 ballot lists](https://arhivs.cvk.lv/lv/15-saeimas-kandidatu-saraksti/). The 70 constituency and list combinations account for 793,846 valid papers and 1,428 candidates. [Sections 9–11 of the election law](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=03.10.2026#p9) allowed parties and associations of parties to submit lists. Each candidate had to agree in writing to stand on a single list in one constituency. A list could include up to five more candidates than the constituency had seats.

Six lists reached 5% of the 804,490 valid envelopes nationally. Applying the [section 38 divisors](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=03.10.2026#p38) of 1, 3, 5 and so on to constituency votes reproduced the [approved allocations](https://www.cvk.lv/jaunums/cvk-apstiprina-15-saeimas-velesanu-rezultatus). The numbered columns identify the winning ballot lists.

| Constituency | Candidates | 1 | 5 | 7 | 8 | 9 | 14 | Elected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Rīga | 522 | 7 | 3 | 13 | 6 | 3 | 6 | 38 |
| Vidzeme | 347 | 3 | 3 | 13 | 3 | 2 | 2 | 26 |
| Latgale | 180 | 3 | 1 | 3 | 5 | 0 | 0 | 12 |
| Kurzeme | 172 | 1 | 1 | 6 | 1 | 1 | 1 | 11 |
| Zemgale | 207 | 1 | 2 | 6 | 2 | 1 | 1 | 13 |
| **Total** | **1,428** | **15** | **10** | **41** | **17** | **7** | **10** | **100** |

The original position (*Kārtas nr.sarakstā*) runs from 1 to the candidate count on each constituency list. Under [section 39](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=03.10.2026#p39), the constituency list vote total plus *par* marks minus *pret* marks gives a score for ranking candidates. It cannot be used as a personal vote count. We reproduced all 1,428 ranks (*Vietas nr.*), breaking ties by original position. No tie crossed a seat boundary. For 56 winners the final rank differs from the original position.

All 100 initial winners matched the [CVK elected returns](https://arhivs.cvk.lv/lv/15-saeima-ieveletie-deputati/) by constituency, list, original position, marks, score, rank and full spelling. They have only 22 distinct positions and 49 distinct pairs of constituency and position. Adding the list distinguishes all 100. We confirmed the spellings within each list and constituency against [CVK Decision No. 83, point 2](https://www.vestnesis.lv/op/2026/201.5). These sources give full names. They do not establish name components or links to other elections. The remaining 1,328 candidacies were unsuccessful in the initial allocation.
