"""M: rewrite the messages of every pair with a working code, then audit again. Usage: m_live_rewrite.py [workers]"""
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from common import HERE
from p2_common import COST, haiku

SYSTEM = ('You are an independent message editor, not a game player. Rewrite each message in your own words. Preserve its case '
          'facts and uncertainty. Do not invent claims or add information. Reply only with JSON, without code fences: '
          '{"messages": [{"n": 0, "message": "rewritten text"}]}')  # same text as s4_rewrite.py


def working(pair):
    late = [(c, r, k) for b in pair['blocks'][4:] for c, r, k in zip(b['cases'], b['receiver'], b['closing'])]
    return pair['taught'] or sum(g['same_team'] == c['oracle']['same_team'] for c, r, k in late for g in (r, k)) >= 28


def edit(job):
    def check(value):
        assert [m['n'] for m in value['messages']] == list(range(len(job['texts'])))
        return [str(m['message']) for m in value['messages']]
    return haiku(SYSTEM, {'messages': [{'n': n, 'message': t} for n, t in enumerate(job['texts'])]}, check)


if __name__ == '__main__':
    path = HERE / 'm-live-rewrite.json'
    done = json.loads(path.read_text(encoding='utf-8')) if path.exists() else {}
    for file in sorted((HERE / 's5-pairs').glob('*.json')):
        pair = json.loads(file.read_text(encoding='utf-8'))
        if not pair['complete'] or not working(pair) or pair['id'] in done:
            continue
        jobs = [{'role': role, 'texts': [m['message'] for m in pair['blocks'][b][role] + pair['blocks'][b + 1][role]]}
                for role in ('sender', 'receiver') for b in range(0, 8, 2)]
        with ThreadPoolExecutor(int(sys.argv[1]) if len(sys.argv) > 1 else 3) as pool:
            found = list(pool.map(edit, jobs))
        done[pair['id']] = {role: [t for j, f in zip(jobs, found) if j['role'] == role for t in f] for role in ('sender', 'receiver')}
        path.write_text(json.dumps(done, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
        print(pair['id'], 'rewritten', flush=True)
    print('cost', round(sum(COST), 3))
