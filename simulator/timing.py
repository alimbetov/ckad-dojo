"""Server-issued view stamps and observed time analytics."""
import hmac
import hashlib
import math
from collections import defaultdict
from learning import revision

def view_stamp(a,index,now,secret):
    ts=format(now,".17g")
    message=f'{a["id"]}:{a["revision"]}:{index}:{ts}'
    return ts+"."+hmac.new(secret.encode(),message.encode(),hashlib.sha256).hexdigest()

def verify_view(a,index,expected,stamp,secret):
    ts,sep,mac=stamp.rpartition(".")
    if not sep:raise ValueError("Invalid view stamp")
    now=float(ts)
    if not math.isfinite(now):raise ValueError("Invalid view stamp")
    original={**a,"revision":expected}
    if not hmac.compare_digest(view_stamp(original,index,now,secret),stamp):
        raise ValueError("Invalid view stamp")
    return now

def timing_stats(items,history):
    current={(q["id"],revision(q)) for q in items}
    groups=defaultdict(lambda:[0,0.0])
    for a in history:
        if a["finished"] is None:continue
        for i,q in enumerate(a["questions"]):
            if (q["id"],revision(q)) not in current:continue
            value=a.get("observed_seconds",{}).get(str(i))
            if value is None:continue
            groups[q["module"]][0]+=1
            groups[q["module"]][1]+=value
    return dict(groups)
