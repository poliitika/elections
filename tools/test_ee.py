import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator


ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = json.loads((ROOT / 'data/ee.json').read_text(encoding='utf-8'))
ELECTIONS = SNAPSHOT['elections']
MUNICIPAL = {k: v for k, v in ELECTIONS.items() if ':election:municipal:' in k}
PREWAR = {k: v for k, v in ELECTIONS.items()
          if k.startswith('ee:election:parliament:') and v['election_date'] < '1940-01-01'}
MODERN = {k: v for k, v in ELECTIONS.items() if v['election_date'] >= '1940-01-01'}
PARLIAMENTARY = {k: v for k, v in MODERN.items() if k not in MUNICIPAL}
PARTIES = ROOT.parent / 'parties/data/ee.json'
TERMS = ROOT.parent / 'parliaments/data/ee.json'
ASSEMBLY_ELECTION = 'ee:election:assembly:1919'


class EstonianElectionTest(unittest.TestCase):
    def test_constituent_assembly_results(self):
        row = ELECTIONS[ASSEMBLY_ELECTION]
        self.assertEqual((row['election_date'], row['election_end_date']), ('1919-04-05', '1919-04-07'))
        self.assertEqual(row['assembly_id'], 'ee:assembly:asutav-kogu')
        self.assertEqual((row['electoral_districts'], row['list_vote_target'], row['seats']), (1, 'list', 120))
        self.assertEqual(row['turnout_basis'], 'all_registered')
        # Protocol 14 of 21 May, col. 491 preserves independent totals for participation and ballot papers.
        self.assertEqual((row['turnout_denominator'], row['voters'], row['valid_ballots'], row['invalid_ballots']),
                         (612125, 462567, 458772, 3399))
        self.assertEqual(round(100 * row['voters'] / row['turnout_denominator'], 1), row['turnout_percent'])
        self.assertEqual(row['candidate_basis'], 'unverified')
        self.assertNotIn('candidates', row)
        results = row['results']
        self.assertEqual(results['source'], 'https://www.digar.ee/viewer/et/nlib-digar:9946/22885/page/4')
        self.assertIn(results['source'], SNAPSHOT['sources'])
        self.assertEqual(results['parties'], {})
        self.assertEqual(results['independents'], {'votes': 0, 'seats': 0})
        groups = results['other_lists']
        self.assertEqual(len({group['name'] for group in groups}), 10)
        self.assertEqual([(group['votes'], group['seats']) for group in groups],
                         [(1095, 0), (152436, 41), (115039, 30), (11477, 3), (30043, 8),
                          (20179, 5), (95343, 25), (26555, 7), (5807, 1), (798, 0)])
        self.assertEqual(sum(group['votes'] for group in groups), row['valid_ballots'])
        self.assertEqual(sum(group['seats'] for group in groups), row['seats'])

    def test_assembly_election_schema(self):
        schema = json.loads((ROOT / 'elections.schema.json').read_text(encoding='utf-8'))
        validator = Draft202012Validator(schema)
        row = ELECTIONS[ASSEMBLY_ELECTION]
        self.assertTrue(validator.is_valid({**SNAPSHOT, 'elections': {ASSEMBLY_ELECTION: row}}))
        without_link = {field: value for field, value in row.items() if field != 'assembly_id'}
        for label, change in (
                ('missing link', without_link),
                ('parliamentary link', {**row, 'assembly_id': 'ee:parliament:1'}),
                ('both links', {**row, 'term_id': 'ee:parliament:1'})):
            with self.subTest(case=label):
                self.assertFalse(validator.is_valid({**SNAPSHOT, 'elections': {ASSEMBLY_ELECTION: change}}))
        for key in ('ee:election:parliament:1920', 'ee:election:european-parliament:2004',
                    'ee:election:municipal:1993'):
            with self.subTest(election=key):
                change = {**ELECTIONS[key], 'assembly_id': row['assembly_id']}
                self.assertFalse(validator.is_valid({**SNAPSHOT, 'elections': {key: change}}))

    def test_prewar_results(self):
        expected = {
            # Polling period, eligible voters, participants, ballots, voting districts and groups.
            1920: ('11-27', '11-29', 653618, 474527, 471228, 3299, None, 18, 10),
            1923: ('05-05', '05-07', 702542, 477284, 460085, 17199, 1200, 26, 14),
            1926: ('05-15', '05-17', 715783, 526901, 523480, 3421, 1287, 14, 10),
            1929: ('05-11', '05-13', 733250, 508106, 504996, 3110, 1352, 11, 10),
            1932: ('05-21', '05-23', 747528, 503900, 500512, 3388, 1371, 9, 6),
        }
        candidate_entries = {1920: 1655, 1929: 2258, 1932: 1890}
        self.assertEqual(PREWAR.keys(), {f'ee:election:parliament:{year}' for year in expected})
        for year, (first, last, registered, voters, valid, invalid, stations, lists, winners) in expected.items():
            with self.subTest(year=year):
                row = PREWAR[f'ee:election:parliament:{year}']
                self.assertEqual(row['election_date'], f'{year}-{first}')
                self.assertEqual(row['election_end_date'], f'{year}-{last}')
                self.assertEqual((row['turnout_denominator'], row['voters'], row['valid_ballots'],
                                  row['invalid_ballots'], row.get('voting_districts')),
                                 (registered, voters, valid, invalid, stations))
                self.assertEqual(valid + invalid, voters)
                self.assertEqual(round(100 * voters / registered, 1), row['turnout_percent'])
                self.assertEqual(row['list_vote_target'], 'list')
                self.assertEqual(row['turnout_basis'], 'all_registered')
                self.assertEqual((row['electoral_districts'], row['seats']), (10, 100))
                districts = row['districts']
                self.assertEqual(len(districts), row['electoral_districts'])
                results = row['results']
                self.assertEqual(len(results['other_lists']), lists)
                groups = [*results['other_lists'], results['independents']]
                self.assertEqual(sum(g['seats'] > 0 for g in groups), winners)
                self.assertEqual(sum(g['seats'] for g in groups), row['seats'])
                self.assertEqual(sum(d['elected_candidates'] for d in districts.values()), row['seats'])
                self.assertEqual(sum(d['valid_ballots'] for d in districts.values()), valid)
                self.assertEqual(sum(g['votes'] for g in groups), valid)
                self.assertIn(results['source'], SNAPSHOT['sources'])
                self.assertIn(results['district_votes_source'], SNAPSHOT['sources'])
                for group in groups:
                    self.assertEqual(group['district_votes'].keys(), districts.keys())
                    self.assertEqual(sum(group['district_votes'].values()), group['votes'])
                for name, district in districts.items():
                    self.assertEqual(sum(g['district_votes'][name] for g in groups), district['valid_ballots'], name)
                if year not in candidate_entries:
                    self.assertEqual(row['candidate_basis'], 'unverified')
                    self.assertNotIn('candidates', row)
                    self.assertTrue(any(f.get('field') == 'candidate_basis' for f in row['flags']))
                    self.assertFalse(any('candidates' in g or 'district_candidates' in g for g in groups))
                    self.assertFalse(any('candidates' in d for d in districts.values()))
                    continue
                self.assertEqual(row['candidate_basis'], 'list_entries')
                self.assertEqual(row['candidates'], candidate_entries[year])
                self.assertIn(results['candidates_source'], SNAPSHOT['sources'])
                if year != 1932:
                    self.assertFalse(any('candidates' in g or 'district_candidates' in g for g in groups))
                    self.assertFalse(any('candidates' in d for d in districts.values()))
                    continue
                self.assertEqual(sum(g['candidates'] for g in groups), row['candidates'])
                self.assertIn(results['district_candidates_source'], SNAPSHOT['sources'])
                for group in groups:
                    self.assertEqual(group['district_candidates'].keys(), districts.keys())
                    self.assertEqual(sum(group['district_candidates'].values()), group['candidates'])
                for name, district in districts.items():
                    self.assertEqual(sum(g['district_candidates'][name] for g in groups), district['candidates'], name)

    def test_1923_district_vote_sources_and_discrepancies(self):
        row = PREWAR['ee:election:parliament:1923']
        results = row['results']
        comparison = 'https://www.digar.ee/viewer/et/nlib-digar:378886/327080/page/36'
        meeksi = 'https://www.digar.ee/viewer/et/nlib-digar:378888/327057/page/57'
        self.assertEqual(results['district_votes_source'], comparison)
        self.assertEqual({flag['source'] for flag in row['flags'] if flag.get('field') == 'results'},
                         {comparison, meeksi})
        self.assertIn(meeksi, SNAPSHOT['sources'])
        groups = {group['name']: group['district_votes'] for group in results['other_lists']}
        self.assertEqual(len(groups), 26)
        self.assertEqual(sum(votes == 0 for districts in groups.values() for votes in districts.values()), 115)
        # The historical column takes the independently documented 10 Meeksi votes into account.
        for group, tartu, voru in (
                ('Vene ühendatud', 4042, 6838),
                ('Majandusrühm', 277, 320),
                ('Maarahva partei (Võru-Valga-Petseri)', 0, 481)):
            self.assertEqual((groups[group]['Tartumaa'], groups[group]['Võru-Valga-Petserimaa']), (tartu, voru))
        # These groups each polled 175 nationally and have different names and districts.
        self.assertEqual(groups['Maarahva partei (Harjumaa)']['Harjumaa'], 175)
        self.assertEqual(groups['Isamaalaste partei (Virumaa)']['Virumaa'], 175)
        self.assertEqual(results['independents'],
                         {'votes': 0, 'seats': 0, 'district_votes': dict.fromkeys(row['districts'], 0)})

    def test_totals(self):
        for key, row in MODERN.items():
            with self.subTest(election=key):
                year = row['election_date'][:4]
                closed = key == 'ee:election:european-parliament:2009'
                self.assertEqual(row['list_vote_target'], 'list' if closed else 'candidate')
                self.assertEqual(row['valid_ballots'] + row['invalid_ballots'], row['voters'])
                self.assertEqual(round(100 * row['voters'] / row['turnout_denominator'], 1), row['turnout_percent'])
                if key in MUNICIPAL:
                    self.assertEqual(key, 'ee:election:municipal:' + year)
                    self.assertEqual(row['turnout_basis'], 'all_registered')
                    self.assertNotIn('term_id', row)
                    continue
                if key.startswith('ee:election:european-parliament:'):
                    self.assertEqual(key, 'ee:election:european-parliament:' + year)
                    self.assertNotIn('term_id', row)
                    self.assertNotIn('mandates_by_type', row)
                    self.assertEqual(row['electoral_districts'], 1)
                    self.assertEqual(row['seats'], 6 if year <= '2019' else 7)
                else:
                    self.assertEqual(key, 'ee:election:parliament:' + year)
                    self.assertEqual(row['seats'], 101)
                    self.assertEqual(sum(row['mandates_by_type'].values()), row['seats'])
                if year <= '2024':
                    self.assertEqual(row['turnout_basis'], 'all_registered' if year >= '2023'
                                     else 'excluding_nonvoting_residents_abroad')

    def test_municipal_totals(self):
        expected = {
            1993: (254, 322, 706, 8971, 3522, 454720), 1996: (254, 273, 678, 11128, 3453, 456882),
            1999: (247, 264, 668, 12801, 3355, 518582), 2002: (241, 251, 656, 15203, 3273, 529596),
            2005: (227, 240, 660, 14656, 3111, 496336), 2009: (226, 234, 632, 15322, 3076, 658213),
            2013: (215, 222, 582, 14784, 2951, 625336), 2017: (79, 106, 557, 11804, 1729, 582542),
            2021: (79, 89, 448, 10025, 1717, 584901), 2025: (78, 85, 356, 9665, 1684, 591562),
        }
        self.assertEqual(set(MUNICIPAL), {f'ee:election:municipal:{y}' for y in expected})
        for year, counts in expected.items():
            row = MUNICIPAL[f'ee:election:municipal:{year}']
            local = row['municipal']
            self.assertIn(local['source'], SNAPSHOT['sources'])
            self.assertEqual((local['municipalities'], row['electoral_districts'], row['voting_districts'],
                              row['candidates'], row['seats'], row['valid_ballots']), counts)
            if year >= 2005:
                self.assertEqual(sum(local[k] for k in ('party_candidates', 'alliance_candidates',
                                                        'independent_candidates')), row['candidates'])
            else:
                self.assertNotIn('party_candidates', local)
                self.assertNotIn('alliance_candidates', local)
            for flag in row.get('flags', []):
                self.assertIn(flag['source'], SNAPSHOT['sources'])

    def test_municipal_results(self):
        for year, party_count in [(2013, 6), (2017, 7), (2021, 8), (2025, 11)]:
            row = MUNICIPAL[f'ee:election:municipal:{year}']
            local = row['municipal']
            results = local['results']
            for field in ('source', 'candidates_source'):
                self.assertIn(results[field], SNAPSHOT['sources'])
            parties = list(results['parties'].values())
            self.assertEqual(len(parties), party_count)
            self.assertEqual(sum(r['candidates'] for r in parties), local['party_candidates'])
            self.assertEqual(results['alliances']['candidates'], local['alliance_candidates'])
            self.assertEqual(results['independents']['candidates'], local['independent_candidates'])
            groups = parties + [results['alliances'], results['independents']]
            votes = sum(r['votes'] for r in groups)
            if year == 2013:
                self.assertEqual((votes, row['valid_ballots'] - votes), (625334, 2))
                self.assertEqual((results['alliances']['votes'], results['independents']['votes']),
                                 (140679, 4283))
                self.assertTrue({'municipal', 'valid_ballots'} <= {f['field'] for f in row['flags']})
            else:
                self.assertEqual(votes, row['valid_ballots'])
            self.assertEqual(sum(r['seats'] for r in groups), row['seats'])
            self.assertTrue(all(r['seats'] <= r['candidates'] for r in groups))

    def test_initial_council_mandates(self):
        for year, split, types in [(2013, (1623, 1322, 6), (333, 2593, 25)),
                                   (2017, (979, 747, 3), (179, 1519, 31)),
                                   (2021, (963, 753, 1), (194, 1496, 27)),
                                   (2025, (960, 723, 1), (180, 1476, 28))]:
            row = MUNICIPAL[f'ee:election:municipal:{year}']
            local = row['municipal']
            source = (f'https://www.valimised.ee/sites/default/files/2022-02/KOV{year}_election_result_data.zip'
                      if year <= 2017 else f'https://opendata.valimised.ee/api/KOV_{year}/RESULTS.xml')
            self.assertIn(source, local['council_sources'])
            results = local['results']
            self.assertEqual((sum(g['seats'] for g in results['parties'].values()),
                              results['alliances']['seats'], results['independents']['seats']), split)
            self.assertEqual(row['mandates_by_type'], dict(zip(('personal', 'district', 'compensation'), types)))
            self.assertEqual(sum(types), row['seats'])
        row = MUNICIPAL['ee:election:municipal:2017']
        tartu = row['municipal']['councils']['0793']
        self.assertEqual((tartu['seats'], tartu['district_candidates']), (49, {'1': 360}))
        self.assertIn('mandates_by_type', {f['field'] for f in row['flags']})
        row = MUNICIPAL['ee:election:municipal:2021']
        councils = row['municipal']['councils']
        self.assertEqual((councils['0511']['seats'], councils['0514']['seats']), (31, 17))
        self.assertIn('municipal', {f['field'] for f in row['flags']})

    def test_council_counts(self):
        multi_district = {
            2013: {'0784': 8},
            2017: {'0205': 5, '0214': 2, '0293': 2, '0486': 5, '0586': 5,
                   '0624': 2, '0698': 5, '0712': 2, '0784': 8},
            2021: {'0784': 8, '0586': 4},
            2025: {'0784': 8},
        }
        for year, expected in multi_district.items():
            row = MUNICIPAL[f'ee:election:municipal:{year}']
            local = row['municipal']
            self.assertTrue(set(local['council_sources']).issubset(SNAPSHOT['sources']))
            councils = local['councils']
            self.assertEqual(len(councils), local['municipalities'])
            groups = ('party_candidates', 'alliance_candidates', 'independent_candidates')
            for code, council in councils.items():
                self.assertRegex(code, '^[0-9]{4}$')
                self.assertEqual(sum(council[k] for k in groups), council['candidates'])
                self.assertEqual(sum(council['district_candidates'].values()), council['candidates'])
                self.assertGreaterEqual(council['candidates'], council['seats'])
                self.assertLessEqual(council['voters'], council['turnout_denominator'])
            for k in groups + ('seats', 'candidates', 'turnout_denominator', 'voters'):
                self.assertEqual(sum(c[k] for c in councils.values()), local[k] if k in groups else row[k])
            sizes = {k: len(v['district_candidates']) for k, v in councils.items()}
            self.assertEqual(sum(sizes.values()), row['electoral_districts'])
            self.assertEqual({k: n for k, n in sizes.items() if n > 1}, expected)
            self.assertEqual(councils['0784']['name'], 'Tallinn')
            if year == 2013:
                self.assertEqual(councils['0795']['name'], 'Tartu linn')
                self.assertEqual(councils['0802']['name'], 'Toila vald')
            else:
                self.assertEqual(set(councils) & {'0250', '0251', '0803'},
                                 {'0251', '0803'} if year < 2025 else {'0250'})

    def test_districts(self):
        for key, row in PARLIAMENTARY.items():
            with self.subTest(election=key):
                districts = row['districts']
                count = row['electoral_districts']
                self.assertEqual(set(districts), {str(n) for n in range(1, count + 1)})
                self.assertEqual(len({d['name'] for d in districts.values()}), count)
                self.assertGreater(row['voting_districts'], count)
                self.assertGreater(row['polling_places_abroad'], 0)
                if key.endswith(':2023'):
                    self.assertEqual((count, row['voting_districts'], row['polling_places_abroad']), (12, 405, 40))
                self.assertEqual(sum(d['allocated_seats'] for d in districts.values()), row['seats'])
                self.assertEqual(sum(d['elected_candidates'] for d in districts.values()), row['seats'])
                if ':parliament:' in key:
                    self.assertEqual(sum(d['turnout_denominator'] for d in districts.values()), row['turnout_denominator'])
                    # Each district rate is published to one decimal place, not as a voter count.
                    weighted = sum(d['turnout_denominator'] * d['turnout_percent'] for d in districts.values())
                    difference = (weighted - 100 * row['voters']) / row['turnout_denominator']
                    if key.endswith(':2003'):
                        self.assertAlmostEqual(difference, -0.053403, places=6)
                        self.assertTrue(any(f.get('field') == 'districts' for f in row['flags']))
                    else:
                        self.assertLessEqual(abs(difference), 0.05)
                for district in districts.values():
                    if 'candidates' in district:
                        self.assertLessEqual(district['elected_candidates'], district['candidates'])
                if key.endswith(':2023'):
                    self.assertEqual(sum(d['voters'] for d in districts.values()), row['voters'])
                    for d in districts.values():
                        self.assertLessEqual(d['valid_ballots'], d['voters'])
                        self.assertEqual(round(100 * d['voters'] / d['turnout_denominator'], 1), d['turnout_percent'])
                    self.assertEqual(districts['1']['allocated_seats'], 10)
                    self.assertEqual(districts['1']['elected_candidates'], 13)
                self.assertEqual(sum(d['valid_ballots'] for d in districts.values()), row['valid_ballots'])
                candidates = [d['candidates'] for d in districts.values() if 'candidates' in d]
                if key != 'ee:election:parliament:1999':
                    self.assertEqual(len(candidates), count)
                    self.assertEqual(sum(candidates), row['candidates'])

    def test_results(self):
        # National archive: lists, electoral alliances, lists winning seats.
        expected = {
            1992: (17, 8, 9), 1995: (16, 7, 7), 1999: (12, 0, 7),
            2003: (11, 0, 6), 2007: (11, 0, 6), 2011: (9, 0, 4),
            2015: (10, 0, 6), 2019: (10, 0, 5), 2023: (9, 0, 6),
        }
        european = {2004: (10, 0, 4), 2009: (11, 0, 4), 2014: (8, 0, 4), 2019: (9, 0, 4), 2024: (9, 0, 5)}
        cases = {f'ee:election:parliament:{year}': counts for year, counts in expected.items()}
        cases.update({f'ee:election:european-parliament:{year}': counts for year, counts in european.items()})
        self.assertEqual(cases.keys(), PARLIAMENTARY.keys())
        for key, counts in cases.items():
            with self.subTest(election=key):
                row = ELECTIONS[key]
                results = row['results']
                self.assertIn(results['source'], SNAPSHOT['sources'])
                lists = [*results['parties'].values(), *results.get('other_lists', [])]
                self.assertEqual(len({r['name'] for r in lists}), len(lists))
                self.assertEqual((len(lists), sum(r.get('kind') == 'alliance' for r in lists),
                                  sum(r['seats'] > 0 for r in lists)), counts)
                totals = [*lists, results['independents']]
                self.assertIn(results['candidates_source'], SNAPSHOT['sources'])
                self.assertEqual(sum(r['candidates'] for r in totals), row['candidates'])
                for result in totals:
                    self.assertLessEqual(result['seats'], result['candidates'])
                if row['electoral_districts'] > 1:
                    self.assertIn(results['district_votes_source'], SNAPSHOT['sources'])
                    for result in totals:
                        self.assertEqual(result['district_votes'].keys(), row['districts'].keys())
                        self.assertEqual(sum(result['district_votes'].values()), result['votes'])
                    for number, district in row['districts'].items():
                        votes = sum(r['district_votes'][number] for r in totals)
                        self.assertEqual(votes, district['valid_ballots'], number)
                else:
                    self.assertFalse(any('district_votes' in g for g in totals))
                self.assertEqual(sum(r['votes'] for r in totals), row['valid_ballots'])
                self.assertEqual(sum(r['seats'] for r in totals), row['seats'])

    def test_additional_seat(self):
        key = 'ee:election:european-parliament:2019'
        self.assertEqual([k for k, row in ELECTIONS.items() if 'additional_seat' in row], [key])
        row = ELECTIONS[key]
        seat = row['additional_seat']
        self.assertEqual(seat['effective_on'], '2020-02-01')
        self.assertEqual(seat['party_id'], 'ee:reg:80243584')
        self.assertEqual(row['results']['parties'][seat['party_id']]['seats'], 0)
        self.assertEqual(row['seats'] + 1, 7)
        self.assertTrue(set(seat['sources']).issubset(SNAPSHOT['sources']))

    def test_home_and_overseas_voting(self):
        for key, row in MODERN.items():
            with self.subTest(election=key):
                self.assertEqual('home_voting' in row, int(key[-4:]) >= 1999)
                if 'home_voting' in row:
                    self.assertIn(row['home_voting']['source'], SNAPSHOT['sources'])
                    self.assertLessEqual(row['home_voting']['total'], row['voters'])
                self.assertEqual('voting_abroad' in row, key in PARLIAMENTARY)
                if key in PARLIAMENTARY:
                    abroad = row['voting_abroad']
                    self.assertIn(abroad['source'], SNAPSHOT['sources'])
                    self.assertEqual('electronic' in abroad, 'internet_voting' in row)
                    self.assertEqual(abroad['paper'] + abroad.get('electronic', 0), abroad['total'])
                    self.assertLessEqual(abroad['total'], row['voters'])
        row = ELECTIONS['ee:election:parliament:2023']
        self.assertEqual(row['home_voting']['total'], 3663)
        self.assertEqual(row['voting_abroad']['total'], 1826 + 7264)
        self.assertIn('home_voting', {f['field'] for f in row['flags']})

    def test_advance_voting(self):
        missing = {'ee:election:parliament:1992'}
        self.assertEqual({k for k, r in MODERN.items() if 'advance_voting' not in r}, missing)
        for key in MODERN.keys() - missing:
            with self.subTest(election=key):
                row = ELECTIONS[key]
                advance = row['advance_voting']
                self.assertIn(advance['source'], SNAPSHOT['sources'])
                self.assertLessEqual(advance['total'], row['voters'])
                if key.endswith((':1993', ':1995', ':1996')):
                    self.assertEqual(set(advance), {'source', 'total'})
                    continue
                if key == 'ee:election:municipal:2025':
                    continue
                paper = advance['at_residence'] + advance['outside_residence']
                if key == 'ee:election:european-parliament:2024':
                    self.assertEqual((advance['at_residence'], advance['outside_residence'],
                                      advance['residence_unspecified'], advance['electronic'], advance['total']),
                                     (47341, 53782, 495, 153269, 254887))
                    self.assertEqual(advance['electronic'], row['internet_voting']['counted_ballots'])
                    paper += advance['residence_unspecified']
                else:
                    self.assertNotIn('residence_unspecified', advance)
                self.assertEqual('electronic' in advance, 'internet_voting' in row)
                self.assertEqual(paper + advance.get('electronic', 0), advance['total'])
                if 'electronic' in advance and advance['electronic'] != row['internet_voting']['voters']:
                    self.assertTrue(any(f.get('field') == 'advance_voting' for f in row['flags']))

    def test_2025_municipal_advance_voting(self):
        row = MUNICIPAL['ee:election:municipal:2025']
        advance = row['advance_voting']
        online = row['internet_voting']
        self.assertEqual(set(advance), {'source', 'total', 'electronic'})
        self.assertEqual(advance['electronic'], 270818)
        self.assertEqual(advance['total'], 162415 + advance['electronic'])
        self.assertEqual(advance['electronic'], online['counted_ballots'])
        self.assertEqual(advance['electronic'], online['valid_ballots'] + online['invalid_ballots'])
        self.assertEqual(advance['total'] + online['cancelled_ballots'], 434621)
        self.assertTrue(any(flag.get('field') == 'advance_voting' for flag in row['flags']))

    def test_municipal_internet_voting(self):
        expected = {2005: 9287, 2009: 104313, 2013: 133662, 2017: 185871, 2021: 273620, 2025: 270815}
        for row in MUNICIPAL.values():
            year = int(row['election_date'][:4])
            if year < 2005:
                self.assertNotIn('internet_voting', row)
                continue
            online = row['internet_voting']
            self.assertIn(online['source'], SNAPSHOT['sources'])
            self.assertEqual(online['valid_ballots'], expected[year])
            self.assertLessEqual(online['valid_ballots'], online['voters'])
            self.assertLessEqual(online['voters'], row['voters'])
            if year in (2013, 2021, 2025):
                self.assertTrue(any(f.get('field') == 'internet_voting' for f in row['flags']))
            if year == 2013:
                for field in ('cancelled_ballots', 'counted_ballots', 'invalid_ballots', 'invalid_in_cancelled'):
                    self.assertNotIn(field, online)
                continue
            self.assertEqual(online['voters'] - online['cancelled_ballots'], online['counted_ballots'])
            self.assertEqual(online['counted_ballots'] - online.get('invalid_ballots', 0), online['valid_ballots'])
            if year == 2021:
                self.assertEqual(online['invalid_in_cancelled'], 1)
                self.assertEqual(online['cancelled_ballots'] - online['invalid_in_cancelled'], 1966)
                self.assertNotIn('invalid_ballots', online)
                self.assertEqual(row['advance_voting']['electronic'], online['counted_ballots'])

    def test_internet_voting(self):
        national = {2007: 30243, 2011: 140764, 2015: 176328, 2019: 247041, 2023: 312181}
        european = {2009: 58614, 2014: 103105, 2019: 155448, 2024: 153268}
        for key, row in PARLIAMENTARY.items():
            with self.subTest(election=key):
                year = int(row['election_date'][:4])
                results = row['results']
                groups = [*results['parties'].values(), *results.get('other_lists', []), results['independents']]
                if year < 2007:
                    self.assertNotIn('internet_voting', row)
                    self.assertFalse(any('internet_votes' in g for g in groups))
                    continue
                online = row['internet_voting']
                self.assertIn(online['source'], SNAPSHOT['sources'])
                self.assertLessEqual(online['voters'], row['voters'])
                self.assertEqual(online['counted_ballots'] + online['cancelled_ballots'], online['voters'])
                self.assertEqual(online['valid_ballots'] + online.get('invalid_ballots', 0), online['counted_ballots'])
                self.assertLessEqual(online.get('invalid_in_cancelled', 0), online['cancelled_ballots'])
                if key == 'ee:election:european-parliament:2024':
                    self.assertTrue(any(f.get('field') == 'internet_voting' for f in row['flags']))
                    self.assertEqual((online['voters'], online['repeat_votes'], online['counted_ballots']),
                                     (153848, 3627, 153269))
                    self.assertEqual(online['invalid_in_cancelled'], 1)
                    self.assertEqual(online['invalid_ballots'], 1)
                    self.assertEqual(online['cancelled_ballots'] - online['invalid_in_cancelled'], 578)
                if year == 2011:
                    self.assertEqual(online['invalid_in_cancelled'], 1)
                    self.assertNotIn('invalid_ballots', online)
                expected = european if ':european-parliament:' in key else national
                self.assertEqual(online['valid_ballots'], expected[year])
                self.assertEqual(sum(g['internet_votes'] for g in groups), online['valid_ballots'])
                for group in groups:
                    self.assertLessEqual(group['internet_votes'], group['votes'])

    def test_district_candidates_by_list(self):
        for key, row in PARLIAMENTARY.items():
            results = row['results']
            groups = [*results['parties'].values(), *results.get('other_lists', []), results['independents']]
            with self.subTest(election=key):
                if 'district_candidates_source' not in results:
                    self.assertFalse(any('district_candidates' in group for group in groups))
                    if ':parliament:' in key:
                        self.assertEqual(key, 'ee:election:parliament:1999')
                        self.assertTrue(any(f.get('field') == 'candidates' for f in row['flags']))
                    continue
                self.assertIn(results['district_candidates_source'], SNAPSHOT['sources'])
                for group in groups:
                    counts = group['district_candidates']
                    self.assertEqual(counts.keys(), row['districts'].keys())
                    self.assertEqual(sum(counts.values()), group['candidates'])
                    for code, count in counts.items():
                        if not count:
                            self.assertEqual(group['district_votes'][code], 0)
                for code, district in row['districts'].items():
                    self.assertEqual(sum(g['district_candidates'][code] for g in groups), district['candidates'])

    @unittest.skipUnless(PARTIES.is_file(), 'Check out parties alongside elections to check links')
    def test_party_links(self):
        parties = json.loads(PARTIES.read_text(encoding='utf-8'))['parties']
        for key, row in ELECTIONS.items():
            results = row.get('municipal', row).get('results')
            if results:
                with self.subTest(election=key):
                    for party_id in results['parties']:
                        party = parties[party_id]
                        if 'registered_on' in party:
                            self.assertLessEqual(party['registered_on'], row['election_date'], party_id)
                        if 'deregistered_on' in party:
                            self.assertLess(row['election_date'], party['deregistered_on'], party_id)

    @unittest.skipUnless(TERMS.is_file(), 'Check out parliaments alongside elections to check links')
    def test_term_links(self):
        terms = json.loads(TERMS.read_text(encoding='utf-8'))['terms']
        for key, row in ELECTIONS.items():
            if ':election:parliament:' in key:
                with self.subTest(election=key):
                    self.assertEqual(terms[row['term_id']]['election_date'], row['election_date'])
