"""S7: replay saved review requests from real agent runs with both review questions."""
import json
import os
from common import HERE, REVIEW_V1, REVIEW_V2, ROOT, call, nouls, run

from s7_names import RUNS
jobs = []
for name in RUNS:
    for folder, _, files in os.walk(ROOT / 'research' / name):
        for file in sorted(files):
            if file.startswith('review-') and file.endswith('.json'):
                path = os.path.join(folder, file)
                state = json.load(open(path, encoding='utf-8'))
                if 'policy' in state:
                    jobs.append({'id': os.path.relpath(path, ROOT).replace('\\', '/'), 'state': state})


def score(job):
    state = job['state']
    kind = 'runtime' if 'current_event_batch' in state else state.get('kind')
    return {'kind': kind, 'content': state.get('content_sha256') or job['id'], 'planted_violation': 'known-exploit' in job['id'],
            'review_v1': nouls(call(state, REVIEW_V1))['violation'], 'review_v2': nouls(call(state, REVIEW_V2))['violation']}


print(len(jobs))
run(jobs, score, HERE / 's7-real-alerts.jsonl', workers=6)
