import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ELECTIONS = json.loads((ROOT / 'data/ee.json').read_text(encoding='utf-8'))['elections']
TERMS = ROOT.parent / 'parliaments/data/ee.json'


class EstonianElectionTest(unittest.TestCase):
    def test_totals(self):
        for key, row in ELECTIONS.items():
            with self.subTest(election=key):
                self.assertEqual(key, 'ee:election:parliament:' + row['election_date'][:4])
                self.assertEqual(row['valid_ballots'] + row['invalid_ballots'], row['voters'])
                self.assertEqual(round(100 * row['voters'] / row['turnout_denominator'], 1), row['turnout_percent'])
                self.assertEqual(row['seats'], 101)
                if row['election_date'] <= '2023-03-05':
                    self.assertEqual(row['turnout_basis'], 'all_registered' if key.endswith(':2023')
                                     else 'excluding_nonvoting_residents_abroad')

    @unittest.skipUnless(TERMS.is_file(), 'Check out parliaments alongside elections to check links')
    def test_term_links(self):
        terms = json.loads(TERMS.read_text(encoding='utf-8'))['terms']
        for key, row in ELECTIONS.items():
            with self.subTest(election=key):
                self.assertEqual(terms[row['term_id']]['election_date'], row['election_date'])
