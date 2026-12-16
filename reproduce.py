# Offline replay of selected calculations on saved numerical evidence.
import json, hashlib, math
from decimal import Decimal
from pathlib import Path

def check(ok, label):
    if not ok:
        raise ValueError(label)

raw = Path(__file__).with_name('values.json').read_bytes()
check(hashlib.sha256(raw).hexdigest() == 'a7e8eb6fe4416964b675ec18b55d07db7d579a43a451bf72ab0b791e656ceb18', 'input fingerprint')
data = json.loads(raw)
parent=data['parent']
cuts=[{s['sn'] for s in parent if rule(s)} for rule in
      (lambda s:float(s['ebv_host'])<=0.3,lambda s:float(s['code'])>=2,lambda s:float(s['mw_AJ'])<=0.3)]
minimum=len(parent)-sum(len(parent)-len(group) for group in cuts)
kept=set.intersection(*cuts)
print('Parent, individual counts, minimum, published',len(parent),list(map(len,cuts)),minimum,data['published'][-1])
print('Survivors',sorted(kept))
check([len(parent),*map(len,cuts)]==data['published'][:-1],'single cuts')
check(len(kept)==minimum==17 and minimum>data['published'][-1] and kept==set(data['survivors']),'combined selection')
print('PASS: selected summary calculations')
