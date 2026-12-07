import json
from pathlib import Path
r=Path(__file__).parent;L=lambda p:json.loads((r/p).read_text());a=L('data/actors.json');c=L('data/claims.json');e=L('data/evidence.json');rs=L('data/relations.json');A={x['id'] for x in a};E={x['id'] for x in e};assert len(A)==len(a)
for x in c:assert x['subject_id'] in A and set(x['evidence_ids'])<=E
for x in rs:assert x['source_id'] in A and x['target_id'] in A and set(x['evidence_ids'])<=E
print(f'OK: {len(a)} entités, {len(c)} positions, {len(rs)} relations, {len(e)} preuves')

from datetime import date
s=L('data/sources.json');t=L('data/timeline.json');m=L('data/meta.json');ct=L('data/content.json')
tax=L('config/taxonomy.json');S={x['id'] for x in s}
for items in (c,e,rs,s,t):
 assert len({x['id'] for x in items})==len(items)
assert all(x['source_id'] in S for x in e)
assert len({x['actor_id'] for x in t})==len(t)
for x in t:
 assert x['actor_id'] in A and x['event_type']==tax['timeline']['event_type']
 assert set(x.get('evidence_ids',[]))<=E and set(x.get('source_ids',[]))<=S
 if x['status']=='confirmed':
  assert x['date']<=m['cutoff_date'] and x['source_ids'] and x['evidence_ids']
 else: assert x['status']=='undated' and x['date'] is None
assert len(m['vigilance'])==len(m['vigilance_evidence_ids'])
for x in ct['milestones']+ct['fact_sheet']+m['griefs']:
 assert x['evidence_ids'] and set(x['evidence_ids'])<=E
for ids in m['vigilance_evidence_ids']: assert ids and set(ids)<=E
print('OK : chronologie, jalons, références et vigilance')
