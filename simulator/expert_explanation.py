"""Bilingual editorial contract, not a semantic certification."""
FIELDS=("theory","rule","reasoning","distractors","example","transfer","reference")
def validate_expert(entry, option_keys):
    if set(entry)!={"en","ru"}:
        raise ValueError("Both languages required")
    for lang in ("en","ru"):
        e=entry[lang]
        if set(e)!=set(FIELDS):
            raise ValueError("Expert fields")
        for field in ("theory","rule","reasoning","example","reference"):
            if not isinstance(e[field],str) or not e[field].strip():
                raise ValueError(field)
        if set(e["distractors"])!=set(option_keys) or not all(isinstance(x,str) and x.strip() for x in e["distractors"].values()):
            raise ValueError("Every option requires individual reasoning")
        if set(e["transfer"])!={"question","answer"} or not all(isinstance(x,str) and x.strip() for x in e["transfer"].values()):
            raise ValueError("Transfer question and answer")
    return True
