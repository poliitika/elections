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
                    if 'valid_envelopes' in row:
                        self.assertNotIn('invalid_ballots', row)
                        self.assertLessEqual(row['valid_ballots'], row['valid_envelopes'])
                        self.assertLessEqual(row['valid_envelopes'], row['voters'])
                    elif key == 'lv:election:parliament:1998':
                        self.assertEqual(row['voters'] - row['valid_ballots'] - row['invalid_ballots'], 3803)
                        self.assertIn('invalid_ballots', {f['field'] for f in row['flags']})
                    elif key == 'lt:election:parliament:2008':
                        self.assertEqual(row['voters'] - row['valid_ballots'] - row['invalid_ballots'], 10)
                        self.assertIn('voters', {f['field'] for f in row['flags']})
                    elif key == 'ee:election:assembly:1919':
                        self.assertEqual(row['voters'] - row['valid_ballots'] - row['invalid_ballots'], 396)
                        self.assertIn('voters', {f['field'] for f in row['flags']})
                    else:
                        self.assertEqual(row['valid_ballots'] + row['invalid_ballots'], row['voters'])
                    if ':election:parliament:' in key:
                        self.assertTrue(row['term_id'].startswith(cc + ':parliament:'))
                        if terms is not None:
                            self.assertEqual(terms[row['term_id']]['election_date'], row['election_date'])

    def test_finnish_worldwide_totals(self):
        data = json.loads((ROOT / 'data/fi.json').read_text(encoding='utf-8'))
        totals = (1370, 1331, 1917, 1911, 2083, 1925 + 68, 2029, 2004, 2315, 2146, 2468, 2424)
        for year, candidates in zip(range(1979, 2024, 4), totals, strict=True):
            row = data['elections'][f'fi:election:parliament:{year}']
            self.assertEqual(row['turnout_basis'], 'all_registered')
            self.assertEqual(round(row['voters'] * 100 / row['turnout_denominator'], 1), row['turnout_percent'])
            self.assertEqual((row['candidates'], row['seats']), (candidates, 200))
            self.assertEqual(row['electoral_districts'], 15 if year < 2015 else 13)
        self.assertEqual(row['voters'], 3078010 + 32028)
        self.assertEqual(row['turnout_denominator'], 4277487 + 262950)

    def test_finnish_advance_voting_and_constituencies(self):
        data = json.loads((ROOT / 'data/fi.json').read_text(encoding='utf-8'))
        for year, polling, residents, abroad in [
                (2003, None, 1044607, 17410), (2007, 2611, 1213702, 17063), (2011, 2361, 1319878, 22894),
                (2015, 2142, 1363488, 23470), (2019, 1943, 1555387, 30721), (2023, 1808, 1730789, 30887)]:
            row = data['elections'][f'fi:election:parliament:{year}']
            self.assertIn(row['advance_voting']['source'], data['sources'])
            self.assertEqual(row['advance_voting']['total'], residents + abroad)
            self.assertEqual(row.get('voting_districts'), polling)
            if year == 2007:
                self.assertIn('advance_voting', {f['field'] for f in row['flags']})
            self.assertEqual(set(row['districts']), {f'{i:02}' for i in range(1, row['electoral_districts'] + 1)})
            districts = row['districts'].values()
            for field in ('turnout_denominator', 'voters', 'valid_ballots', 'candidates'):
                self.assertEqual(sum(d[field] for d in districts), row[field])
            self.assertEqual(sum(d['allocated_seats'] for d in districts), row['seats'])
            self.assertEqual(row['districts']['05']['allocated_seats'], 1)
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

    def test_constituency_results(self):
        for cc, year, size in [('fi', 2003, 23), ('fi', 2007, 23), ('fi', 2011, 20),
                               ('fi', 2015, 18), ('fi', 2019, 36), ('fi', 2023, 27),
                               ('lv', 2010, 13), ('lv', 2011, 13), ('lv', 2014, 13),
                               ('lv', 2018, 16), ('lv', 2022, 19), ('lv', 2026, 14)]:
            data = json.loads((ROOT / f'data/{cc}.json').read_text(encoding='utf-8'))
            row = data['elections'][f'{cc}:election:parliament:{year}']
            results = row['results']
            self.assertEqual(results['parties'], {})
            fields = [('votes', 'valid_ballots'), ('seats', 'allocated_seats')]
            sources = ['source', 'district_votes_source']
            if (cc, year) == ('lv', 2010):
                self.assertIn('candidates', {f['field'] for f in row['flags']})
            else:
                fields.append(('candidates', 'candidates'))
                sources.extend(['candidates_source', 'district_candidates_source'])
            for field in sources:
                self.assertIn(results[field], data['sources'])
            lists = results['other_lists']
            self.assertEqual(len(lists), size)
            groups = [*lists, results['independents']]
            # The Ministry counted three more votes in Satakunta than StatFin.
            vote_gap = 3 if (cc, year) == ('fi', 2015) else 0
            if vote_gap:
                self.assertIn('results', {f['field'] for f in row['flags']})
            if cc == 'lv':
                self.assertEqual([g['list_number'] for g in lists], list(range(1, size + 1)))
                if year == 2010:
                    self.assertTrue(all('candidates' not in g and 'district_candidates' not in g for g in groups))
                else:
                    self.assertEqual(results['independents']['candidates'], 0)
            for field, key in fields:
                total = 'seats' if field == 'seats' else key
                gap = vote_gap if field == 'votes' else 0
                self.assertEqual(sum(g[field] for g in groups), row[total] + gap)
                for g in groups:
                    counts = g['district_' + field]
                    self.assertEqual(counts.keys(), row['districts'].keys())
                    self.assertEqual(sum(counts.values()), g[field])
            for code, district in row['districts'].items():
                present = [g['name'] for g in lists if g.get('district_candidates', g['district_votes'])[code]]
                self.assertEqual(len(present), len(set(present)))
                self.assertEqual(district['allocated_seats'], district['elected_candidates'])
                for field, key in fields:
                    gap = vote_gap if field == 'votes' and code == '04' else 0
                    self.assertEqual(sum(g['district_' + field][code] for g in groups), district[key] + gap)
                if cc == 'lv':
                    # The 5% threshold uses valid envelopes nationwide.
                    seats = district['allocated_seats']
                    ranked = sorted((Fraction(g['district_votes'][code], 2 * n + 1), g['list_number'])
                                    for g in lists if 20 * g['votes'] >= row['valid_envelopes']
                                    for n in range(seats))
                    self.assertGreater(ranked[-seats][0], ranked[-seats - 1][0])
                    allocated = [number for _, number in ranked[-seats:]]
                    for g in lists:
                        self.assertEqual(allocated.count(g['list_number']), g['district_seats'][code])

    def test_lithuanian_results_by_ballot(self):
        data = json.loads((ROOT / 'data/lt.json').read_text(encoding='utf-8'))
        list_seats = {
            2004: {'3': 5, '5': 22, '6': 16, '7': 11, '8': 9, '11': 7},
            2008: {'1': 10, '5': 18, '9': 13, '10': 8, '11': 5, '13': 11, '14': 5},
            2012: {'1': 7, '3': 17, '5': 13, '6': 7, '7': 5, '8': 15, '9': 6},
            2016: {'1': 13, '2': 20, '5': 5, '6': 19, '7': 8, '11': 5},
            2020: {'3': 8, '5': 23, '12': 6, '13': 16, '16': 9, '17': 8},
            2024: {'3': 18, '8': 6, '11': 8, '12': 14, '13': 17, '14': 7},
        }
        for year, size, both, first, second, independents in [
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
            first_wins = {k for k, d in districts.items() if 'runoff' not in d and 'annulled' not in d}
            self.assertEqual(len(first_wins), m['first_round_seats'])
            if year == 2004:
                self.assertEqual(first_wins, {'33', '43', '56', '67', '68'})
                self.assertEqual(lists['12']['candidates'], 128)
            if year == 2008:
                self.assertEqual(first_wins, {'33', '56', '68'})
            if year == 2012:
                self.assertEqual(first_wins, {'43', '56', '68'})
            annulled = {k: 'runoff' if 'runoff' in d else 'first_round'
                        for k, d in districts.items() if d.get('annulled')}
            self.assertEqual(annulled, m.get('rerun', {}).get('districts', {}))
            for stage, expected in [('first_round', first), ('runoff', second)]:
                by_code = {k: d[stage] for k, d in districts.items() if stage in d}
                rounds = by_code.values()
                gaps = {k: r['voters'] - r['valid_ballots'] - r['invalid_ballots'] for k, r in by_code.items()
                        if r['voters'] != r['valid_ballots'] + r['invalid_ballots']}
                if year == 2008 and stage == 'first_round':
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
                if stage == 'first_round' and year in (2004, 2008):
                    self.assertIn('mixed_member', {f['field'] for f in row['flags']})
                    roll = {2004: 2666199, 2008: 2696075}[year]
                self.assertEqual(sum(r['turnout_denominator'] for r in rounds), roll)
            self.assertEqual(sum(d['first_round']['candidates'] for d in districts.values()), m['single_member_candidates'])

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
        for year, candidates, runoff_count, pct in [(2004, (1251, 1183, 602), 66, 40.26),
                                                     (2008, (1603, 1577, 790), 68, 32.37),
                                                     (2012, (1927, 1872, 978), 67, 35.91),
                                                     (2016, (1415, 1386, 673), 68, 38.10),
                                                     (2020, (1754, 1724, 758), 68, 39.24),
                                                     (2024, (1740, 1721, 699), 63, 41.41)]:
            row = data['elections'][f'lt:election:parliament:{year}']
            tiers = row['mixed_member']
            runoff = tiers['runoff']
            self.assertEqual(tiers['ballot_reference'], 'nationwide_list')
            self.assertEqual(round(row['voters'] * 100 / row['turnout_denominator'], 2), row['turnout_percent'])
            self.assertEqual(row['electoral_districts'], 1 + tiers['single_member_districts'])
            self.assertEqual(row['seats'], tiers['list_seats'] + tiers['single_member_districts'])
            self.assertEqual(row['candidate_basis'], 'stood' if year in (2004, 2008, 2016) else 'registered')
            annulled = tiers.get('rerun', {}).get('districts', {})
            before_runoff = sum(stage == 'first_round' for stage in annulled.values())
            self.assertEqual(tiers['first_round_seats'] + runoff_count + before_runoff, tiers['single_member_districts'])
            if year == 2012:
                self.assertEqual(annulled, {'48': 'runoff', '52': 'first_round'})
                self.assertEqual(row['seats'] - len(annulled), 139)
                self.assertLess(runoff['election_date'], tiers['rerun']['election_date'])
                self.assertLess(tiers['rerun']['election_date'], tiers['rerun']['runoff_date'])
            else:
                self.assertNotIn('rerun', tiers)
            self.assertEqual((row['candidates'], tiers['list_candidates'], tiers['single_member_candidates']), candidates)
            self.assertLess(row['election_date'], runoff['election_date'])
            self.assertEqual((runoff['electoral_districts'], runoff['turnout_percent']), (runoff_count, pct))
            self.assertEqual(round(runoff['voters'] * 100 / runoff['turnout_denominator'], 2), pct)
            if year == 2024:
                self.assertEqual((runoff['voters'], runoff['turnout_denominator']), (878610, 2121562))
                self.assertIn('mixed_member', {f['field'] for f in row['flags']})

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
                self.assertGreater(sum(d['candidates'] for d in districts), candidates)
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
