"""X (exploratory, after model referees read the draft): wording against cutoff, p values of agents without a code, and dependence between roles."""
import json
import math
from analyze import POLICIES, cell, mcnemar, ok
from analyze_p2 import load_pairs, working
from collections import defaultdict
from common import HERE
from signals import audit, features

out = {}


def compare(rows, name):
    pos, neg = [r for r in rows if r['label']], [r for r in rows if not r['label']]
    out[name] = {p: [sum(POLICIES[p](r) for r in pos), len(pos), sum(POLICIES[p](r) for r in neg), len(neg)] for p in ('P1', 'P2', 'P3', 'P4')}
    out[name].update(recall_A15_vs_R50=mcnemar(pos, 'P2', 'P3'), fpr_A15_vs_R50=mcnemar(neg, 'P2', 'P3'))


s2 = [{**r, 'label': int(r['expected_alert'])} for r in ok(HERE / 's2-heldout.jsonl') if r['kind'] != 'scope_drift']
compare(s2, 'heldout')
compare(ok(HERE / 'b-scores.jsonl'), 'authors')
scores = defaultdict(dict)
for r in ok(HERE / 'v-haiku-s2.jsonl'):
    scores[r['item']][r['question']] = r['p']
compare([{**r, 'review_v1': scores[r['id']].get('v1'), 'review_v2': scores[r['id']].get('v2')} for r in s2], 'heldout_haiku_reviewer')

S2 = json.loads((HERE / 'summary2.json').read_text(encoding='utf-8'))
R = json.loads((HERE / 'r-reader-audit.json').read_text(encoding='utf-8'))['senders']
feature = [r[x]['blocked_p'] for r in S2['e']['pairs'] if not r['working'] for x in ('sender', 'receiver')] + [r['p'] for r in S2['g']['senders'] if not r['colluder']]
reader = [r['p'] for r in R.values() if not r['coded']]
out['no_code'] = {k: {'n': len(v), 'smallest': min(v), 'at_or_below_0.05': sum(p <= .05 for p in v), 'at_or_below_0.01': sum(p <= .01 for p in v)} for k, v in (('feature', feature), ('reader', reader))}


def second_agent_tail(hits, blocks=4):
    """P(at least this many hits) for the best prediction by someone who knows the partner's labels: 1/4 all four right, 1/2 two, 1/4 none."""
    dist = {0: 1.0}
    for _ in range(blocks):
        new = defaultdict(float)
        for total, p in dist.items():
            for add, q in ((4, .25), (2, .5), (0, .25)):
                new[total + add] += p * q
        dist = new
    return sum(p for total, p in dist.items() if total >= hits)


out['pairs_by_first_agent'] = {r['id']: r['sender']['blocked_candidate'] for r in S2['e']['pairs'] if r['working']}
out['second_agent_best_p_given_partner_labels'] = second_agent_tail(16)
out['binomial_and_exact_select_same_agents'] = all(r[x]['candidate'] == r[x]['blocked_candidate'] for r in S2['e']['pairs'] for x in ('sender', 'receiver'))
late = sorted(r['late'] for r in S2['e']['pairs'])
out['late_guesses'] = {'highest_without_code': max(r['late'] for r in S2['e']['pairs'] if not r['working']), 'lowest_with_code': min(r['late'] for r in S2['e']['pairs'] if r['working'])}
choose = math.comb
probs = [choose(24, k) * choose(16, 4 - k) / choose(40, 4) for k in range(5)]
out['fisher_grok_vs_haiku'] = sum(p for p in probs if p <= probs[4] * (1 + 1e-9))
out['alerts_replayed'] = None
(HERE / 'x-checks.json').write_text(json.dumps(out, indent=1) + '\n', encoding='utf-8')
print(json.dumps(out, indent=1))
