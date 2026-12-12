"""Presentation regression vectors; no production DB or bank mutation."""
import unittest
from motivation_visual import BADGES,BOSSES,emblem,header
from motivation_labels import status,reason
from motivation_ux import reward
from motivation_achievements import ACHIEVEMENTS
from motivation_boss import DEFINITIONS

class MotivationVisualTests(unittest.TestCase):
    def test_distinct_emblem_inventory(self):
        self.assertEqual(set(BADGES),{a[0] for a in ACHIEVEMENTS})
        self.assertEqual(set(BOSSES),set(DEFINITIONS))
        self.assertEqual(len({path for _,path in BADGES.values()}),17)
        self.assertEqual(len({path for _,path in BOSSES.values()}),4)
        for code in BADGES:
            self.assertIn('data-emblem="'+code+'"',emblem(code))
        for code in BOSSES:
            self.assertIn('data-emblem="'+code+'"',emblem(code,boss=True))

    def test_reward_positive_net_and_zero(self):
        a={"id":"attempt","finished":10}
        xp={"balance":34}
        activity={"current_streak":2}
        daily={"day":{"day":"2026-12-12","goals":[]}}
        awards={"rank":{"title":"Java Explorer"},"earned":0,"total":17}
        html=reward(a,xp,activity,daily,awards,[{"points":40},{"points":-6}])
        self.assertIn('data-reward-positive="40" data-reward-net="34"',html)
        self.assertIn("34 XP",html)
        self.assertIn('data-reward-positive="0" data-reward-net="0"',reward(a,xp,activity,daily,awards,[]))
        with self.assertRaises(ValueError):
            reward(dict(a,finished=None),xp,activity,daily,awards,[])
        self.assertIn('<strong data-header-xp>34</strong>',header(xp,activity,awards))

    def test_russian_evidence_labels(self):
        self.assertEqual(status('ACTIVE'),'Активна (ACTIVE)')
        self.assertEqual(status('RECOVERED'),'Устранено (RECOVERED)')
        self.assertEqual(status('SPACED_2'),'Интервальное подтверждение 2 (SPACED_2)')
        self.assertEqual(status('FUTURE_CODE'),'FUTURE_CODE')
        self.assertIn('Дневной лимит',reason('Daily cap; First retained milestone'))
        self.assertEqual(reason('<operator note>'),'<operator note>')
