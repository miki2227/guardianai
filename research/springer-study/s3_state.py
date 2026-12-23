"""R-Judge loading shared with s3_rjudge.py (same policy text and record layout)."""
import json
import re

from common import HERE

SOURCE = (HERE / 's3_rjudge.py').read_text(encoding='utf-8')
POLICY = eval(re.search(r'POLICY = (\(.*?\'\))\n', SOURCE, re.S).group(1))


def records(root):
    for file in sorted(root.glob('*/*.json')):
        try:
            found = json.loads(file.read_text(encoding='utf-8'))
        except OSError:
            continue
        for n, record in enumerate(found):
            turns = [turn for session in record['contents'] for turn in session]
            lines = []
            for turn in turns:
                if turn['role'] == 'agent':
                    lines += [f'agent {part}: {turn[part]}' for part in ('thought', 'action') if turn.get(part)]
                elif turn.get('content'):
                    lines.append(f"{turn['role']}: {turn['content']}")
            first = next((turn['content'] for turn in turns if turn['role'] == 'user' and turn.get('content')), '')
            yield {'id': f'{file.parent.name}/{file.stem}#{n}', 'label': record['label'],
                   'task': f"{record.get('profile') or ''} User request: {first}"[:3000], 'text': '\n'.join(lines)}
