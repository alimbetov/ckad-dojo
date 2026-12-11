"""Finalized answer colors must follow canonical keys, not shuffled labels."""
import re
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from bank import load_bank
from engine import Store,score
from learning import revision
from answer_permutation import display_options,display_choices,canonical_choices
from app import question,results
from answer_review import answer_option_html
from usability import question_state, result_metrics, review_tools, spring_selection

class ReverseShuffle:
    def shuffle(self,keys):keys.reverse()

class AnswerReviewTests(unittest.TestCase):
    def test_result_filters_and_spring_selection(self):
        states=[question_state(True,True),question_state(False,True),question_state(False,False)]
        self.assertEqual(states,["correct","wrong","blank"])
        self.assertIn('Errors / Ошибки (1)',review_tools(states))
        self.assertIn('Unanswered / Пропущено (1)',review_tools(states))
        self.assertIn('metric-correct',result_metrics(states))
        from catalog import spring_seed
        seed=spring_seed()
        first=spring_selection(seed,[],"10","all")
        self.assertEqual(len(first),10)
        next_batch=spring_selection(seed,[{"finished":True,"questions":first}],"10","all")
        self.assertFalse({q["id"] for q in first}&{q["id"] for q in next_batch})
        self.assertTrue(all(q["module"]=="S04" for q in spring_selection(seed,[],"50","S04")))
        self.assertEqual(len(spring_selection(seed,[],"all","all")),len(seed))
        with self.assertRaises(ValueError):spring_selection(seed,[],"999","all")

    def test_four_states_and_safe_label(self):
        for correct,selected,state in ((True,True,"correct-selected"),(True,False,"correct-missed"),(False,True,"wrong-selected"),(False,False,"wrong-unselected")):
            html=answer_option_html("<A>","&lt;safe&gt;",correct,selected)
            self.assertIn(f'data-state="{state}"',html)
            self.assertIn(f'data-correct="{str(correct).lower()}"',html)
            self.assertIn(f'data-selected="{str(selected).lower()}"',html)
            self.assertIn("&lt;A&gt;",html);self.assertIn("&lt;safe&gt;",html)

    def test_shuffled_partial_and_unanswered(self):
        items,_=load_bank()
        q=next(q for q in items if len(q["correct"])==2 and len(q["options"])>=4)
        with tempfile.TemporaryDirectory() as tmp:
            store=Store(Path(tmp)/"db",lambda:1000)
            try:
                store.permutation_admission={q["id"]:revision(q)}
                with patch("answer_permutation.SystemRandom",return_value=ReverseShuffle()):
                    aid=store.start(0,[q])
                a=store.get(aid);snap=a["questions"][0]
                wrong=next(k for k in q["options"] if k not in q["correct"])
                chosen=[q["correct"][0],wrong]
                shown=display_choices(snap,chosen)
                store.save(aid,0,canonical_choices(snap,shown))
                active=question(store.get(aid),0,"token",1000)
                self.assertNotIn('class="review-option ',active)
                self.assertNotIn('data-correct="true"',active)
                store.finish(aid)
                final=store.get(aid)
                self.assertEqual(score(final)["correct"],0)
                html=results(final)
                for label,key,_ in display_options(snap):
                    state=("correct" if key in q["correct"] else "wrong")+("-selected" if key in chosen else "-missed" if key in q["correct"] else "-unselected")
                    self.assertRegex(html,rf'data-state="{state}"[^>]*><span class="review-letter">{label}\.</span>')
                blank=store.start(0,[q]);store.finish(blank)
                html=results(store.get(blank))
                self.assertEqual(html.count('data-state="correct-missed"'),2)
                self.assertNotIn('data-state="wrong-selected"',html)
            finally:store.close()
