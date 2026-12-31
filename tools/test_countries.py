import json
from fractions import Fraction
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator


ROOT = Path(__file__).resolve().parents[1]


class CountryTest(unittest.TestCase):
    def test_national_totals_and_terms(self):
        for path in sorted((ROOT / 'data').glob('*.json')):
            data = json.loads(path.read_text(encoding='utf-8'))
            cc = path.stem
            self.assertEqual(data['country_code'], cc)
            term_file = ROOT.parent / 'parliaments/data' / path.name
            terms = json.loads(term_file.read_text(encoding='utf-8'))['terms'] if term_file.is_file() else None
            for key, row in data['elections'].items():
                with self.subTest(election=key):
                    self.assertTrue(key.startswith(cc + ':election:'))
                    self.assertTrue(all(f['source'] in data['sources'] for f in row.get('flags', [])))
                    if 'voters' not in row:
                        expected = {'be:election:european-parliament:1999': (91.05, 6223142),
                                    'gb:election:european-parliament:1994': (36.43, 15852232),
                                    'gb:election:european-parliament:1999': (24.0, 10681083),
                                    'gb:election:european-parliament:2004': (38.52, 17007880),
                                    'gb:election:european-parliament:2009': (34.7, 15621504),
                                    'gb:election:european-parliament:2014': (35.6, 16454949),
                                    'gb:election:european-parliament:2019': (37.18, 17199701),
                                    'it:election:european-parliament:2009': (66.47, 30623840),
                                    'it:election:european-parliament:2014': (57.22, 27457733),
                                    'it:election:european-parliament:2019': (54.5, 26784578),
                                    'it:election:european-parliament:2024': (48.31, 23414083)}
                        self.assertEqual(row['turnout_basis'], 'unverified')
                        self.assertEqual((row['turnout_percent'], row['valid_ballots']), expected[key])
                        self.assertFalse({'voters', 'invalid_ballots', 'turnout_denominator'} & row.keys())
                    elif 'valid_envelopes' in row:
                        self.assertNotIn('invalid_ballots', row)
                        self.assertLessEqual(row['valid_ballots'], row['valid_envelopes'])
                        self.assertLessEqual(row['valid_envelopes'], row['voters'])
                    elif key in ('fi:election:parliament:1966', 'lv:election:parliament:1998',
                                 'ro:election:european-parliament:2009', 'ro:election:european-parliament:2014',
                                 'ro:election:european-parliament:2019', 'ro:election:european-parliament:2024'):
                        gap = {'fi': 128, 'lv': 3803,
                               'ro': {'2009': 640, '2014': 167, '2019': 8235, '2024': 13714}.get(key[-4:])}[cc]
                        self.assertEqual(row['voters'] - row['valid_ballots'] - row['invalid_ballots'], gap)
                        self.assertIn('invalid_ballots', {f['field'] for f in row['flags']})
                    elif key in ('it:election:european-parliament:1999', 'it:election:european-parliament:2004',
                                 'lv:election:parliament:1993', 'lv:election:european-parliament:2004'):
                        self.assertEqual(row['valid_ballot_basis'], 'credited_list_votes')
                        self.assertNotIn('invalid_ballots', row)
                    elif key == 'lt:election:parliament:1996':
                        self.assertEqual(row['valid_ballot_basis'], 'credited_list_votes')
                        self.assertEqual(row['voters'] - row['valid_ballots'], 67751)
                        self.assertNotIn('invalid_ballots', row)
                    elif key in ('ee:election:assembly:1919', 'lt:election:parliament:2008',
                                 'es:election:european-parliament:1994',
                                 'es:election:european-parliament:1999', 'es:election:european-parliament:2004',
                                 'hr:election:european-parliament:2014',
                                 'hr:election:european-parliament:2019', 'hr:election:european-parliament:2024',
                                 'hu:election:european-parliament:2004',
                                 'hu:election:european-parliament:2009', 'hu:election:european-parliament:2014',
                                 'hu:election:european-parliament:2019', 'hu:election:european-parliament:2024',
                                 'si:election:european-parliament:2004',
                                 'si:election:european-parliament:2009', 'si:election:european-parliament:2014',
                                 'si:election:european-parliament:2019', 'si:election:european-parliament:2024',
                                 'bg:election:european-parliament:2009', 'bg:election:european-parliament:2014',
                                 'bg:election:european-parliament:2019', 'bg:election:european-parliament:2024'):
                        gap = {'ee': 396, 'es': {'1994': -2, '1999': 607, '2004': 16}.get(key[-4:]), 'lt': 10,
                               'hr': {'2014': 320, '2019': 390, '2024': 224}.get(key[-4:]),
                               'hu': {'2004': 1478, '2009': 831, '2014': 765, '2019': 1304, '2024': 4829}.get(key[-4:]),
                               'bg': {'2009': -2, '2014': -23, '2019': -4, '2024': -568}.get(key[-4:]),
                               'si': {'2004': 72, '2009': 78, '2014': 314, '2019': 161, '2024': 263}.get(key[-4:])}[cc]
                        self.assertEqual(row['voters'] - row['valid_ballots'] - row['invalid_ballots'], gap)
                        self.assertIn('voters', {f['field'] for f in row['flags']})
                    else:
                        self.assertEqual(row['valid_ballots'] + row['invalid_ballots'], row['voters'])
                    if ':election:parliament:' in key:
                        self.assertTrue(row['term_id'].startswith(cc + ':parliament:'))
                        if terms is not None:
                            self.assertEqual(terms[row['term_id']]['election_date'], row['election_date'])

    def test_european_list_results_2024_and_earlier_districts(self):
        for cc, year, lists, seats, candidates in [
            ('at', 2024, 7, 20, 255), ('be', 2024, 21, 22, 177), ('bg', 2024, 30, 17, 418),
            ('cy', 2024, 12, 6, 63), ('cz', 2024, 30, 21, 674), ('dk', 2024, 11, 15, 169),
            ('es', 2024, 34, 61, 2074), ('fi', 2024, 14, 15, 232), ('fr', 2024, 38, 81, 3078),
            ('gr', 2024, 31, 21, 1168), ('hr', 2024, 25, 12, 300), ('hu', 2024, 11, 21, 306), ('ie', 2024, 14, 14, 73),
            ('it', 2024, 15, 76, 867), ('lt', 2024, 15, 11, 319), ('lu', 2024, 13, 6, 78),
            ('lv', 2024, 16, 9, 271), ('mt', 2024, 6, 6, 39),
            ('nl', 2024, 20, 31, 497), ('pl', 2024, 11, 53, 1019), ('pt', 2024, 17, 21, 357),
            ('ro', 2024, 12, 33, 494), ('se', 2024, 122, 21, 1340), ('si', 2024, 11, 9, 99), ('sk', 2024, 24, 15, 292),
            ('be', 2019, 21, 21, 158), ('gb', 2019, 25, 73, 591), ('ie', 2019, 12, 11, 59),
            ('it', 2019, 18, 73, 1076), ('pl', 2019, 9, 51, 866),
            ('at', 2014, 9, 18, 348), ('be', 2014, 24, 21, 179), ('cz', 2014, 38, 21, 849), ('es', 2014, 39, 54, 2106),
            ('fr', 2014, 101, 74, 3753), ('gb', 2014, 39, 73, 747), ('ie', 2014, 10, 11, 41),
            ('it', 2014, 12, 73, 807), ('lu', 2014, 9, 6, 54), ('pl', 2014, 12, 51, 1277), ('pt', 2014, 16, 21, 336),
            ('si', 2014, 16, 8, 118),
            ('at', 2009, 8, 17, 272), ('be', 2009, 29, 22, 246), ('cz', 2009, 33, 22, 708), ('lu', 2009, 8, 6, 48),
            ('es', 2009, 35, 50, 1750), ('fr', 2009, 73, 72, 3089), ('ie', 2009, 7, 12, 44), ('pl', 2009, 12, 50, 1293),
            ('pt', 2009, 13, 22, 286), ('si', 2009, 12, 7, 81),
            ('at', 2004, 6, 18, 168), ('be', 2004, 21, 24, 193), ('cz', 2004, 31, 24, 806), ('es', 2004, 31, 54, 1674),
            ('fr', 2004, 66, 78, 3458), ('ie', 2004, 7, 13, 44), ('lu', 2004, 7, 6, 84),
            ('pl', 2004, 21, 54, 1887), ('pt', 2004, 13, 24, 311),
            ('se', 2004, 28, 19, 372), ('si', 2004, 13, 7, 91),
            ('at', 1996, 8, 21, 288), ('at', 1999, 7, 21, 238), ('es', 1999, 36, 64, 2304), ('fr', 1999, 20, 87, 1740),
            ('es', 1994, 32, 64, 2042), ('fr', 1994, 20, 87, 1740),
            ('ie', 1994, 9, 15, 52), ('lu', 1994, 10, 6, 120), ('se', 1995, 8, 22, 704),
            ('ie', 1999, 8, 15, 42), ('lu', 1999, 7, 6, 84), ('se', 1999, 8, 22, 374),
        ]:
            with self.subTest(country=cc, year=year):
                data = json.loads((ROOT / f'data/{cc}.json').read_text(encoding='utf-8'))
                row = data['elections'][f'{cc}:election:european-parliament:{year}']
                target = 'candidate' if cc in ('fi', 'ie', 'mt', 'nl', 'pl') else 'list'
                if cc == 'gb':
                    self.assertNotIn('list_vote_target', row)
                else:
                    self.assertEqual(row['list_vote_target'], 'list_or_candidates' if cc == 'lu' else target)
                self.assertEqual(row['electoral_districts'], {'be': 3, 'fr': 8 if year in (2004, 2009, 2014) else 1, 'gb': 12, 'ie': 4 if year in (1994, 1999, 2004, 2009) else 3, 'it': 5, 'pl': 13}.get(cc, 1))
                self.assertEqual(len(row['districts']), row['electoral_districts'])
                self.assertEqual(sum(d['elected_candidates'] for d in row['districts'].values()), seats)
                self.assertEqual(row['seats'], seats)
                self.assertEqual(row['candidates'], candidates)
                results = row['results']
                for key in ('source', 'candidates_source'):
                    self.assertIn(results[key], data['sources'])
                groups = results['other_lists']
                self.assertEqual(len(groups), lists)
                self.assertEqual(len({g['name'] for g in groups}), lists)
                independent = results['independents']
                totals = {'bg': (11057, 1, 0), 'cy': (71774, 2, 1), 'mt': (22352, 13, 0),
                          'gb': (0, 0, 0) if year == 2014 else (80280, 25, 0),
                          'ie': {1994: (73988, 8, 1), 1999: (181577, 9, 2), 2004: (270518, 16, 2), 2009: (210776, 14, 1), 2014: (328766, 11, 3), 2019: (264087, 26, 1),
                                 2024: (255163, 23, 2)}.get(year),
                          'ro': (628757, 4, 1), 'se': (0, None, 0)}
                self.assertEqual((independent['votes'], independent.get('candidates'), independent['seats']),
                                 totals.get(cc, (0, 0, 0)))
                credited = sum(g['votes'] for g in groups) + independent['votes']
                if cc == 'lu':
                    expected = {1994: (178643, 1014274), 1999: (180839, 1015441), 2004: (192185, 1089936), 2009: (198364, 1126032),
                                2014: (203772, 1172614), 2024: (238602, 1384190)}
                    self.assertEqual((row['valid_ballots'], credited), expected[year])
                    self.assertLessEqual(credited, 6 * row['valid_ballots'])
                    if year == 1994:
                        self.assertEqual([g['seats'] for g in groups], [2, 0, 1, 2, 0, 0, 1, 0, 0, 0])
                        self.assertEqual(credited // 7 + 1, 144897)
                        self.assertEqual(groups[6]['votes'], 190977)
                    if year == 1999:
                        # The STATEC seat table disagrees with both sets of list votes.
                        self.assertEqual([g['seats'] for g in groups], [0, 2, 1, 0, 0, 2, 1])
                        self.assertIn('seats', {f['field'] for f in row['flags']})
                else:
                    # Valid blank votes in Spain and a "none of the above" choice in Bulgaria.
                    other = {('es', 1994): 213621, ('es', 1999): 357567, ('es', 2004): 95014, ('es', 2009): 220471, ('es', 2014): 361567, ('es', 2024): 124655,
                             ('bg', 2024): 63810}.get((cc, year), 0)
                    if cc == 'es' and year == 1999:
                        self.assertEqual(row['candidate_basis'], 'list_entries')
                        self.assertEqual({g['list_number']: g['seats'] for g in groups if g['seats']},
                                         {16: 27, 7: 24, 2: 4, 23: 3, 13: 2, 3: 2, 6: 1, 18: 1})
                        self.assertEqual(credited, 20807033)
                        self.assertEqual(row['valid_ballots'] - credited - other, 236)
                        self.assertIn('valid_ballots', {f['field'] for f in row['flags']})
                    else:
                        self.assertEqual(credited + other, row['valid_ballots'])
                if year == 1996 and cc == 'at':
                    self.assertEqual(row['election_date'], '1996-10-13')
                    self.assertEqual([g['seats'] for g in groups], [6, 7, 6, 1, 1, 0, 0, 0])
                    self.assertEqual(row['valid_ballots'], 3794145)
                if year == 1999 and cc == 'at':
                    self.assertEqual([g['seats'] for g in groups], [7, 7, 5, 2, 0, 0, 0])
                    self.assertEqual(row['valid_ballots'], 2801353)
                if year == 2004 and cc == 'se':
                    self.assertEqual((row['voting_districts'], credited, row['invalid_ballots']), (6271, 2512069, 72395))
                    self.assertTrue(all(('candidates' in g) == bool(g['seats']) for g in groups))
                if cc == 'be':
                    # One label spans two colleges. Some lists share numbers across colleges.
                    entries, numbers = {2004: (22, 18), 2009: (30, 26), 2014: (25, 21), 2019: (22, 17), 2024: (22, 17)}[year]
                    self.assertEqual(sum(v > 0 for g in groups for v in g['district_candidates'].values()), entries)
                    self.assertEqual(len({g['list_number'] for g in groups}), numbers)
                    if year in (2004, 2009, 2014):
                        self.assertEqual(row['valid_ballots'], {2004: 6489991, 2009: 6571802, 2014: 6690711}[year])
                if year == 2019:
                    self.assertEqual(row['valid_ballots'], {'be': 6732157, 'gb': 17199701, 'ie': 1678003,
                                                            'it': 26784578, 'pl': 13647311}[cc])
                    if cc == 'ie':
                        self.assertEqual([(d['allocated_seats'], d['elected_candidates'])
                                          for _, d in sorted(row['districts'].items())], [(4, 3), (4, 4), (5, 4)])
                    if cc == 'pl':
                        self.assertEqual({g['list_number'] for g in groups}, set(range(1, 11)) - {8})
                        seat = row['additional_seat']
                        self.assertEqual(seat['effective_on'], '2020-02-01')
                        self.assertTrue(set(seat['sources']) <= set(data['sources']))
                        self.assertEqual([(g['list_number'], g['seats']) for g in groups
                                          if g['name'] == seat['other_list_name']], [(4, 26)])
                if cc == 'it':
                    self.assertEqual(row['candidate_basis'], 'list_entries')
                    self.assertEqual(sum(v > 0 for g in groups for v in g['district_candidates'].values()),
                                     {2014: 56, 2019: 78, 2024: 59}[year])
                if row['electoral_districts'] > 1:
                    local_groups = groups + [independent]
                    for field, local in [('votes', 'valid_ballots'), ('seats', 'elected_candidates'),
                                         ('candidates', 'candidates')]:
                        for group in local_groups:
                            self.assertEqual(set(group['district_' + field]), set(row['districts']))
                            self.assertEqual(sum(group['district_' + field].values()), group[field])
                        for code, district in row['districts'].items():
                            self.assertEqual(sum(g['district_' + field][code] for g in local_groups), district[local])
                self.assertEqual(sum(g['seats'] for g in groups) + independent['seats'], seats)
                if year == 2004 and cc == 'pl':
                    self.assertEqual(row['valid_ballots'], 6091531)
                    self.assertEqual(sum(v > 0 for g in groups for v in g['district_candidates'].values()), 203)
                    self.assertEqual(len({g['list_number'] for g in groups}), 20)
                    self.assertEqual({g['list_number']: g['seats'] for g in groups if g['seats']},
                                     {1: 15, 3: 6, 4: 5, 8: 3, 9: 7, 10: 10, 12: 4, 13: 4})
                if year == 2009 and cc == 'pl':
                    self.assertEqual(row['valid_ballots'], 7364763)
                    self.assertEqual(sum(v > 0 for g in groups for v in g['district_candidates'].values()), 132)
                    self.assertEqual([(g['list_number'], g['seats']) for g in groups if g['seats']],
                                     [(2, 3), (6, 7), (9, 25), (10, 15)])
                if year == 2004 and cc == 'pt':
                    self.assertEqual(row['candidate_basis'], 'list_entries')
                    self.assertEqual([(g['list_number'], g['candidates']) for g in groups if g['candidates'] != 24],
                                     [(10, 23)])
                if year == 2004 and cc == 'cz':
                    self.assertEqual(row['valid_envelopes'], 2344290)
                    self.assertEqual({g['list_number'] for g in groups}, set(range(1, 33)) - {27})
                    self.assertEqual({g['list_number']: g['seats'] for g in groups if g['seats']},
                                     {1: 3, 4: 2, 6: 9, 20: 2, 24: 6, 32: 2})
                if year == 2009 and cc == 'cz':
                    self.assertEqual(row['valid_envelopes'], 2369137)
                    self.assertEqual([(g['list_number'], g['votes'], g['seats']) for g in groups
                                      if not g['candidates']], [(17, 1501, 0)])
                if cc == 'fr' and year in (2004, 2009, 2014):
                    valid, entries, split = {
                        2004: (17167358, 169, (12, 10, 10, 10, 13, 6, 14, 3)),
                        2009: (17218614, 160, (10, 9, 9, 10, 13, 5, 13, 3)),
                        2014: (18955761, 193, (10, 9, 9, 10, 13, 5, 15, 3)),
                    }[year]
                    self.assertEqual(row['valid_ballots'], valid)
                    self.assertEqual(sum(v > 0 for g in groups for v in g['district_candidates'].values()), entries)
                    for code, seats_here in enumerate(split, 1):
                        district = row['districts'][str(code)]
                        self.assertEqual(district['elected_candidates'], seats_here)
                        last = min(Fraction(g['district_votes'][str(code)], g['district_seats'][str(code)])
                                   for g in groups if g['district_seats'][str(code)])
                        for g in groups:
                            votes, won = g['district_votes'][str(code)], g['district_seats'][str(code)]
                            if votes * 20 < district['valid_ballots']:
                                self.assertEqual(won, 0)
                            else:
                                self.assertLess(Fraction(votes, won + 1), last)
                elif cc in ('es', 'fr', 'hu', 'pt'):
                    numbers = set(range(1, lists + 1))
                    if cc == 'fr' and year == 1994:
                        self.assertEqual({g['list_number']: g['seats'] for g in groups if g['seats']},
                                         {3: 7, 4: 15, 6: 13, 18: 28, 19: 13, 20: 11})
                    if cc == 'es' and year == 1994:
                        numbers = set(range(1, 36)) - {19, 21, 28}
                        self.assertEqual(row['candidate_basis'], 'list_entries')
                        self.assertEqual([(g['list_number'], g['candidates']) for g in groups if g['candidates'] != 64],
                                         [(10, 58)])
                        self.assertEqual({g['list_number']: g['seats'] for g in groups if g['seats']},
                                         {2: 2, 3: 9, 16: 3, 25: 28, 29: 22})
                    if cc == 'es' and year == 2004:
                        numbers = set(range(1, 33)) - {17}
                    if cc == 'es' and year == 2009:
                        numbers = set(range(1, 38)) - {16, 33}
                    self.assertEqual({g['list_number'] for g in groups}, numbers)
                    # Check the final seat against every eligible list's next quotient.
                    last = min(Fraction(g['votes'], g['seats']) for g in groups if g['seats'])
                    for g in groups:
                        scaled = g['votes'] * 20
                        if ((cc == 'fr' and scaled < row['valid_ballots'])
                                or (cc == 'hu' and scaled <= row['valid_ballots'])):
                            self.assertEqual(g['seats'], 0)
                        elif g['seats'] < g['candidates']:
                            self.assertLess(Fraction(g['votes'], g['seats'] + 1), last)
                if cc == 'se':
                    # Nominee totals are available separately for winning lists.
                    self.assertEqual(sum(g['candidates'] for g in groups if g['seats']),
                                     {1995: 394, 1999: 249, 2004: 232, 2024: 350}[year])
                    if year in (1995, 1999):
                        self.assertEqual(sum(g['candidates'] for g in groups), candidates)
                        self.assertEqual(row['valid_ballots'], {1995: 2683151, 1999: 2529437}[year])
                        quotients = sorted((Fraction(g['votes'] * 5, 7 if i == 0 else 5 * (2 * i + 1)), g['name'])
                                           for g in groups if g['votes'] * 25 >= credited for i in range(seats))
                        winners = [name for _, name in quotients[-seats:]]
                        for g in groups:
                            self.assertEqual(winners.count(g['name']), g['seats'])
                else:
                    self.assertEqual(sum(g['candidates'] for g in groups) + independent['candidates'], candidates)

    def test_belgian_colleges_1994_and_1999(self):
        data = json.loads((ROOT / 'data/be.json').read_text(encoding='utf-8'))
        for year, labels, colleges in [
                (1994, 28, [(3694149, 11), (2234264, 11), (38342, 7)]),
                (1999, 27, [(3872424, 10), (2313818, 11), (36900, 8)])]:
            row = data['elections'][f'be:election:european-parliament:{year}']
            groups = row['results']['other_lists']
            self.assertEqual((len(groups), row['seats'], row['candidate_basis']), (labels, 25, 'unverified'))
            self.assertEqual(sum(g['votes'] for g in groups), row['valid_ballots'])
            self.assertEqual(sum(g['seats'] for g in groups), row['seats'])
            for group in groups:
                for field in ('votes', 'seats'):
                    self.assertEqual(sum(group['district_' + field].values()), group[field])
            # The federal headline in 1999 omits the German college, including two shared labels.
            for (code, seats), (votes, entries) in zip([('L12025', 14), ('L92094', 10), ('L63023', 1)], colleges):
                district = row['districts'][code]
                self.assertEqual((district['valid_ballots'], district['elected_candidates']), (votes, seats))
                lists = [(g['district_votes'][code], g['district_seats'][code]) for g in groups]
                self.assertEqual(sum(v for v, _ in lists), votes)
                self.assertEqual(sum(v > 0 for v, _ in lists), entries)
                self.assertEqual(sum(s for _, s in lists), seats)
                self.assertLess(max(Fraction(v, s + 1) for v, s in lists), min(Fraction(v, s) for v, s in lists if s))

    def test_uk_constituencies_1994(self):
        data = json.loads((ROOT / 'data/gb.json').read_text(encoding='utf-8'))
        row = data['elections']['gb:election:european-parliament:1994']
        results = row['results']
        groups = [*results['other_lists'], results['independents'], results['unclassified_nominations']]
        self.assertEqual((row['list_vote_target'], row['electoral_districts']), ('candidate', 85))
        self.assertEqual((len(row['districts']), row['seats'], row['candidates']), (85, 87, 554))
        self.assertEqual(sorted(g['seats'] for g in groups if g['seats']), [1, 1, 1, 2, 2, 18, 62])
        for column, field in [('votes', 'valid_ballots'), ('candidates', 'candidates'), ('seats', 'elected_candidates')]:
            for group in groups:
                self.assertEqual(sum(group['district_' + column].values()), group[column])
            self.assertEqual(sum(g[column] for g in groups), row[column if column == 'seats' else field])
            for code, district in row['districts'].items():
                self.assertEqual(sum(g['district_' + column][code] for g in groups), district[field])
                self.assertEqual(district['elected_candidates'], 3 if code == 'NI' else 1)
        ni = row['districts']['NI']
        self.assertEqual((ni['valid_ballots'], ni['candidates']), (559867, 17))

    def test_uk_regional_allocations(self):
        data = json.loads((ROOT / 'data/gb.json').read_text(encoding='utf-8'))
        validator = Draft202012Validator(json.loads((ROOT / 'elections.schema.json').read_text(encoding='utf-8')))
        self.assertTrue(validator.is_valid(data))
        for year, votes, candidates, independent in [
                (1999, 678809, 8, 0), (2004, 549277, 7, 36270), (2009, 484572, 7, 0),
                (2014, 626125, 10, 0), (2019, 572447, 11, 2667)]:
            row = data['elections'][f'gb:election:european-parliament:{year}']
            with self.subTest(year=year):
                self.check_uk_regions(row, votes, candidates, independent)
                row['list_vote_target'] = 'list'
                self.assertFalse(validator.is_valid(data))
                del row['list_vote_target']
        other = data['elections']['gb:election:european-parliament:2004']['results']['unclassified_nominations']
        for target, key in [(other, 'seats'), (other['district_seats'], 'NE')]:
            target[key] = 1
            self.assertFalse(validator.is_valid(data))
            target[key] = 0

    def check_uk_regions(self, row, votes, candidates, independent):
        groups = row['results']['other_lists']
        ni = row['districts']['NI']
        self.assertEqual((ni['list_vote_target'], ni['valid_ballots'], ni['candidates'], ni['elected_candidates']),
                         ('candidate', votes, candidates, 3))
        singles = row['results']['independents']
        self.assertEqual(singles['district_votes']['NI'], independent)
        year = row['election_date'][:4]
        positions_only = year in ('1999', '2004', '2009')
        if positions_only:
            self.assertEqual(row['candidate_basis'], 'unverified')
            self.assertNotIn('candidates', row)
        remaining = [singles]
        if year in ('1999', '2004'):
            other = row['results']['unclassified_nominations']
            expected = (26, 84872, 0, 87) if year == '1999' else (17, 688289, 36270, 78)
            self.assertEqual((len(groups), other['votes'], singles['votes'], row['seats']), expected)
            self.assertEqual((other['district_votes']['NI'], singles['seats']), (0, 0))
            remaining.append(other)
        else:
            self.assertNotIn('unclassified_nominations', row['results'])
        if year == '2009':
            self.assertEqual(len(groups), 33)
            self.assertEqual(row['districts']['E']['candidates'], 92)
            for code, rejected in [('SE', 17724), ('WM', 9216), ('E', 13164)]:
                district = row['districts'][code]
                self.assertEqual(district['voters'] - district['valid_ballots'], rejected)
            self.assertEqual((singles['candidates'], singles['votes'], singles['seats']), (9, 94452, 0))
            self.assertEqual(row['seats'], 72)
        self.assertEqual(len(row['districts']), 12)
        for field, total in [('votes', 'valid_ballots'), ('seats', 'seats')]:
            self.assertEqual(sum(g[field] for g in groups + remaining), row[total])
            for g in groups + remaining:
                self.assertEqual(sum(g['district_' + field].values()), g[field])
        for code, district in row['districts'].items():
            for field, local in [('votes', 'valid_ballots'), ('seats', 'elected_candidates')]:
                self.assertEqual(sum(g['district_' + field][code] for g in groups + remaining), district[local])
            if code == 'NI':
                continue
            self.assertEqual(district['list_vote_target'], 'list')
            # Even pooling the remaining votes cannot change a seat.
            last = min(Fraction(g['district_votes'][code], g['district_seats'][code])
                       for g in groups if g['district_seats'][code])
            self.assertLess(sum(g['district_votes'][code] for g in remaining), last)
            for g in groups:
                seats = g['district_seats'][code]
                if not positions_only:
                    self.assertLessEqual(seats, g['district_candidates'][code])
                if positions_only or seats < g['district_candidates'][code]:
                    self.assertLess(Fraction(g['district_votes'][code], seats + 1), last)

    def test_italian_district_choices_1994_to_2009(self):
        data = json.loads((ROOT / 'data/it.json').read_text(encoding='utf-8'))
        self.check_italian_choices(data, 1994, 19, 87, [
            ('I', 9395343, 17, 23, 25), ('II', 6860170, 17, 16, 18), ('III', 6787440, 16, 17, 20),
            ('IV', 6606956, 16, 21, 16), ('V', 3299816, 18, 10, 8)])
        self.check_italian_choices(data, 1999, 26, 87, [
            ('I', 8712856, 22, 23, 26), ('II', 6353809, 22, 16, 16), ('III', 6146112, 22, 17, 18),
            ('IV', 6784245, 20, 21, 21), ('V', 3065404, 21, 10, 6)])
        self.check_italian_choices(data, 2004, 25, 78, [
            ('I', 8920558, 24, 20, 23), ('II', 6578612, 22, 15, 15), ('III', 6679369, 21, 15, 16),
            ('IV', 7168063, 21, 19, 17), ('V', 3169644, 21, 9, 7)])
        self.check_italian_choices(data, 2009, 16, 72, [
            ('I', 8692517, 15, 19, 21), ('II', 6337739, 14, 13, 15), ('III', 6276106, 13, 14, 15),
            ('IV', 6850832, 12, 18, 15), ('V', 2466646, 11, 8, 6)])

    def check_italian_choices(self, data, year, list_count, seat_count, districts):
        row = data['elections'][f'it:election:european-parliament:{year}']
        self.assertEqual(row['candidate_basis'], 'unverified')
        self.assertNotIn('candidates', row)
        self.assertEqual(row['list_vote_target'], 'list')
        self.assertIn(row['results']['source'], data['sources'])
        groups = row['results']['other_lists']
        self.assertEqual(len(groups), list_count)
        self.assertEqual(len({g['name'] for g in groups}), list_count)
        self.assertEqual(sum(g['votes'] for g in groups), row['valid_ballots'])
        self.assertEqual(sum(g['seats'] for g in groups), seat_count)
        self.assertEqual(row['seats'], seat_count)
        for g in groups:
            for field in ('votes', 'seats'):
                self.assertEqual(sum(g['district_' + field].values()), g[field])
        for code, votes, lists, allocated, seats in districts:
            district = row['districts'][code]
            self.assertEqual(district['valid_ballots'], votes)
            self.assertEqual((district['allocated_seats'], district['elected_candidates']), (allocated, seats))
            self.assertEqual(sum(g['district_votes'][code] for g in groups), votes)
            self.assertEqual(sum(g['district_votes'][code] > 0 for g in groups), lists)
            self.assertEqual(sum(g['district_seats'][code] for g in groups), seats)

    def test_romanian_allocations_with_incomplete_registers(self):
        data = json.loads((ROOT / 'data/ro.json').read_text(encoding='utf-8'))
        for year, lists, independents, votes, valid, seats, split in [
                (2009, 7, 2, 254144, 4840033, 33, [3, 3, 5, 10, 11]),
                (2014, 15, 8, 534966, 5566616, 32, [2, 2, 5, 6, 16])]:
            row = data['elections'][f'ro:election:european-parliament:{year}']
            self.assertEqual(row['candidate_basis'], 'unverified')
            self.assertNotIn('candidates', row)
            self.assertIn(row['results']['source'], data['sources'])
            groups = row['results']['other_lists']
            self.assertEqual(len(groups), lists)
            self.assertEqual(len({g['name'] for g in groups}), lists)
            self.assertEqual({g['list_number'] for g in groups}, set(range(1, lists + 1)))
            self.assertEqual(row['results']['independents'], dict(votes=votes, candidates=independents, seats=1))
            self.assertEqual(row['valid_ballots'], valid)
            self.assertEqual(sum(g['votes'] for g in groups) + votes, valid)
            self.assertEqual(sum(g['seats'] for g in groups) + 1, seats)
            self.assertEqual(row['districts']['1']['elected_candidates'], seats)
            self.assertEqual(row['seats'], seats)
            elected = [g for g in groups if g['votes'] * 20 >= valid]
            self.assertEqual(sorted(g['seats'] for g in elected), split)
            last = min(Fraction(g['votes'], g['seats']) for g in elected)
            self.assertEqual(last, Fraction(1504218, 11) if year == 2009 else Fraction(2093234, 16))
            self.assertLess(max(Fraction(g['votes'], g['seats'] + 1) for g in elected), last)

    def test_european_list_results_1994_to_2019(self):
        for cc, year, lists, seats, candidates, votes in [
                ('dk', 1994, 10, 16, 183, 2079937), ('pt', 1994, 14, 25, None, 2949765),
                ('gr', 1994, 24, 25, None, 6532591), ('nl', 1994, 11, 31, 246, 4133557),
                ('fi', 1996, 15, 16, 207, 2249411),
                ('dk', 1999, 11, 16, 205, 1970276), ('fi', 1999, 11, 16, 140, 1242303),
                ('gr', 1999, 24, 25, None, 6428696), ('nl', 1999, 11, 31, 252, 3544408),
                ('pt', 1999, 11, 25, None, 3353951),
                ('cy', 2004, 9, 6, 59, 334268), ('mt', 2004, 7, 5, 27, 245722),
                ('dk', 2004, 9, 14, 142, 1894346), ('fi', 2004, 14, 14, 227, 1656584),
                ('gr', 2004, 23, 24, None, 6122632), ('nl', 2004, 15, 27, 276, 4765677),
                ('hu', 2004, 8, 24, None, 3075450), ('lt', 2004, 12, 13, 241, 1207070),
                ('lv', 2004, 16, 9, 245, 571364), ('sk', 2004, 17, 14, None, 701595),
                ('bg', 2009, 13, 17, 215, 2576442),
                ('cy', 2009, 8, 6, 47, 306325), ('dk', 2009, 9, 13, 102, 2342128),
                ('fi', 2009, 13, 13, 241, 1664831), ('gr', 2009, 27, 22, None, 5127896),
                ('hu', 2009, 8, 22, 330, 2896179), ('lt', 2009, 15, 12, 262, 550017),
                ('lv', 2009, 17, 8, 186, 777084), ('mt', 2009, 10, 5, 34, 248169),
                ('nl', 2009, 17, 25, 289, 4553864), ('se', 2009, 25, 18, 500, 3168546),
                ('sk', 2009, 16, 13, 184, 826782),
                ('bg', 2014, 21, 17, 313, 2239430), ('cy', 2014, 10, 6, 61, 258914), ('dk', 2014, 8, 13, 100, 2276694),
                ('fi', 2014, 14, 13, 251, 1728294), ('gr', 2014, 43, 21, 1298, 5715985),
                ('hr', 2014, 25, 11, 275, 921904),
                ('hu', 2014, 8, 21, 274, 2319493), ('lt', 2014, 10, 11, 215, 1144131), ('lv', 2014, 14, 8, 170, 440288),
                ('mt', 2014, 7, 6, 32, 251851), ('nl', 2014, 19, 26, 345, 4753746),
                ('se', 2014, 22, 20, 376, 3716778), ('sk', 2014, 29, 13, 332, 560603),
                ('at', 2019, 7, 18, 260, 3779764), ('bg', 2019, 21, 17, 318, 1954291),
                ('cy', 2019, 13, 6, 72, 280935),
                ('cz', 2019, 39, 21, 841, 2370765), ('dk', 2019, 10, 13, 135, 2758855),
                ('es', 2019, 32, 54, 1728, 22209330), ('fi', 2019, 17, 13, 269, 1830045),
                ('fr', 2019, 34, 74, 2686, 22655174), ('gr', 2019, 40, 21, 1195, 5656119),
                ('hr', 2019, 33, 11, 396, 1073954),
                ('hu', 2019, 9, 21, 291, 3470566), ('lt', 2019, 16, 11, 301, 1259954),
                ('lu', 2019, 10, 6, 60, 1256624), ('lv', 2019, 16, 8, 246, 470460),
                ('mt', 2019, 8, 6, 41, 260212), ('nl', 2019, 16, 26, 308, 5497813),
                ('pt', 2019, 17, 21, 357, 3078901), ('ro', 2019, 13, 32, 472, 9069822),
                ('se', 2019, 87, 20, 556, 4151470), ('si', 2019, 14, 8, 103, 482075),
                ('sk', 2019, 31, 13, 337, 985680)]:
            data = json.loads((ROOT / f'data/{cc}.json').read_text(encoding='utf-8'))
            row = data['elections'][f'{cc}:election:european-parliament:{year}']
            groups = row['results']['other_lists']
            self.assertEqual(len(groups), lists)
            self.assertEqual(len({g['name'] for g in groups}), lists)
            self.assertEqual(row['electoral_districts'], 1)
            if cc == 'dk' and year == 1994:
                self.assertEqual(row['election_date'], '1994-06-09')
                self.assertEqual([g['seats'] for g in groups], [3, 1, 3, 0, 1, 2, 2, 0, 4, 0])
                for alliance, total, won in [((1, 7), 199466, 1), ((2, 3, 8), 781617, 7), ((5, 6), 531422, 4)]:
                    self.assertEqual(sum(groups[i]['votes'] for i in alliance), total)
                    self.assertEqual(sum(groups[i]['seats'] for i in alliance), won)
            if cc == 'dk' and year == 1999:
                self.assertEqual(row['election_date'], '1999-06-10')
                self.assertEqual([g['seats'] for g in groups], [3, 1, 1, 0, 1, 3, 1, 1, 0, 5, 0])
            if cc == 'fi' and year == 1999:
                self.assertEqual([g['seats'] for g in groups], [3, 4, 4, 1, 2, 1, 1, 0, 0, 0, 0])
                self.assertIn('voters', {f['field'] for f in row['flags']})
            if cc == 'pt' and year in (1994, 1999):
                if year == 1994:
                    self.assertFalse(any('list_number' in g for g in groups))
                    self.assertEqual([g['seats'] for g in groups if g['seats']], [3, 3, 10, 9])
                else:
                    self.assertEqual({g['list_number'] for g in groups}, set(range(1, 13)) - {2})
                    self.assertEqual({g['list_number']: g['seats'] for g in groups if g['seats']},
                                     {6: 12, 7: 2, 9: 9, 10: 2})
                last = min(Fraction(g['votes'], g['seats']) for g in groups if g['seats'])
                self.assertLess(max(Fraction(g['votes'], g['seats'] + 1) for g in groups), last)
            if cc == 'nl' and year in (1994, 1999, 2004):
                self.assertEqual({g['list_number'] for g in groups}, set(range(1, lists + 1)))
                expected = {1994: {1: 10, 2: 8, 3: 6, 4: 4, 5: 2, 11: 1},
                            1999: {1: 9, 2: 6, 3: 6, 4: 2, 5: 3, 6: 4, 10: 1},
                            2004: {1: 7, 2: 7, 3: 4, 4: 2, 5: 2, 6: 1, 7: 2, 12: 2}}
                self.assertEqual({g['list_number']: g['seats'] for g in groups if g['seats']}, expected[year])
            if cc == 'lv' and year == 2004:
                self.assertEqual({g['list_number']: g['seats'] for g in groups if g['seats']},
                                 {2: 1, 5: 4, 6: 1, 12: 2, 13: 1})
            if cc == 'gr' and year in (1994, 1999, 2004, 2009):
                eligible = [g for g in groups if 100 * g['votes'] >= 3 * votes]
                first = votes // seats
                awarded = sum(g['votes'] // first for g in eligible)
                # Article 6(3) counts the unused votes of all lists for the second quota.
                second = (votes - first * awarded) // (seats - awarded + 1)
                self.assertEqual((first, second), {1994: (261303, 209045), 1999: (257147, 205721),
                                                   2004: (255109, 204090), 2009: (233086, 186469)}[year])
                awards = [g['votes'] // first + g['votes'] % first // second for g in eligible]
                order = sorted(range(len(eligible)), key=lambda i: eligible[i]['votes'] % first % second, reverse=True)
                for i in order[:seats - sum(awards)]:
                    awards[i] += 1
                self.assertEqual([g['seats'] for g in eligible], awards)
                if year in (1994, 1999):
                    other = row['results']['unclassified_nominations']
                    count = {1994: 25736, 1999: 56879}[year]
                    self.assertEqual(other, dict(votes=count, seats=0,
                                                 district_votes={'1': count}, district_seats={'1': 0}))
                    self.assertLess(100 * other['votes'], 3 * votes)
            if cc == 'lt' and year == 2004:
                eligible = {g['list_number']: g['votes'] for g in groups if 20 * g['votes'] >= row['voters']}
                quota = (sum(eligible.values()) + seats - 1) // seats
                self.assertEqual((eligible[6], quota), (68937, 82028))
                # Only lists with a whole seat could compete for the remaining seats in 2004.
                whole = {k: v // quota for k, v in eligible.items() if v >= quota}
                order = sorted(whole, key=lambda k: eligible[k] % quota, reverse=True)
                extra = order[:seats - sum(whole.values())]
                self.assertEqual(extra, [9, 3, 11])
                self.assertEqual({g['list_number']: g['seats'] for g in groups if g['seats']},
                                 {k: n + (k in extra) for k, n in whole.items()})
            if cc == 'cz':
                self.assertEqual({g['list_number'] for g in groups}, set(range(1, 41)) - {20})
            if cc == 'sk' and year == 2004:
                self.assertEqual(row['valid_envelopes'], 713308)
                self.assertEqual(sum(g['candidates'] for g in groups if g['seats']), 67)
                eligible = [g for g in groups if 20 * g['votes'] >= votes]
                quota = round(Fraction(sum(g['votes'] for g in eligible), seats + 1))
                self.assertEqual(quota, 37644)
                self.assertEqual([g['votes'] // quota for g in eligible], [g['seats'] for g in eligible])
            if cc == 'sk' and year == 2009:
                self.assertEqual({g['list_number'] for g in groups}, set(range(1, 18)) - {12})
                self.assertEqual(row['valid_envelopes'], 852517)
            if cc == 'cy' and year == 2004:
                quota = votes // seats
                eligible = [g for g in groups if 1000 * g['votes'] >= 18 * votes]
                order = sorted(eligible, key=lambda g: g['votes'] % quota, reverse=True)
                self.assertEqual((quota, len(order)), (55711, 6))
                self.assertEqual(order[2]['votes'] % quota - order[3]['votes'] % quota, 37)
                self.assertEqual([g['seats'] for g in groups],
                                 [g['votes'] // quota + (g in order[:3]) for g in groups])
            if cc in ('bg', 'cy', 'mt', 'ro'):
                people, votes_cast = {
                    'bg': {2009: (1, 8565), 2014: (3, 21213), 2019: (6, 73317)},
                    'cy': {2004: (7, 1678), 2009: (5, 3366), 2014: (8, 4193), 2019: (3, 1815)},
                    'mt': {2004: (5, 3624), 2009: (0, 0), 2014: (0, 0), 2019: (5, 2674)},
                    'ro': {2019: (3, 348831)},
                }[cc][year]
                self.assertEqual(row['results']['independents'], dict(candidates=people, votes=votes_cast, seats=0))
            district, = row['districts'].values()
            for key, total in [('seats', seats), ('candidates', candidates), ('votes', votes)]:
                if key == 'candidates' and total is None:
                    self.assertEqual(row['candidate_basis'], 'unverified')
                    self.assertNotIn('candidates', row)
                    self.assertNotIn('candidates', district)
                    continue
                if key == 'candidates' and cc == 'se':
                    if year in (2009, 2014):
                        self.assertEqual(row['candidate_basis'], 'list_entries')
                        self.assertEqual(sum(g[key] for g in groups), candidates)
                        self.assertEqual([g['votes'] for g in groups if not g[key]],
                                         [32, 13, 1130] if year == 2009 else [5618])
                    self.assertEqual(sum(g[key] for g in groups if g['seats']), {2009: 306, 2014: 296, 2019: 325}[year])
                else:
                    subtotal = sum(g[key] for g in groups) + row['results']['independents'][key]
                    if 'unclassified_nominations' in row['results']:
                        subtotal += row['results']['unclassified_nominations'][key]
                    self.assertEqual(subtotal, total)
                if key == 'votes' and cc == 'lu':
                    self.assertEqual(row['list_vote_target'], 'list_or_candidates')
                    self.assertLessEqual(total, 6 * row['valid_ballots'])
                    total = 218177
                if key == 'votes' and cc == 'es':
                    total += 216736  # Blank ballots count as valid.
                if key == 'votes' and cc == 'bg' and year in (2009, 2019):
                    # Adjust for the discrepancy and, in 2019, the separate no-choice votes.
                    total += -8 if year == 2009 else 61029 + 21
                    self.assertIn('valid_ballots', {f['field'] for f in row['flags']})
                field = 'valid_ballots' if key == 'votes' else key
                self.assertEqual(row[field], total)
                self.assertEqual(district['elected_candidates' if key == 'seats' else field], total)
            initial_seats = {'at': 2, 'dk': 3, 'fi': 2, 'hr': 3, 'ro': 8, 'se': 2, 'sk': 1}
            if year == 2019 and cc in initial_seats:
                seat = row['additional_seat']
                self.assertEqual(seat['effective_on'], '2020-02-01')
                self.assertTrue(set(seat['sources']) <= set(data['sources']))
                self.assertEqual([g['seats'] for g in groups if g['name'] == seat['other_list_name']],
                                 [initial_seats[cc]])
            else:
                self.assertNotIn('additional_seat', row)

    def test_latvian_2004_allocation_without_envelope_total(self):
        data = json.loads((ROOT / 'data/lv.json').read_text(encoding='utf-8'))
        key = 'lv:election:european-parliament:2004'
        row = data['elections'][key]
        self.assertEqual((row['turnout_denominator'], row['voters'], row['turnout_percent']), (1397736, 577879, 41.34))
        self.assertFalse({'valid_envelopes', 'invalid_ballots'} & row.keys())
        groups = row['results']['other_lists']
        self.assertEqual({g['list_number'] for g in groups}, set(range(1, 17)))
        seats = {2: 1, 5: 4, 6: 1, 12: 2, 13: 1}
        self.assertEqual({g['list_number']: g['seats'] for g in groups if g['seats']}, seats)
        for bound in (row['valid_ballots'], row['voters']):
            eligible = [g for g in groups if 20 * g['votes'] >= bound]
            self.assertEqual({g['list_number'] for g in eligible}, set(seats))
            ranked = sorted(((Fraction(g['votes'], 2 * n + 1), g['list_number'])
                             for g in eligible for n in range(g['candidates'])), reverse=True)
            self.assertEqual(ranked[8:10], [(Fraction(171859, 7), 5), (Fraction(113593, 5), 12)])
            winners = [number for _, number in ranked[:9]]
            self.assertEqual({k: winners.count(k) for k in seats}, seats)

        validator = Draft202012Validator(json.loads((ROOT / 'elections.schema.json').read_text(encoding='utf-8')))
        data['elections'] = {key: row}
        self.assertTrue(validator.is_valid(data))
        flags = row['flags']
        row['flags'] = [f for f in flags if f['field'] != 'valid_ballot_basis']
        self.assertFalse(validator.is_valid(data))
        data['elections'] = {'lv:election:assembly:2004': dict(row, flags=flags, assembly_id='lv:assembly:2004')}
        self.assertFalse(validator.is_valid(data))

    def test_turnout_without_participant_count_requires_evidence(self):
        validator = Draft202012Validator(json.loads((ROOT / 'elections.schema.json').read_text(encoding='utf-8')))
        data = json.loads((ROOT / 'data/it.json').read_text(encoding='utf-8'))
        row = data['elections']['it:election:european-parliament:2024']
        self.assertTrue(validator.is_valid(data))
        for missing in ('flags', 'turnout_percent', 'valid_ballots', 'results'):
            value = row.pop(missing)
            self.assertFalse(validator.is_valid(data))
            row[missing] = value
        for field in ('invalid_ballots', 'valid_envelopes', 'voters', 'turnout_denominator'):
            row[field] = 100
            self.assertFalse(validator.is_valid(data))
            del row[field]
        row.update(turnout_basis='all_registered', turnout_denominator=50000000)
        self.assertFalse(validator.is_valid(data))

    def test_two_day_parliamentary_polls(self):
        for cc, periods in [('fi', [('1966-03-20', '1966-03-21'), ('1970-03-15', '1970-03-16'),
                                   ('1972-01-02', '1972-01-03'),
                                   ('1975-09-21', '1975-09-22'), ('1979-03-18', '1979-03-19'),
                                   ('1983-03-20', '1983-03-21'), ('1987-03-15', '1987-03-16')]),
                            ('lv', [('1993-06-05', '1993-06-06'), ('1995-09-30', '1995-10-01')])]:
            data = json.loads((ROOT / f'data/{cc}.json').read_text(encoding='utf-8'))
            for start, end in periods:
                row = data['elections'][f'{cc}:election:parliament:{start[:4]}']
                self.assertEqual((row['election_date'], row['election_end_date']), (start, end))

    def test_finnish_worldwide_totals(self):
        data = json.loads((ROOT / 'data/fi.json').read_text(encoding='utf-8'))
        totals = (1038, 1284, 1295, 1347, 1370, 1331, 1917, 1911, 2083, 1925 + 68, 2029, 2004, 2315, 2146, 2468, 2424)
        for year, candidates in zip((1966, 1970, 1972, *range(1975, 2024, 4)), totals, strict=True):
            row = data['elections'][f'fi:election:parliament:{year}']
            self.assertEqual(row['turnout_basis'], 'all_registered')
            self.assertEqual(round(row['voters'] * 100 / row['turnout_denominator'], 1), row['turnout_percent'])
            self.assertEqual((row['candidates'], row['seats']), (candidates, 200))
            self.assertEqual(row['electoral_districts'], 15 if year < 2015 else 13)
        self.assertEqual(row['voters'], 3078010 + 32028)
        self.assertEqual(row['turnout_denominator'], 4277487 + 262950)

    def test_finnish_advance_voting_and_constituencies(self):
        data = json.loads((ROOT / 'data/fi.json').read_text(encoding='utf-8'))
        for year, polling, advance in [
                (1966, 5392, None), (1970, 5311, 170228), (1972, 5267, 162737), (1975, 5256, 280617),
                (1979, 5269, 298197), (1983, 5198, 357838), (1987, 5050, 454376),
                (1991, 4736, 1133506), (1995, 3731, 1217805), (1999, 3314, 1094283),
                (2003, None, 1044607 + 17410), (2007, 2611, 1213702 + 17063), (2011, 2361, 1319878 + 22894),
                (2015, 2142, 1363488 + 23470), (2019, 1943, 1555387 + 30721), (2023, 1808, 1730789 + 30887)]:
            row = data['elections'][f'fi:election:parliament:{year}']
            if advance is None:
                self.assertNotIn('advance_voting', row)
            else:
                self.assertIn(row['advance_voting']['source'], data['sources'])
                self.assertEqual(row['advance_voting']['total'], advance)
            self.assertEqual(row.get('voting_districts'), polling)
            if year == 2007:
                self.assertIn('advance_voting', {f['field'] for f in row['flags']})
            self.assertEqual(set(row['districts']), {f'{i:02}' for i in range(1, row['electoral_districts'] + 1)})
            districts = row['districts'].values()
            for field in ('turnout_denominator', 'voters', 'valid_ballots', 'candidates'):
                self.assertEqual(sum(d[field] for d in districts), row[field])
            self.assertEqual(sum(d['elected_candidates'] for d in districts), row['seats'])
            self.assertEqual(row['districts']['05']['elected_candidates'], 1)
            if year == 2015:
                self.assertEqual(row['districts']['04']['valid_ballots'], 122331)
                self.assertIn('districts', {f['field'] for f in row['flags']})

    def test_finnish_nomination_totals(self):
        data = json.loads((ROOT / 'data/fi.json').read_text(encoding='utf-8'))
        for year, party, joint, independent in [
                (2003, (18, 2002, 2778185, 199), (5, 18, 12031, 1), (1, 9, 1541, 0)),
                (2007, (18, 1983, 2758648, 199), (5, 15, 12080, 1), (1, 6, 508, 0)),
                (2011, (17, 2293, 2927808, 199), (3, 10, 10665, 1), (1, 12, 1098, 0)),
                (2015, (15, 2108, 2951731, 199), (3, 24, 14656, 1), (1, 14, 2075, 0)),
                (2019, (19, 2332, 2992334, 198), (17, 123, 82970, 2), (1, 13, 6612, 0)),
                (2023, (22, 2393, 3080434, 199), (5, 23, 14614, 1), (1, 8, 556, 0))]:
            row = data['elections'][f'fi:election:parliament:{year}']
            results = row['results']
            lists = results['other_lists']
            parties = [g for g in lists if g['kind'] == 'party']
            joint_lists = [g for g in lists if g['kind'] == 'joint_list']
            for subset, expected in [(parties, party), (joint_lists, joint), ([results['independents']], independent)]:
                totals = tuple(sum(g[k] for g in subset) for k in ('candidates', 'votes', 'seats'))
                self.assertEqual((len(subset), *totals), expected)
            if year == 2023:
                self.assertEqual(len({g['name'] for g in lists}), 27)
                for field, total in [('votes', 'valid_ballots'), ('candidates', 'candidates')]:
                    count = sum(g['district_' + field]['05'] for g in joint_lists)
                    self.assertEqual(count, row['districts']['05'][total])

    def test_finnish_combined_nominations(self):
        data = json.loads((ROOT / 'data/fi.json').read_text(encoding='utf-8'))
        schema = json.loads((ROOT / 'elections.schema.json').read_text(encoding='utf-8'))
        validator = Draft202012Validator(schema)
        for year, home, count, votes, seats in [
                (1966, None, 20, 18381, 1), (1970, None, 26, 10968, 1),
                (1972, None, 3, 7672, 1), (1975, None, 3, 9991, 1),
                (1979, None, 5, 9506, 1), (1983, None, 50, 68543, 4), (1987, None, 43, 27700, 1),
                (1991, 6509, 26, 21141, 1), (1995, 8559, 93, 32178, 1), (1999, 7847, 68, 21734, 1)]:
            row = data['elections'][f'fi:election:parliament:{year}']
            self.assertEqual(row.get('home_voting', {}).get('total'), home)
            results = row['results']
            other = [g for g in results['other_lists'] if g['kind'] != 'party']
            expected = {1983: [525207], 1987: [115988]}.get(year, [])
            self.assertEqual([g['votes'] for g in other], expected)
            self.assertTrue(all(g['kind'] == 'party_or_association' for g in other))
            group = results['combined_nominations']
            self.assertEqual((group['candidates'], group['votes'], group['seats']), (count, votes, seats))
            self.assertEqual(group['district_seats']['05'], 1)
            if year == 1979:
                self.assertEqual(results['district_votes_source'], 'https://otos.stat.fi/handle/123456789/17131')
                self.assertEqual(group['district_votes']['05'], 9286)
            if year == 1983:
                self.assertEqual({k for k, v in group['district_seats'].items() if v}, {'01', '02', '05', '15'})
        self.assertTrue(validator.is_valid(data))
        results['independents'] = group
        self.assertFalse(validator.is_valid(data))
        del results['independents']
        results['other_lists'][0]['kind'] = 'joint_list'
        self.assertFalse(validator.is_valid(data))

    def test_finnish_early_nominations(self):
        rows = json.loads((ROOT / 'data/fi.json').read_text(encoding='utf-8'))['elections']
        for year, count, votes in [(1966, 2, 6856 + 1), (1970, 4, 6857 + 1969),
                                   (1972, 3, 411 + 5189 + 2072), (1975, 2, 9482)]:
            row = rows[f'fi:election:parliament:{year}']
            self.assertIn('results', {f['field'] for f in row['flags']})
            group = row['results']['combined_nominations']
            self.assertEqual((group['district_candidates']['05'], group['district_votes']['05']), (count, votes))
            lists = {g['name']: g for g in row['results']['other_lists']}
            self.assertEqual(lists['Ruotsalainen Kansanpuolue']['district_seats']['05'], 0)
            if year == 1966:
                self.assertEqual(row['candidate_basis'], 'list_entries')
                self.assertEqual(row['candidates'], 1004 + 15 * 2 + 4)
                self.assertEqual(row['valid_ballots'], 2369885 + 161)
            if year == 1972:
                self.assertEqual(lists['Kansallinen Kokoomus']['district_votes']['04'], 31331)

    def test_finnish_1975_disputed_comparison_figures(self):
        data = json.loads((ROOT / 'data/fi.json').read_text(encoding='utf-8'))
        row = data['elections']['fi:election:parliament:1975']
        lists = {g['name']: g for g in row['results']['other_lists']}
        kok = 'Kansallinen Kokoomus'
        kesk = 'Keskustapuolue'
        lkp = 'Liberaalinen Kansanpuolue'
        skl = 'Suomen Kristillinen Liitto'
        skyp = 'Suomen Kansan Yhtenäisyyden Puolue'
        # Table 5 gives the electoral alliances. Table 14 gives the winning minima.
        for code, members, votes, seats, rank, minimum in [
                ('02', [kok, skyp], 60609, 5, 20, 11779),
                ('06', [kesk, lkp, skyp], 34138, 2, 14, 12235),
                ('07', [kok, skl, skyp], 52726, 4, 1, 11918),
                ('10', ['Suomen Maaseudun Puolue'], 12850, 1, 1, 10881),
                ('11', [kesk, lkp, skl], 31134, 3, 3, 9376)]:
            with self.subTest(district=code):
                self.assertEqual(sum(lists[m]['district_votes'][code] for m in members), votes)
                self.assertEqual(sum(lists[m]['district_seats'][code] for m in members), seats)
                self.assertGreaterEqual(Fraction(votes, seats), minimum)
                self.assertLess(Fraction(votes, seats + 1), minimum)
                self.assertEqual(Fraction(votes, rank) >= minimum, rank <= seats)

    def test_constituency_results(self):
        for cc, year, size in [('fi', 1966, 8), ('fi', 1970, 9), ('fi', 1972, 9), ('fi', 1975, 12),
                               ('fi', 1979, 12), ('fi', 1983, 9), ('fi', 1987, 12), ('fi', 1991, 17),
                               ('fi', 1995, 18), ('fi', 1999, 18), ('fi', 2003, 23), ('fi', 2007, 23),
                               ('fi', 2011, 20), ('fi', 2015, 18), ('fi', 2019, 36), ('fi', 2023, 27),
                               ('lv', 1993, 23), ('lv', 1995, 19), ('lv', 1998, 21), ('lv', 2002, 20), ('lv', 2006, 19),
                               ('lv', 2010, 13), ('lv', 2011, 13), ('lv', 2014, 13), ('lv', 2018, 16),
                               ('lv', 2022, 19), ('lv', 2026, 14)]:
            data = json.loads((ROOT / f'data/{cc}.json').read_text(encoding='utf-8'))
            row = data['elections'][f'{cc}:election:parliament:{year}']
            results = row['results']
            self.assertEqual(results['parties'], {})
            fields = [('votes', 'valid_ballots'), ('seats', 'elected_candidates')]
            district_only = cc == 'lv' and year in (1995, 1998)
            sources = ['source', 'district_votes_source']
            if (cc, year) != ('lv', 1993):
                fields.append(('candidates', 'candidates'))
                sources.append('district_candidates_source')
                if not district_only:
                    sources.append('candidates_source')
            for field in sources:
                self.assertIn(results[field], data['sources'])
            lists = results['other_lists']
            self.assertEqual(len(lists), size)
            groups = [*lists, results['combined_nominations' if cc == 'fi' and year < 2003 else 'independents']]
            # The Ministry counted three more votes in Satakunta than StatFin.
            vote_gap = 3 if (cc, year) == ('fi', 2015) else 0
            if vote_gap:
                self.assertIn('results', {f['field'] for f in row['flags']})
            if cc == 'lv':
                if year != 1993:
                    self.assertEqual([g['list_number'] for g in lists], list(range(1, size + 1)))
                if year == 2010:
                    self.assertIn('candidates', {f['field'] for f in row['flags']})
                    self.assertEqual(lists[12]['district_candidates']['4'], 12)
                    self.assertEqual((lists[12]['candidates'], lists[12]['seats']), (82, 0))
                if year == 1993:
                    self.assertTrue(all('candidates' not in g and 'district_candidates' not in g for g in groups))
                elif district_only:
                    self.assertTrue(all('candidates' not in g for g in groups))
                    self.assertEqual(sum(d['candidates'] for d in row['districts'].values()),
                                     1765 if year == 1995 else 1958)
                    if year == 1998:
                        self.assertEqual(lists[19]['votes'], 2088)
                else:
                    self.assertEqual(results['independents']['candidates'], 0)
                if year == 1993:
                    eligible = [g for g in lists if 25 * g['votes'] >= row['valid_ballots']]
                elif year == 1998:
                    # Decision 119 identifies the winning lists. The envelope count is unknown.
                    eligible = [g for g in lists if g['list_number'] in {4, 6, 7, 14, 15, 17}]
                else:
                    eligible = [g for g in lists if 20 * g['votes'] >= row['valid_envelopes']]
            for field, key in fields:
                total = 'seats' if field == 'seats' else key
                gap = vote_gap if field == 'votes' else 0
                if not district_only or field != 'candidates':
                    self.assertEqual(sum(g[field] for g in groups), row[total] + gap)
                for g in groups:
                    counts = g['district_' + field]
                    self.assertEqual(counts.keys(), row['districts'].keys())
                    if district_only and field == 'candidates':
                        self.assertTrue(all(n <= row['districts'][k]['allocated_seats'] for k, n in counts.items()))
                    elif cc == 'lv' and year <= 2006 and field == 'candidates':
                        # A nominee could stand for the same list in up to five constituencies.
                        self.assertLessEqual(max(counts.values()), g[field])
                        self.assertLessEqual(g[field], sum(counts.values()))
                    else:
                        self.assertEqual(sum(counts.values()), g[field])
            for code, district in row['districts'].items():
                present = [g['name'] for g in lists if g.get('district_candidates', g['district_votes'])[code]]
                self.assertEqual(len(present), len(set(present)))
                self.assertEqual(district['allocated_seats'], district['elected_candidates'])
                for field, key in fields:
                    gap = vote_gap if field == 'votes' and code == '04' else 0
                    self.assertEqual(sum(g['district_' + field][code] for g in groups), district[key] + gap)
                if cc == 'lv':
                    seats = district['allocated_seats']
                    ranked = sorted((Fraction(g['district_votes'][code], 2 * n + 1), g['name'])
                                    for g in eligible
                                    for n in range(g.get('district_candidates', {}).get(code, seats)))
                    self.assertGreater(ranked[-seats][0], ranked[-seats - 1][0])
                    allocated = [name for _, name in ranked[-seats:]]
                    for g in lists:
                        self.assertEqual(allocated.count(g['name']), g['district_seats'][code])

    def test_lithuanian_results_by_ballot(self):
        data = json.loads((ROOT / 'data/lt.json').read_text(encoding='utf-8'))
        list_seats = {
            1996: {'4': 9, '5': 10, '7': 11, '17': 7, '24': 33},
            2000: {'6': 8, '7': 18, '8': 16, '9': 28},
            2004: {'3': 5, '5': 22, '6': 16, '7': 11, '8': 9, '11': 7},
            2008: {'1': 10, '5': 18, '9': 13, '10': 8, '11': 5, '13': 11, '14': 5},
            2012: {'1': 7, '3': 17, '5': 13, '6': 7, '7': 5, '8': 15, '9': 6},
            2016: {'1': 13, '2': 20, '5': 5, '6': 19, '7': 8, '11': 5},
            2020: {'3': 8, '5': 23, '12': 6, '13': 16, '16': 9, '17': 8},
            2024: {'3': 18, '8': 6, '11': 8, '12': 14, '13': 17, '14': 7},
        }
        for year, size, both, first, second, independents in [
                (1996, 24, 767, (1373089, 1312595, 60494), (1003247, 961823, 41897), 4),
                (2000, 15, 582, (1538802, 1466214, 72585), None, 3),
                (2004, 15, 534, (1227648, 1160499, 67149), (1001104, 963032, 38072), 6),
                (2008, 16, 764, (1309767, 1228180, 81581), (835636, 800043, 35593), 4),
                (2012, 18, 923, (1369909, 1291973, 77936), (875681, 827726, 47955), 3),
                (2016, 14, 644, (1272734, 1199946, 72788), (916419, 883482, 32937), 5),
                (2020, 17, 728, (1174725, 1112903, 61822), (924409, 887742, 36667), 4),
                (2024, 15, 680, (1244050, 1197729, 46321), (878610, 846865, 31745), 2)]:
            row = data['elections'][f'lt:election:parliament:{year}']
            m = row['mixed_member']
            lists = m['list_results']
            districts = m['single_member_results']
            self.assertEqual(len(lists), size)
            seats = {k: g['seats'] for k, g in lists.items() if g['seats']}
            self.assertEqual(seats, list_seats[year])
            credited = sum(g['votes'] for g in lists.values())
            self.assertEqual(row['valid_ballots'] - credited, 73 if year == 2016 else 0)
            if year == 2016:
                self.assertIn('valid_ballots', {f['field'] for f in row['flags']})
                self.assertEqual({k for k, d in districts.items() if 'runoff' not in d}, {'3', '56', '57'})
            self.assertEqual(sum(g['seats'] for g in lists.values()), m['list_seats'])
            self.assertEqual(sum(g['candidates'] for g in lists.values()), m['list_candidates'])
            self.assertEqual(m['list_candidates'] + m['single_member_candidates'] - both, row['candidates'])
            self.assertEqual(set(districts), {str(n) for n in range(1, 72)})
            self.assertEqual(sum('independent' in d for d in districts.values()), independents)
            first_wins = {k for k, d in districts.items() if 'runoff' not in d
                          and ('winning_nomination' in d or 'independent' in d)}
            self.assertEqual(len(first_wins), m['first_round_seats'])
            if year == 1996:
                self.assertEqual(first_wins, {'40', '66'})
                self.assertEqual(m['list_number_basis'], 'source_order')
            if year == 2004:
                self.assertEqual(first_wins, {'33', '43', '56', '67', '68'})
                self.assertEqual(lists['12']['candidates'], 128)
            if year == 2008:
                self.assertEqual(first_wins, {'33', '56', '68'})
            if year == 2012:
                self.assertEqual(first_wins, {'43', '56', '68'})
            unfilled = {k: 'runoff' if 'runoff' in d else 'first_round'
                        for k, d in districts.items() if d.get('annulled') or d.get('failed')}
            self.assertEqual(unfilled, m.get('rerun', {}).get('districts', {}))
            for stage, expected in [('first_round', first), ('runoff', second)]:
                by_code = {k: d[stage] for k, d in districts.items() if stage in d}
                if expected is None:
                    self.assertNotIn(stage, m)
                    self.assertFalse(by_code)
                    continue
                rounds = by_code.values()
                gaps = {k: r['voters'] - r['valid_ballots'] - r['invalid_ballots'] for k, r in by_code.items()
                        if r['voters'] != r['valid_ballots'] + r['invalid_ballots']}
                if year == 1996 and stage == 'runoff':
                    self.assertEqual(gaps, {'41': -473})
                elif year == 2000:
                    self.assertEqual(gaps, {'35': 3})
                elif year == 2008 and stage == 'first_round':
                    self.assertEqual(gaps, {'5': -14, '13': 6, '20': -2, '55': 8, '58': 7, '59': 1})
                else:
                    self.assertEqual(gaps, {})
                if stage == 'runoff':
                    self.assertEqual(len(rounds), m['runoff']['electoral_districts'])
                    self.assertTrue(all(r['candidates'] == 2 for r in rounds))
                totals = tuple(sum(r[k] for r in rounds) for k in ('voters', 'valid_ballots', 'invalid_ballots'))
                self.assertEqual(totals, expected)
                source = row if stage == 'first_round' else m['runoff']
                roll = source['turnout_denominator']
                if stage == 'first_round' and year in (1996, 2000, 2004, 2008):
                    self.assertIn('mixed_member', {f['field'] for f in row['flags']})
                    roll = {1996: 2597714, 2000: 2626349, 2004: 2666199, 2008: 2696075}[year]
                self.assertEqual(sum(r['turnout_denominator'] for r in rounds), roll)
            self.assertEqual(sum(d['first_round']['candidates'] for d in districts.values()), m['single_member_candidates'])

    def test_turnout_failures_and_repeat_elections(self):
        data = json.loads((ROOT / 'data/lt.json').read_text(encoding='utf-8'))
        row = data['elections']['lt:election:parliament:1996']
        m = row['mixed_member']
        previous = m['single_member_results']
        self.assertEqual({k for k, d in previous.items() if d.get('failed')}, {'10', '56', '57', '58'})
        self.assertEqual(row['seats'] - len(m['rerun']['districts']), 137)
        repeats = [m['rerun'], *m['later_reruns']]
        self.assertEqual([r['election_date'] for r in repeats], ['1997-03-23', '1998-03-22', '1999-03-21'])
        self.assertEqual(m['rerun']['runoff_date'], '1997-04-13')
        for contest, totals in zip(repeats, [(59530, 56666, 2864), (25264, 24706, 558), (15399, 14808, 591)], strict=True):
            failed = {k: 'first_round' for k, d in previous.items() if d.get('failed')}
            self.assertEqual(contest['districts'], failed)
            current = contest['single_member_results']
            self.assertEqual(current.keys(), failed.keys())
            self.assertEqual({k for k, d in current.items() if d.get('failed')}, {'10', '57'})
            self.assertEqual(tuple(sum(d['first_round'][f] for d in current.values())
                                   for f in ('voters', 'valid_ballots', 'invalid_ballots')), totals)
            previous = current
        for contest in [m, *repeats]:
            for district in contest['single_member_results'].values():
                first = district['first_round']
                self.assertEqual(first['voters'] * 5 < first['turnout_denominator'] * 2, district.get('failed', False))
                self.assertEqual(first['voters'], first['valid_ballots'] + first['invalid_ballots'])
        runoff = m['rerun']['single_member_results']['58']['runoff']
        self.assertEqual((runoff['voters'], runoff['valid_ballots'], runoff['invalid_ballots']), (12933, 12482, 451))
        schema = json.loads((ROOT / 'elections.schema.json').read_text(encoding='utf-8'))
        validator = Draft202012Validator(schema)
        self.assertTrue(validator.is_valid(data))
        row['invalid_ballots'] = 67751
        self.assertFalse(validator.is_valid(data))
        del row['invalid_ballots']
        m['single_member_results']['10']['independent'] = True
        self.assertFalse(validator.is_valid(data))

    def test_annulled_districts_and_repeat_elections(self):
        data = json.loads((ROOT / 'data/lt.json').read_text(encoding='utf-8'))
        m = data['elections']['lt:election:parliament:2012']['mixed_member']
        repeats = m['rerun']['single_member_results']
        self.assertEqual(repeats.keys(), m['rerun']['districts'].keys())
        self.assertTrue(all('winning_nomination' in d for d in repeats.values()))
        fields = ('candidates', 'turnout_denominator', 'voters', 'valid_ballots', 'invalid_ballots')
        for stage, expected in [('first_round', (23, 70388, 23886, 23556, 330)),
                                ('runoff', (4, 70401, 19849, 19478, 371))]:
            self.assertEqual(tuple(sum(d[stage][k] for d in repeats.values()) for k in fields), expected)
        schema = json.loads((ROOT / 'elections.schema.json').read_text(encoding='utf-8'))
        validator = Draft202012Validator(schema)
        self.assertTrue(validator.is_valid(data))
        m['single_member_results']['48']['independent'] = True
        self.assertFalse(validator.is_valid(data))

    def test_lithuanian_ballots_and_runoff(self):
        data = json.loads((ROOT / 'data/lt.json').read_text(encoding='utf-8'))
        for year, candidates, runoff_count, pct in [(1996, (1352, 1240, 879), 65, 41.78),
                                                     (2000, (1271, 1151, 702), 0, None),
                                                     (2004, (1251, 1183, 602), 66, 40.26),
                                                     (2008, (1603, 1577, 790), 68, 32.37),
                                                     (2012, (1927, 1872, 978), 67, 35.91),
                                                     (2016, (1415, 1386, 673), 68, 38.10),
                                                     (2020, (1754, 1724, 758), 68, 39.24),
                                                     (2024, (1740, 1721, 699), 63, 41.41)]:
            row = data['elections'][f'lt:election:parliament:{year}']
            tiers = row['mixed_member']
            runoff = tiers.get('runoff')
            self.assertEqual(tiers['ballot_reference'], 'nationwide_list')
            self.assertEqual(round(row['voters'] * 100 / row['turnout_denominator'], 2), row['turnout_percent'])
            self.assertEqual(row['electoral_districts'], 1 + tiers['single_member_districts'])
            self.assertEqual(row['seats'], tiers['list_seats'] + tiers['single_member_districts'])
            self.assertEqual(row['candidate_basis'], 'stood' if year in (2000, 2004, 2008, 2016) else 'registered')
            unfilled = tiers.get('rerun', {}).get('districts', {})
            before_runoff = sum(stage == 'first_round' for stage in unfilled.values())
            self.assertEqual(tiers['first_round_seats'] + runoff_count + before_runoff, tiers['single_member_districts'])
            if year == 2012:
                self.assertEqual(unfilled, {'48': 'runoff', '52': 'first_round'})
                self.assertEqual(row['seats'] - len(unfilled), 139)
            if year in (1996, 2012):
                self.assertLess(runoff['election_date'], tiers['rerun']['election_date'])
                self.assertLess(tiers['rerun']['election_date'], tiers['rerun']['runoff_date'])
            else:
                self.assertNotIn('rerun', tiers)
            self.assertEqual((row['candidates'], tiers['list_candidates'], tiers['single_member_candidates']), candidates)
            if not runoff_count:
                self.assertNotIn('runoff', tiers)
                continue
            self.assertLess(row['election_date'], runoff['election_date'])
            self.assertEqual((runoff['electoral_districts'], runoff['turnout_percent']), (runoff_count, pct))
            self.assertEqual(round(runoff['voters'] * 100 / runoff['turnout_denominator'], 2), pct)
            if year == 2024:
                self.assertEqual((runoff['voters'], runoff['turnout_denominator']), (878610, 2121562))
                self.assertIn('mixed_member', {f['field'] for f in row['flags']})

    def test_latvian_national_return_1993(self):
        data = json.loads((ROOT / 'data/lv.json').read_text(encoding='utf-8'))
        row = data['elections']['lv:election:parliament:1993']
        self.assertEqual((row['voters'], row['valid_ballots'], row['candidates']), (1118316, 1118316, 879))
        self.assertEqual((row['turnout_basis'], row['turnout_percent']), ('unverified', 89.9))
        self.assertNotIn('turnout_denominator', row)
        self.assertEqual({k: d['allocated_seats'] for k, d in row['districts'].items()},
                         {'1': 24, '2': 26, '3': 20, '4': 14, '5': 16})
        self.assertEqual({k: d['valid_ballots'] for k, d in row['districts'].items()},
                         {'1': 275242, '2': 298346, '3': 211541, '4': 158439, '5': 174748})
        self.assertTrue(all('candidates' not in d for d in row['districts'].values()))
        results = row['results']
        self.assertIn(results['source'], data['sources'])
        lists = results['other_lists']
        self.assertEqual(len({g['name'] for g in lists}), len(lists))
        self.assertEqual(len(lists), 23)
        self.assertIn('https://www.vestnesis.lv/ta/id/235797', data['sources'])
        self.assertEqual([g['list_number'] for g in lists],
                         [22, 11, 19, 4, 21, 1, 15, 12, 23, 9, 14, 8, 6, 5, 13, 10, 3, 18, 20, 2, 17, 7, 16])
        self.assertEqual(sum(g['votes'] for g in lists), row['valid_ballots'])
        self.assertEqual(sum(g['seats'] for g in lists), row['seats'])
        self.assertEqual(row['seats'], 100)
        eligible = [g for g in lists if 25 * g['votes'] >= row['valid_ballots']]
        self.assertEqual([g['seats'] for g in eligible], [36, 15, 13, 12, 7, 6, 6, 5])
        self.assertEqual(eligible[-1]['votes'], 53303)
        schema = json.loads((ROOT / 'elections.schema.json').read_text(encoding='utf-8'))
        validator = Draft202012Validator(schema)
        self.assertTrue(validator.is_valid(data))
        row['invalid_ballots'] = 0
        self.assertFalse(validator.is_valid(data))
        del row['invalid_ballots']
        del row['results']
        self.assertFalse(validator.is_valid(data))

    def test_latvian_envelopes(self):
        data = json.loads((ROOT / 'data/lv.json').read_text(encoding='utf-8'))
        candidate_counts = {1995: 1007, 1998: 1081, 2002: 1019, 2006: 1024, 2010: 1234, 2011: 1092,
                            2014: 1156, 2018: 1461, 2022: 1829, 2026: 1428}
        for year, candidates in candidate_counts.items():
            precision = 3 if year == 2018 else 2
            row = data['elections'][f'lv:election:parliament:{year}']
            districts = row['districts'].values()
            self.assertEqual(len(districts), row['electoral_districts'])
            for field, since in [('valid_ballots', 1995), ('voters', 2011), ('turnout_denominator', 2014)]:
                if year >= since:
                    self.assertEqual(sum(d[field] for d in districts), row[field])
            if year not in (1995, 1998, 2010):
                self.assertEqual(sum(d['valid_envelopes'] for d in districts), row['valid_envelopes'])
                for d in districts:
                    self.assertLessEqual(d['valid_ballots'], d['valid_envelopes'])
                    if 'voters' in d:
                        self.assertLessEqual(d['valid_envelopes'], d['voters'])
            if year in (2002, 2006):
                multiplicities = {2002: (624, 156, 92, 50, 97), 2006: (604, 168, 86, 74, 92)}[year]
                self.assertEqual(sum(multiplicities), candidates)
                entries = sum(n * count for n, count in enumerate(multiplicities, start=1))
                self.assertEqual(sum(d['candidates'] for d in districts), entries)
            if year >= 2010:
                self.assertEqual(sum(d['candidates'] for d in districts), candidates)
            self.assertEqual(sum(d['allocated_seats'] for d in districts), row['seats'])
            if year == 1995:
                self.assertEqual((row['voters'], row['valid_envelopes'], row['valid_ballots']), (955392, 955392, 951007))
                self.assertEqual((row['turnout_basis'], row['turnout_percent']), ('unverified', 71.9))
                self.assertNotIn('turnout_denominator', row)
                self.assertIn('turnout_basis', {f['field'] for f in row['flags']})
            else:
                self.assertEqual(round(row['voters'] * 100 / row['turnout_denominator'], precision), row['turnout_percent'])
            self.assertEqual(row['candidates'], candidates)
        row = data['elections']['lv:election:parliament:2026']
        self.assertEqual(row['voters'] - row['valid_envelopes'], 2158)
        self.assertEqual(row['valid_envelopes'] - row['valid_ballots'], 10644)
        self.assertEqual((row['electoral_districts'], row['seats']), (5, 100))
