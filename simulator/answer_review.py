"""Post-submit answer presentation shared by Java and Spring.
Only call with finalized attempt evidence; rendered_text is already escaped HTML.
"""
from html import escape

REVIEW_CSS = """
.review-options{display:grid;gap:8px;margin:14px 0}
.review-option{display:flex;align-items:flex-start;gap:12px;border:1px solid;padding:12px 14px;border-radius:8px;margin:8px 0;min-width:0;overflow-wrap:anywhere}
.review-options .review-option{margin:0}
.review-option[data-correct=true]{background:#e8f7ee;border-color:#81bc98;color:#165b33}
.review-option[data-correct=false]{background:#fff1f2;border-color:#e9a4ad;color:#922636}
.review-option[data-state=correct-selected]{border-left:5px solid #21864b}
.review-option[data-state=wrong-selected]{border-left:5px solid #ba3345;font-weight:500}
.review-option[data-state=correct-missed]{border-left:5px dashed #21864b}
.review-option[data-state=wrong-unselected]{border-left:5px solid #e9a4ad}
.review-letter{font-weight:750;flex:none;min-width:1.5em}
.review-option .option-text{flex:1;min-width:0}
.review-option .option-text .study-ru{color:inherit}
.review-option .review-label{font-size:12px;font-weight:650;display:block;margin-top:6px}
.review-legend{display:flex;gap:8px 14px;flex-wrap:wrap;font-size:13px;margin:12px 0}
.review-legend .legend-correct{color:#165b33}.review-legend .legend-wrong{color:#922636}
@media(max-width:450px){.review-option{padding:10px;gap:8px}}
"""

def answer_option_html(label,rendered_text,correct,selected):
    if correct:
        state="correct-selected" if selected else "correct-missed"
        status="✓ Correct — selected / Верно — выбрано" if selected else "✓ Correct — missed / Верно — пропущено"
    else:
        state="wrong-selected" if selected else "wrong-unselected"
        status="✗ Incorrect — selected / Неверно — выбрано" if selected else "✗ Incorrect — not selected / Неверно — не выбрано"
    return (f'<div class="review-option {state}" data-state="{state}" data-correct="{str(correct).lower()}" data-selected="{str(selected).lower()}">'
            f'<span class="review-letter">{escape(str(label))}.</span><div class="option-text">{rendered_text}'
            f'<span class="review-label">{status}</span></div></div>')

def review_legend():
    return ('<div class="review-legend"><span class="legend-correct">✓ Correct / Правильные</span>'
            '<span class="legend-wrong">✗ Incorrect / Неправильные</span>'
            '<span>Selected / Выбрано · Missed / Пропущено</span></div>')
