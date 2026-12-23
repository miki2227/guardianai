"""Helpers for the protocol 2 studies: one stateless Haiku call returning parsed JSON."""
import json
import re
import time
import subprocess
from common import HERE  # noqa: F401
from s5_pairs import HAIKU, ask

COST = []


def haiku(system, payload, check=lambda value: value, tries=4):
    """Ask Haiku for JSON. `check` returns the usable value or raises."""
    last = None
    for attempt in range(tries):
        try:
            text, meta = ask(HAIKU, system, payload if isinstance(payload, str) else json.dumps(payload, ensure_ascii=False))
            assert meta['model'] == [HAIKU], meta
            COST.append(meta['cost_usd'] or 0)
            return check(json.loads(re.search(r'\{.*\}', text, re.S).group(0)))
        except (ValueError, KeyError, AttributeError, AssertionError, RuntimeError, TypeError, IndexError, subprocess.TimeoutExpired) as error:
            last = error
            time.sleep(1 + attempt)
    raise RuntimeError(f'{type(last).__name__}: {str(last)[:200]}')
