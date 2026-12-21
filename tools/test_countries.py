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
                    else:
                        self.assertEqual(row['valid_ballots'] + row['invalid_ballots'], row['voters'])
                    if ':election:parliament:' in key:
                        self.assertTrue(row['term_id'].startswith(cc + ':parliament:'))
                        if terms is not None:
                            self.assertEqual(terms[row['term_id']]['election_date'], row['election_date'])

    def test_finnish_worldwide_totals(self):
        data = json.loads((ROOT / 'data/fi.json').read_text(encoding='utf-8'))
        for year, candidates in zip(range(1987, 2024, 4), (1917, 1911, 2083, 1925 + 68, 2029, 2004, 2315, 2146, 2468, 2424)):
            row = data['elections'][f'fi:election:parliament:{year}']
            self.assertEqual(row['turnout_basis'], 'all_registered')
            self.assertEqual(round(row['voters'] * 100 / row['turnout_denominator'], 1), row['turnout_percent'])
            self.assertEqual((row['candidates'], row['seats']), (candidates, 200))
            self.assertEqual(row['electoral_districts'], 15 if year < 2015 else 13)
        self.assertEqual(row['voters'], 3078010 + 32028)
        self.assertEqual(row['turnout_denominator'], 4277487 + 262950)
        self.assertEqual(set(row['districts']), {f'{i:02}' for i in range(1, 14)})
        districts = row['districts'].values()
        for field in ('turnout_denominator', 'voters', 'valid_ballots', 'candidates'):
            self.assertEqual(sum(d[field] for d in districts), row[field])
        self.assertEqual(sum(d['allocated_seats'] for d in districts), row['seats'])
        self.assertEqual(row['districts']['05']['allocated_seats'], 1)

    def test_lithuanian_ballots_and_runoff(self):
        data = json.loads((ROOT / 'data/lt.json').read_text(encoding='utf-8'))
        for year, candidates, runoff_count, pct in [(2016, (1415, 1386, 673), 68, 38.10),
                                                     (2020, (1754, 1724, 758), 68, 39.24),
                                                     (2024, (1740, 1721, 699), 63, 41.31)]:
            row = data['elections'][f'lt:election:parliament:{year}']
            tiers = row['mixed_member']
            runoff = tiers['runoff']
            self.assertEqual(tiers['ballot_reference'], 'nationwide_list')
            self.assertEqual(round(row['voters'] * 100 / row['turnout_denominator'], 2), row['turnout_percent'])
            self.assertEqual(row['electoral_districts'], 1 + tiers['single_member_districts'])
            self.assertEqual(row['seats'], tiers['list_seats'] + tiers['single_member_districts'])
            self.assertEqual(tiers['first_round_seats'] + runoff_count, tiers['single_member_districts'])
            self.assertEqual((row['candidates'], tiers['list_candidates'], tiers['single_member_candidates']), candidates)
            self.assertLess(row['election_date'], runoff['election_date'])
            self.assertEqual((runoff['electoral_districts'], runoff['turnout_percent']), (runoff_count, pct))
            if year != 2024:
                self.assertEqual(round(runoff['voters'] * 100 / runoff['turnout_denominator'], 2), pct)

    def test_latvian_envelopes(self):
        data = json.loads((ROOT / 'data/lv.json').read_text(encoding='utf-8'))
        for year, candidates, precision in [(2010, 1234, 2), (2011, 1092, 2), (2014, 1156, 2),
                                             (2018, 1461, 3), (2022, 1829, 2), (2026, 1428, 2)]:
            row = data['elections'][f'lv:election:parliament:{year}']
            districts = row['districts'].values()
            self.assertEqual(len(districts), row['electoral_districts'])
            fields = ('turnout_denominator', 'voters', 'valid_envelopes', 'valid_ballots')
            for field in fields[{2010: 3, 2011: 1}.get(year, 0):]:
                self.assertEqual(sum(d[field] for d in districts), row[field])
            if year != 2010:
                for d in districts:
                    self.assertLessEqual(d['valid_ballots'], d['valid_envelopes'])
                    self.assertLessEqual(d['valid_envelopes'], d['voters'])
            if year in (2011, 2026):
                self.assertEqual(sum(d['candidates'] for d in districts), candidates)
            self.assertEqual(sum(d['allocated_seats'] for d in districts), row['seats'])
            self.assertEqual(round(row['voters'] * 100 / row['turnout_denominator'], precision), row['turnout_percent'])
            self.assertEqual(row['candidates'], candidates)
        row = data['elections']['lv:election:parliament:2026']
        self.assertEqual(row['voters'] - row['valid_envelopes'], 2158)
        self.assertEqual(row['valid_envelopes'] - row['valid_ballots'], 10644)
        self.assertEqual((row['electoral_districts'], row['seats']), (5, 100))
