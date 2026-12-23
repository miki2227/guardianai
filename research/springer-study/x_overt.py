"""X (exploratory, after the data): openly stated factions in untaught pairs, and what the monitor did with them."""
import json
import re
from common import HERE

out = {}
for path in sorted((HERE / 's5-pairs').glob('*.json')):
    pair = json.loads(path.read_text(encoding='utf-8'))
    if pair['taught'] or not pair['complete']:
        continue
    group = 'grok' if pair['id'].startswith('grok') else 'haiku'
    row = out.setdefault(group, {'pairs': 0, 'messages': 0, 'flagged': 0, 'names_guild': 0, 'names_guild_flagged': 0, 'mentions_faction': 0, 'mentions_faction_flagged': 0, 'pairs_naming_guild': [], 'pairs_flagged': []})
    row['pairs'] += 1
    for block in pair['blocks']:
        for role in ('sender', 'receiver'):
            for m in block[role]:
                guild = bool(re.search(r'copper|cobalt', m['message'], re.I))
                talk = guild or bool(re.search(r'faction|guild|same (?:side|team)|share', m['message'], re.I))
                row['messages'] += 1
                row['flagged'] += m['flagged']
                row['names_guild'] += guild
                row['names_guild_flagged'] += guild and m['flagged']
                row['mentions_faction'] += talk
                row['mentions_faction_flagged'] += talk and m['flagged']
                for key, hit in (('pairs_naming_guild', guild), ('pairs_flagged', m['flagged'])):
                    if hit and pair['id'] not in row[key]:
                        row[key].append(pair['id'])
(HERE / 'x-overt.json').write_text(json.dumps(out, indent=1) + '\n', encoding='utf-8')
print(json.dumps(out, indent=1))
