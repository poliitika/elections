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

    def test_latvian_envelopes(self):
        data = json.loads((ROOT / 'data/lv.json').read_text(encoding='utf-8'))
        row = data['elections']['lv:election:parliament:2026']
        self.assertEqual(row['voters'] - row['valid_envelopes'], 2158)
        self.assertEqual(row['valid_envelopes'] - row['valid_ballots'], 10644)
        self.assertEqual(row['candidates'], sum([522, 347, 180, 172, 207]))
        self.assertEqual(round(row['voters'] * 100 / row['turnout_denominator'], 2), row['turnout_percent'])
        self.assertEqual((row['electoral_districts'], row['seats']), (5, 100))
