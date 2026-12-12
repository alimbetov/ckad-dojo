"""Russian presentation labels for canonical motivation evidence.

Keys and stored records never change. Unknown operator-provided text is shown
as-is and escaped by the caller; it is not silently assigned a meaning.
"""
STATUS = {
    "ACTIVE":"Активна", "PAUSED":"На паузе", "COMPLETED":"Завершена", "ARCHIVED":"Архивирована",
    "UNRESOLVED":"Не устранено", "RECOVERING":"Восстановление", "RECOVERED":"Устранено",
    "REGRESSED":"Повторная ошибка", "REVIEW_DUE":"К повторению",
    "ALL_FRESH_IN_LOCAL_HISTORY":"Все новые по локальной истории",
    "MIXED":"Новые и повторные", "REPEATED":"Повторные",
    "SUBMITTED":"Отправлено", "TIME_EXPIRED":"Время истекло",
    "AUTHOR_FAMILY":"Авторское семейство", "AUTHORED_TOPIC":"Авторская тема", "UNMAPPED":"Без классификации",
    "FIRST_CORRECT":"Первый уверенный правильный ответ", "ERROR_RECOVERED":"Подтверждённое восстановление",
    "RETAINED":"Долгосрочное закрепление", "PUBLISHED_TRANSFER":"Перенос знаний", "CORRECTION":"Корректировка",
}
def status(code):
    if isinstance(code,str) and code.startswith("SPACED_") and code[7:].isdigit():
        return "Интервальное подтверждение "+code[7:]+" ("+code+")"
    if code in STATUS:
        return STATUS[code]+" ("+code+")"
    return str(code)

def reason(value):
    text=str(value)
    for source,translated in (
        ("Pre-activation baseline; ","До включения мотивации; "),
        ("Stale or unavailable revision; ","Устаревшая или недоступная редакция; "),
        ("Daily cap; ","Дневной лимит; "),
        ("First answered outcome; confident exact-set success required","Первый ответ: требуется уверенный точный набор вариантов"),
        ("Mastery due step ","Интервальное подтверждение, этап "),
        ("Two spaced confident recall advances after error","Два интервальных уверенных подтверждения после ошибки"),
        ("First retained milestone","Первое долгосрочное закрепление"),
        ("Published paired practice; first confident pair required","Опубликованная пара: требуется первое уверенное подтверждение"),
    ):
        text=text.replace(source,translated)
    return text
