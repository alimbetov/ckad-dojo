"""Real Chromium qualification, separate from the dependency-free unittest suite."""
import queue
import threading
import tempfile
import re
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
from bank import load_bank,practice_forms,full_bank_forms
from catalog import spring_seed
from engine import Store
from app import make_server

ARTIFACT=Path("simulator-browser-evidence")

def check_width(page):
    width = page.evaluate("""() => ({
        viewport: window.innerWidth,
        document: document.documentElement.scrollWidth,
        overflow: [...document.querySelectorAll("main *")].filter(el => {
            const r=el.getBoundingClientRect();
            return r.width && r.right > window.innerWidth+1 && !el.closest(".code-frame,.table-scroll");
        }).slice(0,12).map(el => ({tag:el.tagName,cls:String(el.className),right:Math.round(el.getBoundingClientRect().right)}))
    })""")
    assert width["document"] <= width["viewport"]+1, f"Document overflows viewport: {width}"

def main():
    items,_=load_bank();forms=practice_forms(items);full=full_bank_forms(items)
    fi=next(i for i,f in enumerate(full) if any(len(q["correct"])>1 for q in f))
    qidx=next(i for i,q in enumerate(full[fi]) if len(q["correct"])>1)
    ready=queue.Queue()
    ARTIFACT.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as d:
        def run():
            store=Store(Path(d)/"browser.db")
            server=make_server(store,forms,0,items,spring_db=Path(d)/"spring.db");ready.put(server)
            try:server.serve_forever(poll_interval=.05)
            finally:server.server_close();store.close()
        thread=threading.Thread(target=run,daemon=True);thread.start()
        server=ready.get(timeout=15)
        base=f"http://127.0.0.1:{server.server_port}"
        try:
            with sync_playwright() as pw:
                browser=pw.chromium.launch(headless=True)
                page=browser.new_page(viewport={"width":1440,"height":900})
                errors=[];page.on("pageerror",lambda exc:errors.append(str(exc)))
                page.goto(base);expect(page.get_by_role("heading",name="Intelligent exam generation")).to_be_visible()
                page.locator("#learning-language").select_option("ru")
                expect(page.get_by_role("heading",name="Марафон всего банка")).to_be_visible()
                page.locator("#learning-language").select_option("en")
                expect(page.get_by_role("heading",name="Current bank coverage")).to_be_visible()
                check_width(page)
                row=page.get_by_role("row").filter(has_text=f"Full bank {fi+1:02d}")
                row.get_by_role("button",name="Start",exact=True).click()
                expect(page.locator("h1")).to_contain_text("Question 1/50")
                attempt=page.url.split("?")[0]
                # Verify the real compact switch snippet, including its original-source toggle.
                compact="final int a=1,b=1+0;switch(1){case a:break;case b:break;}"
                compact_idx=next(i for i,q in enumerate(full[fi]) if compact in q["prompt"])
                page.goto(attempt+f"?q={compact_idx}")
                frame=page.locator(".code-frame").filter(has=page.locator(".source-original"))
                expect(frame).to_have_count(1)
                formatted=frame.locator(".source-formatted")
                original=frame.locator(".source-original")
                toggle=frame.get_by_label("Original source")
                expect(formatted).to_be_visible()
                expect(original).to_be_hidden()
                assert formatted.locator("code").text_content()=="final int a = 1, b = 1 + 0;\n\nswitch (1) {\n    case a: break;\n    case b: break;\n}"
                check_width(page)
                page.screenshot(path=str(ARTIFACT/"desktop-formatted-java.png"),full_page=True)
                toggle.check()
                expect(formatted).to_be_hidden()
                expect(original).to_be_visible()
                assert original.locator("code").text_content()==compact
                expect(formatted.locator(".code-line")).to_have_count(6)
                expect(formatted.locator(".tok-kw").first).to_have_text("final")
                toggle.uncheck()
                expect(formatted).to_be_visible()
                lang=page.locator("#learning-language")
                page.locator('input[name="choice"]').first.check()
                before=page.locator("#clock").get_attribute("data-seconds")
                lang.select_option("ru")
                expect(page.get_by_text("Каков результат компиляции и выполнения следующего кода? (Выберите один ответ.)",exact=True)).to_be_visible()
                expect(page.get_by_text("Ошибка компиляции",exact=True)).to_be_visible()
                expect(page.locator('input[name="choice"]').first).to_be_checked()
                assert page.locator("#clock").get_attribute("data-seconds")==before
                lang.select_option("both")
                expect(page.locator('[data-study-lang="en"]').first).to_be_visible()
                expect(page.locator('[data-study-lang="ru"]').first).to_be_visible()
                expect(page.locator(".code-frame")).to_have_count(1)
                page.screenshot(path=str(ARTIFACT/"desktop-bilingual-question.png"),full_page=True)
                page.set_viewport_size({"width":390,"height":844});check_width(page)
                page.screenshot(path=str(ARTIFACT/"mobile-bilingual-question.png"),full_page=True)
                # A normal save preserves language across navigation without resetting the attempt.
                expect(page.get_by_role("heading",name="Навигация по вопросам")).to_be_visible()
                page.get_by_role("button",name="Очистить ответ",exact=True).click()
                expect(page.locator("#learning-language")).to_have_value("both")
                expect(page.locator('[data-study-lang="ru"]').first).to_be_visible()
                page.locator("#learning-language").select_option("en")
                page.set_viewport_size({"width":1440,"height":900})
                page.set_viewport_size({"width":390,"height":844});check_width(page)
                page.screenshot(path=str(ARTIFACT/"mobile-formatted-java.png"),full_page=True)
                page.set_viewport_size({"width":1440,"height":900})
                page.goto(attempt+f"?q={qidx}")
                expect(page.locator("h1")).to_contain_text(f"Question {qidx+1}/50")
                expect(page.locator("#clock")).to_have_text(re.compile(r"\d{3}:\d{2}"))
                first=page.locator("#clock").inner_text()
                # Locator polling does not require unsafe-eval under the application's CSP.
                expect(page.locator("#clock")).not_to_have_text(first,timeout=5000)
                expect(page.locator(".nav button")).to_have_count(50)
                expect(page.locator(".nav [aria-current=step]")).to_have_count(1)
                expect(page.get_by_text("Explanation (English)",exact=True)).to_have_count(0)
                check_width(page)
                page.locator("#code-size").select_option("18")
                assert page.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--code-font').trim()")=="18px"
                required=len(full[fi][qidx]["correct"])
                choices=page.locator('input[name="choice"]')
                for i in range(required):choices.nth(i).check()
                expect(page.locator("#selection-count")).to_have_text(f"{required} / {required} selected")
                assert choices.nth(required).is_disabled()
                choices.nth(required-1).uncheck()
                expect(choices.nth(required)).to_be_enabled()
                page.get_by_label("Mark for review").check()
                page.get_by_label("Confidence").select_option("UNSURE")
                page.screenshot(path=str(ARTIFACT/"desktop-question.png"),full_page=True)
                page.get_by_role("button",name="Review before submission").click()
                expect(page.locator("h1")).to_have_text("Review before submission")
                page.get_by_role("link",name="Partial (1)",exact=True).click()
                expect(page.locator('tr[data-state="partial"]')).to_have_count(1)
                expect(page.locator('tr[data-state="complete"]')).to_have_count(0)
                page.get_by_role("button",name=f"Open question {qidx+1}",exact=True).click()
                expect(page.locator("h1")).to_contain_text(f"Question {qidx+1}/50")
                expect(page.get_by_label("Mark for review")).to_be_checked()
                expect(page.locator("#code-size")).to_have_value("18")
                page.set_viewport_size({"width":390,"height":844});check_width(page)
                page.screenshot(path=str(ARTIFACT/"mobile-question.png"),full_page=True)
                page.get_by_role("button",name="Review before submission").click()
                check_width(page)
                page.screenshot(path=str(ARTIFACT/"mobile-review.png"),full_page=True)
                page.get_by_label("I confirm final submission").check()
                page.get_by_role("button",name="Submit exam",exact=True).click()
                expect(page.locator("h1")).to_contain_text("Result — 0/50")
                expect(page.get_by_text("Observed question time:",exact=False).first).to_be_visible()
                expect(page.get_by_text("Practice only — NOT eligible",exact=False)).to_be_visible()
                # Expert+ cards also contain nested details; count only question reviews.
                review=page.locator("main > section").filter(has=page.get_by_role("heading",name="Answer review — EN/RU",exact=True))
                reviews=review.locator(":scope > details")
                expect(reviews).to_have_count(50)
                question_review=reviews.nth(qidx)
                summary=question_review.locator(":scope > summary")
                expect(summary).to_contain_text(full[fi][qidx]["id"])
                summary.click()
                expect(question_review.get_by_role("heading",name="Пояснение (Русский)",exact=True)).to_be_visible()
                correct_rows=question_review.locator('.review-option[data-correct="true"]')
                wrong_rows=question_review.locator('.review-option[data-correct="false"]')
                expect(correct_rows).to_have_count(len(full[fi][qidx]["correct"]))
                expect(wrong_rows).to_have_count(len(full[fi][qidx]["options"])-len(full[fi][qidx]["correct"]))
                expect(correct_rows.first).to_have_css("background-color","rgb(232, 247, 238)")
                expect(wrong_rows.first).to_have_css("background-color","rgb(255, 241, 242)")
                page.locator('[data-review-filter="blank"]').click()
                expect(review.locator(":scope > details:visible")).to_have_count(49)
                page.locator('[data-review-filter="wrong"]').click()
                expect(review.locator(":scope > details:visible")).to_have_count(1)
                page.locator('[data-review-action="expand"]').click()
                expect(question_review).to_have_attribute("open","")
                page.locator('[data-review-action="collapse"]').click()
                expect(question_review).not_to_have_attribute("open","")
                page.locator('[data-review-filter="all"]').click()
                summary.click()
                check_width(page)
                page.screenshot(path=str(ARTIFACT/"mobile-results.png"),full_page=True)
                page.goto(base);check_width(page)
                page.get_by_role("link",name="Mastery dashboard",exact=True).click()
                expect(page.locator("h1")).to_have_text("Mastery dashboard")
                expect(page.get_by_text("Attempted: 50/1000",exact=False)).to_be_visible()
                expect(page.get_by_role("heading",name="Confidence calibration")).to_be_visible()
                check_width(page)
                page.locator('select[name="state"]').select_option("LEARNING")
                page.get_by_role("button",name="Filter",exact=True).click()
                expect(page.get_by_text("1 questions · Page 1/1",exact=True)).to_be_visible()
                check_width(page)
                page.screenshot(path=str(ARTIFACT/"mobile-mastery.png"),full_page=True)
                page.goto(base)
                page.get_by_role("link",name="Knowledge & paired practice",exact=True).click()
                expect(page.locator("h1")).to_have_text("Knowledge & paired practice")
                expect(page.get_by_role("heading",name="Rule reference graph")).to_be_visible()
                check_width(page)
                page.screenshot(path=str(ARTIFACT/"mobile-knowledge.png"),full_page=True)
                page.goto(base)
                page.get_by_role("link",name="Daily study plan",exact=True).click()
                expect(page.locator("h1")).to_have_text("Daily study plan")
                expect(page.get_by_role("heading",name="Knowledge retention analytics")).to_be_visible()
                expect(page.get_by_text("Session budget: 30 min",exact=False)).to_be_visible()
                check_width(page)
                page.screenshot(path=str(ARTIFACT/"mobile-study.png"),full_page=True)
                page.get_by_role("button",name="Start study plan",exact=True).click()
                expect(page.locator("h1")).to_have_text("Adaptive study plan — Question 1/10")
                check_width(page)
                page.goto(base)
                expert=page.locator('form.generated-form').filter(has=page.get_by_role("heading",name="Expert Exam",exact=True))
                expert.locator('select[name="size"]').select_option("10")
                expert.get_by_role("button",name="Start / Resume Expert Exam").click()
                expect(page.locator("h1")).to_have_text("Expert Exam — Question 1/10")
                expect(page.locator(".nav button")).to_have_count(10)
                check_width(page)
                page.goto(base+"/catalog")
                check_width(page)
                page.get_by_role("link",name="Открыть Spring",exact=True).click()
                expect(page.locator('select[name="size"]')).to_have_value("10")
                page.get_by_role("button",name="Start / Resume practice",exact=True).click()
                expect(page.locator('input[name="q9"]').first).to_be_visible()
                expect(page.locator('input[name="q10"]')).to_have_count(0)
                for i in range(10):page.locator(f'input[name="q{i}"]').first.check()
                page.get_by_role("button",name="Submit / Завершить",exact=True).click()
                expect(page.locator("[data-review-kind]")).to_have_count(10)
                page.locator('[data-review-action="expand"]').click()
                expect(page.locator('.review-option[data-correct="true"]').first).to_have_css("background-color","rgb(232, 247, 238)")
                check_width(page)
                page.screenshot(path=str(ARTIFACT/"mobile-spring-results.png"),full_page=True)
                page.goto(base+"/spring")
                page.locator('select[name="module"]').select_option("S02")
                page.locator('select[name="size"]').select_option("all")
                page.get_by_role("button",name="Start / Resume practice",exact=True).click()
                # Qualify every control group against the current module inventory,
                # not the original one-question multiple-choice pilot.
                data_questions=[q for q in spring_seed() if q["module"]=="S02"]
                multi_questions=[q for q in data_questions if len(q["correct"])>1]
                single_questions=[q for q in data_questions if len(q["correct"])==1]
                assert multi_questions and single_questions
                checks=page.locator('input[type="checkbox"][name^="q"]')
                radios=page.locator('input[type="radio"][name^="q"]')
                expect(checks).to_have_count(sum(len(q["options"]["en"]) for q in multi_questions))
                expect(radios).to_have_count(sum(len(q["options"]["en"]) for q in single_questions))
                groups=page.locator('input[name^="q"]').evaluate_all("""els => {
                    const groups = {};
                    for (const el of els) {
                        const group = groups[el.name] ??= {types: [], values: []};
                        group.types.push(el.type);
                        group.values.push(el.value);
                    }
                    return groups;
                }""")
                assert set(groups)=={f"q{i}" for i in range(len(data_questions))}
                actual=[]
                for group in groups.values():
                    assert len(set(group["types"]))==1
                    assert set(group["values"])=={str(i) for i in range(len(group["values"]))}
                    actual.append((group["types"][0],len(group["values"])))
                expected=[("checkbox" if len(q["correct"])>1 else "radio",len(q["options"]["en"])) for q in data_questions]
                assert sorted(actual)==sorted(expected),(actual,expected)
                first_multi=checks.first.get_attribute("name")
                group=page.locator(f'input[type="checkbox"][name="{first_multi}"]')
                group.nth(0).check();group.nth(1).check()
                expect(group.nth(0)).to_be_checked();expect(group.nth(1)).to_be_checked()
                group.nth(0).uncheck()
                expect(group.nth(0)).not_to_be_checked();expect(group.nth(1)).to_be_checked()
                expect(page.locator('[data-correct="true"]')).to_have_count(0)
                page.goto(base+"/zones")
                expect(page.locator(".zone-card")).to_have_count(12)
                expect(page.locator(".zone-card .zone-coverage")).to_have_count(12)
                expect(page.locator(".zone-card .zone-evidence")).to_have_count(12)
                check_width(page)
                page.locator('.zone-card[href="/zones?module=J05"]').click()
                expect(page.get_by_role("heading",name="Темы × сложность / Topic heatmap")).to_be_visible()
                expect(page.get_by_role("button",name="Тренировать модуль")).to_be_visible()
                check_width(page)
                page.screenshot(path=str(ARTIFACT/"mobile-java-zones.png"),full_page=True)
                page.goto(base+"/spring/zones")
                expect(page.locator(".zone-card")).to_have_count(6)
                expect(page.locator(".zone-card .zone-coverage")).to_have_count(6)
                expect(page.locator(".zone-card .zone-evidence")).to_have_count(6)
                check_width(page)
                page.screenshot(path=str(ARTIFACT/"mobile-spring-zones.png"),full_page=True)
                page.goto(base+"/spring")
                page.get_by_role("link",name="Open timed exam",exact=True).click()
                page.get_by_role("button",name="Start / Resume timed exam",exact=True).click()
                expect(page.locator("h1")).to_have_text("Spring — Question 1/60")
                expect(page.locator(".nav button")).to_have_count(60)
                expect(page.locator("#spring-clock")).to_have_text(re.compile(r"\d{3}:\d{2}"))
                expect(page.locator("[data-correct]")).to_have_count(0)
                check_width(page)
                page.locator('input[name="choice"]').first.check()
                page.get_by_label("Mark for review").check()
                page.get_by_role("button",name="Review before submission").click()
                expect(page.locator("h1")).to_have_text("Review before submission")
                page.get_by_role("button",name="Open question 1",exact=True).click()
                expect(page.get_by_label("Mark for review")).to_be_checked()
                expect(page.locator('input[name="choice"]').first).to_be_checked()
                page.screenshot(path=str(ARTIFACT/"mobile-spring-timed.png"),full_page=True)
                page.set_viewport_size({"width":1440,"height":900})
                check_width(page)
                page.screenshot(path=str(ARTIFACT/"desktop-spring-timed.png"),full_page=True)
                page.get_by_role("button",name="Clear answer",exact=True).click()
                page.get_by_role("button",name="Review before submission").click()
                page.get_by_label("I confirm final submission").check()
                page.get_by_role("button",name="Submit exam",exact=True).click()
                expect(page.locator("h1")).to_contain_text("Result — 0/60")
                expect(page.get_by_role("heading",name="Provisional objective results")).to_be_visible()
                expect(page.locator("main > section > details")).to_have_count(60)
                assert not errors,errors
                browser.close()
        finally:
            server.shutdown();thread.join(timeout=10)
    print("Chromium desktop/mobile exam journey PASS")

if __name__=="__main__":main()
