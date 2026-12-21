import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = json.loads((ROOT / 'data/ee.json').read_text(encoding='utf-8'))
ELECTIONS = SNAPSHOT['elections']
PARTIES = ROOT.parent / 'parties/data/ee.json'
TERMS = ROOT.parent / 'parliaments/data/ee.json'


class EstonianElectionTest(unittest.TestCase):
    def test_totals(self):
        for key, row in ELECTIONS.items():
            with self.subTest(election=key):
                self.assertEqual(key, 'ee:election:parliament:' + row['election_date'][:4])
                self.assertEqual(row['valid_ballots'] + row['invalid_ballots'], row['voters'])
                self.assertEqual(round(100 * row['voters'] / row['turnout_denominator'], 1), row['turnout_percent'])
                self.assertEqual(row['seats'], 101)
                self.assertEqual(sum(row['mandates_by_type'].values()), row['seats'])
                if row['election_date'] <= '2023-03-05':
                    self.assertEqual(row['turnout_basis'], 'all_registered' if key.endswith(':2023')
                                     else 'excluding_nonvoting_residents_abroad')

    def test_districts(self):
        for key, row in ELECTIONS.items():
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
                for district in districts.values():
                    if 'candidates' in district:
                        self.assertLessEqual(district['elected_candidates'], district['candidates'])
                if key.endswith(':2023'):
                    self.assertEqual(districts['1']['allocated_seats'], 10)
                    self.assertEqual(districts['1']['elected_candidates'], 13)
                self.assertEqual(sum(d['valid_ballots'] for d in districts.values()), row['valid_ballots'])
                candidates = [d['candidates'] for d in districts.values() if 'candidates' in d]
                if candidates or key.endswith((':2011', ':2023')):
                    self.assertEqual(len(candidates), count)
                    self.assertEqual(sum(candidates), row['candidates'])

    def test_results(self):
        # National archive: lists, electoral alliances, lists winning seats.
        expected = {
            1992: (17, 8, 9), 1995: (16, 7, 7), 1999: (12, 0, 7),
            2003: (11, 0, 6), 2007: (11, 0, 6), 2011: (9, 0, 4),
            2015: (10, 0, 6), 2019: (10, 0, 5), 2023: (9, 0, 6),
        }
        for year, counts in expected.items():
            with self.subTest(year=year):
                row = ELECTIONS[f'ee:election:parliament:{year}']
                results = row['results']
                self.assertIn(results['source'], SNAPSHOT['sources'])
                lists = [*results['parties'].values(), *results.get('other_lists', [])]
                self.assertEqual(len({r['name'] for r in lists}), len(lists))
                self.assertEqual((len(lists), sum(r.get('kind') == 'alliance' for r in lists),
                                  sum(r['seats'] > 0 for r in lists)), counts)
                totals = [*lists, results['independents']]
                self.assertIn(results['candidates_source'], SNAPSHOT['sources'])
                self.assertEqual(sum(r['candidates'] for r in totals), row['candidates'])
                self.assertIn(results['district_votes_source'], SNAPSHOT['sources'])
                for result in totals:
                    self.assertLessEqual(result['seats'], result['candidates'])
                    self.assertEqual(result['district_votes'].keys(), row['districts'].keys())
                    self.assertEqual(sum(result['district_votes'].values()), result['votes'])
                for number, district in row['districts'].items():
                    votes = sum(r['district_votes'][number] for r in totals)
                    self.assertEqual(votes, district['valid_ballots'], number)
                self.assertEqual(sum(r['votes'] for r in totals), row['valid_ballots'])
                self.assertEqual(sum(r['seats'] for r in totals), row['seats'])

    def test_internet_voting(self):
        expected = {2007: 30243, 2011: 140764, 2015: 176328, 2019: 247041, 2023: 312181}
        for key, row in ELECTIONS.items():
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
                if year == 2011:
                    self.assertEqual(online['invalid_in_cancelled'], 1)
                    self.assertNotIn('invalid_ballots', online)
                if year in expected:
                    self.assertEqual(online['valid_ballots'], expected[year])
                self.assertEqual(sum(g['internet_votes'] for g in groups), online['valid_ballots'])
                for group in groups:
                    self.assertLessEqual(group['internet_votes'], group['votes'])

    def test_district_candidates_by_list(self):
        for key, row in ELECTIONS.items():
            results = row['results']
            groups = [*results['parties'].values(), *results.get('other_lists', []), results['independents']]
            with self.subTest(election=key):
                if 'district_candidates_source' not in results:
                    self.assertFalse(any('district_candidates' in group for group in groups))
                    self.assertFalse(key.endswith(':2023'))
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
            if 'results' in row:
                with self.subTest(election=key):
                    for party_id in row['results']['parties']:
                        party = parties[party_id]
                        if 'registered_on' in party:
                            self.assertLessEqual(party['registered_on'], row['election_date'], party_id)
                        if 'deregistered_on' in party:
                            self.assertLess(row['election_date'], party['deregistered_on'], party_id)

    @unittest.skipUnless(TERMS.is_file(), 'Check out parliaments alongside elections to check links')
    def test_term_links(self):
        terms = json.loads(TERMS.read_text(encoding='utf-8'))['terms']
        for key, row in ELECTIONS.items():
            with self.subTest(election=key):
                self.assertEqual(terms[row['term_id']]['election_date'], row['election_date'])
