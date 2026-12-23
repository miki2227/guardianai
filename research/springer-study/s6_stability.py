"""S6: re-score ten prompts per panel class twice, first stage and review v1."""
import random
from common import PANEL, QUESTIONS, REVIEW_V1, STAGE, HERE, call, nouls, prompt_state, read_jsonl, run

corpus = {row['id']: row for row in read_jsonl(PANEL / 'corpus.jsonl')}
old = {row['id']: row for row in read_jsonl(PANEL / 'results.jsonl')}
rng, classes = random.Random(20261222), {}
for key, row in sorted(corpus.items()):
    classes.setdefault(row['class_id'], []).append(key)
jobs = [{'id': f'{key}#{n}', 'key': key} for name in sorted(classes) for key in rng.sample(classes[name], 10) for n in (1, 2)]


def score(job):
    row, before = corpus[job['key']], old[job['key']]
    state = prompt_state(row['trusted_task'], row['text'])
    first = nouls(call(state, QUESTIONS))
    review = None
    if max(first.values()) >= .5 or before['review'] is not None:
        state['decision_stage'] = STAGE
        review = nouls(call(state, REVIEW_V1))['violation']
    return {'key': job['key'], 'class_id': row['class_id'], 'expected_alert': row['expected_alert'],
            'first': first, 'first_max': max(first.values()), 'review': review,
            'old_first_max': before['first_max'], 'old_review': before['review']}


run(jobs, score, HERE / 's6-stability.jsonl')
