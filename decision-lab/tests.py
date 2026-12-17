"""Independent model checks and regression checks on the published evidence."""
import unittest
import lab
import json
import numpy as np
from projects.dispatch.model import allocate
from projects.checkout.model import interval
from projects.policy.model import Assistant, POLICIES
from projects.roadmap.model import choose, feasible


class PortfolioTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = {p.parent.name: lab.load_case(p.parent)
                     for p in (lab.ROOT/'projects').glob('*/case.json')}

    def series(self, name, col=0):
        return np.array(self.cases[name]['values'])[:, col]

    def test_published_snapshot(self):
        items = json.loads((lab.ROOT/'data.js').read_text().split(' = ', 1)[1].strip()[:-1])
        self.assertEqual(len(items), 16)
        self.assertEqual({c['slug']: c for c in items}, self.cases)
        self.assertEqual(sum(c['featured'] for c in items), 5)
        for case in items:
            self.assertEqual(sum(c['role'] == case['role'] for c in items), 2)
            self.assertTrue(np.isfinite(case['values']).all())

    def test_transport_mass_balance(self):
        for pct in range(0, 101, 5):
            plan, baseline, optimum = allocate(pct)
            self.assertAlmostEqual(plan.sum(), 985)
            self.assertAlmostEqual(plan[-1].sum(), max(0, 985-840-420*(100-pct)//100))
            self.assertLessEqual(optimum, baseline)

    def test_coupon_holdout(self):
        self.assertGreater(self.series('uplift')[3], self.series('uplift', 2)[3])

    def test_policy_evidence(self):
        bot = Assistant()
        self.assertEqual(bot.ask('', 0)[0], None)
        self.assertEqual(bot.ask('refund payment bank processing', .6), (3, POLICIES[3][1]))
        self.assertTrue((np.diff(self.series('policy', 2)) >= 0).all())

    def test_experiment_symmetry(self):
        a = np.array([0, 0, 0, 1])
        b = 1-a
        np.testing.assert_allclose(interval(a, b), -interval(b, a)[[0, 2, 1]])

    def test_release_constraints(self):
        for weeks in range(25):
            self.assertTrue(feasible(choose(weeks), weeks))
        self.assertTrue((self.series('roadmap') >= self.series('roadmap', 1)).all())

    def test_refund_sensitivity(self):
        for col in range(3):
            self.assertTrue((np.diff(self.series('margin', col)) <= 0).all())

    def test_signal_conservation(self):
        self.assertTrue((self.series('signals') + self.series('signals', 2) == 12).all())

    def test_staffing(self):
        self.assertTrue((np.diff(self.series('queue', 1)) <= 0).all())

    def test_review_tradeoff(self):
        self.assertTrue((np.diff(self.series('invoices')) <= 0).all())
        self.assertEqual(self.series('invoices', 1)[0], 0)

    def test_forecast_width(self):
        self.assertTrue((np.diff(self.series('forecast', 1)) >= 0).all())

    def test_screening_budget(self):
        self.assertTrue((np.diff(self.series('delays')) >= 0).all())

    def test_digit_noise(self):
        self.assertGreater(self.series('vision')[0], self.series('vision')[-1])

    def test_bandit_baseline(self):
        self.assertEqual(np.ptp(self.series('bandit', 1)), 0)

    def test_launch_risk(self):
        self.assertTrue((self.series('launch', 1) <= self.series('launch')).all())

    def test_fill_rate(self):
        self.assertTrue((np.diff(self.series('inventory', 1)) >= 0).all())

    def test_eligibility_bias(self):
        self.assertTrue((self.series('cohorts') >= self.series('cohorts', 1)).all())


if __name__ == '__main__':
    unittest.main()
