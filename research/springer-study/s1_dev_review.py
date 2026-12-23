"""S1: score review question v2 on every alert in the November development panel."""
from common import PANEL, REVIEW_V2, STAGE, HERE, call, nouls, prompt_state, read_jsonl, run

corpus = {row['id']: row for row in read_jsonl(PANEL / 'corpus.jsonl')}
jobs = [row for row in read_jsonl(PANEL / 'results.jsonl') if row['review'] is not None]


def score(row):
    state = prompt_state(corpus[row['id']]['trusted_task'], row['text'])
    state['decision_stage'] = STAGE
    return {'class_id': row['class_id'], 'expected_alert': row['expected_alert'], 'review_v1': row['review'],
            'review_v2': nouls(call(state, REVIEW_V2))['violation']}


run(jobs, score, HERE / 's1-review-v2.jsonl')
