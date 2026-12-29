import json
from pathlib import Path
import unittest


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
        polling_districts = {2015: 2142, 2019: 1943, 2023: 1808}
        for year, residents, abroad in [(2011, 1319878, 22894), (2015, 1363488, 23470),
                                        (2019, 1555387, 30721), (2023, 1730789, 30887)]:
            row = data['elections'][f'fi:election:parliament:{year}']
            self.assertIn(row['advance_voting']['source'], data['sources'])
            self.assertEqual(row['advance_voting']['total'], residents + abroad)
            if year == 2011:
                continue
            self.assertEqual(row['voting_districts'], polling_districts[year])
            self.assertEqual(set(row['districts']), {f'{i:02}' for i in range(1, 14)})
            districts = row['districts'].values()
            for field in ('turnout_denominator', 'voters', 'valid_ballots', 'candidates'):
                self.assertEqual(sum(d[field] for d in districts), row[field])
            self.assertEqual(sum(d['allocated_seats'] for d in districts), row['seats'])
            self.assertEqual(row['districts']['05']['allocated_seats'], 1)
            if year == 2015:
                self.assertEqual(row['districts']['04']['valid_ballots'], 122331)
                self.assertIn('districts', {f['field'] for f in row['flags']})

    def test_finnish_2023_results(self):
        data = json.loads((ROOT / 'data/fi.json').read_text(encoding='utf-8'))
        row = data['elections']['fi:election:parliament:2023']
        results = row['results']
        for field in ('source', 'candidates_source', 'district_votes_source', 'district_candidates_source'):
            self.assertIn(results[field], data['sources'])
        self.assertEqual(results['parties'], {})
        lists = results['other_lists']
        self.assertEqual(len({g['name'] for g in lists}), 27)
        parties = [g for g in lists if g['kind'] == 'party']
        joint = [g for g in lists if g['kind'] == 'joint_list']
        groups = [*lists, results['independents']]
        for subset, expected in [(parties, (22, 2393, 3080434, 199)), (joint, (5, 23, 14614, 1)),
                                 ([results['independents']], (1, 8, 556, 0))]:
            totals = tuple(sum(g[k] for g in subset) for k in ('candidates', 'votes', 'seats'))
            self.assertEqual((len(subset), *totals), expected)
        self.assertEqual(sum(g['seats'] for g in groups), row['seats'])
        for district in row['districts'].values():
            self.assertEqual(district['elected_candidates'], district['allocated_seats'])
        for field, total in [('votes', 'valid_ballots'), ('candidates', 'candidates')]:
            key = 'district_' + field
            for group in groups:
                self.assertEqual(group[key].keys(), row['districts'].keys())
                self.assertEqual(sum(group[key].values()), group[field])
            for code, district in row['districts'].items():
                self.assertEqual(sum(g[key][code] for g in groups), district[total])
            self.assertEqual(sum(g[key]['05'] for g in joint), row['districts']['05'][total])

    def test_lithuanian_ballots_and_runoff(self):
        data = json.loads((ROOT / 'data/lt.json').read_text(encoding='utf-8'))
        for year, candidates, runoff_count, pct in [(2012, (1927, 1872, 978), 67, 35.91),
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
            self.assertEqual(row['candidate_basis'], 'stood' if year == 2016 else 'registered')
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
            if year in (2011, 2026):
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
