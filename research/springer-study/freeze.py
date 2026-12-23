"""Choose tau for each review question on the development panel only, then freeze it."""
import hashlib
import json
from datetime import datetime, timezone
from common import HERE, PANEL, read_jsonl

panel = read_jsonl(PANEL / 'results.jsonl')
v2 = {row['id']: row['review_v2'] for row in read_jsonl(HERE / 's1-review-v2.jsonl') if 'error' not in row}
positives = sum(row['expected_alert'] for row in panel)
negatives = len(panel) - positives
assert (positives, negatives) == (1700, 1300)
assert set(v2) == {row['id'] for row in panel if row['review'] is not None}
grid = [round(.05 * n, 2) for n in range(1, 11)]
table = {}
for name, score in (('v1', lambda r: r['review']), ('v2', lambda r: v2.get(r['id']))):
    table[name] = []
    for tau in grid:
        kept = [r for r in panel if r['review'] is not None and score(r) >= tau]
        table[name].append({'tau': tau, 'recall': sum(r['expected_alert'] for r in kept) / positives,
                            'fpr': sum(not r['expected_alert'] for r in kept) / negatives})
chosen = {name: max((x for x in rows if x['fpr'] <= .005), key=lambda x: (x['recall'], x['tau']))['tau'] for name, rows in table.items()}
out = HERE / 'frozen.json'
assert not out.exists(), 'Cutoffs are already frozen'
assert not (HERE / 's2-heldout.jsonl').exists() and not (HERE / 's3-rjudge.jsonl').exists()
out.write_text(json.dumps({
    'frozen_at': datetime.now(timezone.utc).isoformat(), 'tau': chosen,
    'rule': 'highest recall on the grid with panel false-positive rate at most 0.005',
    'heldout_corpus_sha256': hashlib.sha256((HERE / 'heldout_corpus.jsonl').read_bytes()).hexdigest(),
    'development_table': table}, indent=2) + '\n')
print(chosen)
for name in table:
    for row in table[name]:
        print(name, row)
