"""Attempt-local display permutation; canonical identities remain unchanged.

The mapping is private until final review. Browser labels are not answer IDs.
"""
from copy import deepcopy
from secrets import SystemRandom

FIELD="display_to_canonical"

def permutation(q):
    keys=sorted(q["options"])
    mapping=q.get(FIELD)
    if mapping is None:
        return {k:k for k in keys}
    if not isinstance(mapping,dict) or set(mapping)!=set(keys) or set(mapping.values())!=set(keys):
        raise ValueError("Invalid answer permutation")
    return {k:mapping[k] for k in keys}

def snapshot(q,rng=None):
    if FIELD in q:
        raise ValueError("Cannot reshuffle an existing snapshot")
    result=deepcopy(q)
    labels=sorted(q["options"])
    if len(labels)<2:raise ValueError("Insufficient answer options")
    order=list(labels)
    (rng if rng is not None else SystemRandom()).shuffle(order)
    result[FIELD]=dict(zip(labels,order))
    return result

def display_options(q):
    return [(label,key,q["options"][key]) for label,key in permutation(q).items()]

def canonical_choices(q,labels):
    mapping=permutation(q)
    if len(labels)!=len(set(labels)) or not set(labels)<=mapping.keys():
        raise ValueError("Invalid display selections")
    return [mapping[label] for label in labels]

def display_choices(q,keys):
    mapping=permutation(q)
    if len(keys)!=len(set(keys)) or not set(keys)<=set(mapping.values()):
        raise ValueError("Invalid canonical selections")
    return [label for label,key in mapping.items() if key in keys]
