#!/usr/bin/env python3
"""Inspect local extraction state without making BI requests or modifying a ledger."""
import argparse
import fcntl
import json
import os
from pathlib import Path
import shutil
import sys
import time

from bounded_extract import load_plan, readback, scope
from readonly_query import QueryError, digest, token


def inspect(plan_path, guard_root=None):
    plan = load_plan(plan_path)
    root = Path(guard_root or Path.home() / '.cache/majia-guanyuan/query-guards')
    marker = root / (token(plan['profile']) + '.json')
    lock_path = marker.with_suffix('.lock')
    result = {'localStatus': 'clear', 'serverStatus': 'unknown', 'reasons': [],
              'note': 'Local checks do not establish server completion or activity in other clients.'}

    def mark(status, reason):
        if status == 'blocked' or result['localStatus'] == 'clear':
            result['localStatus'] = status
        result['reasons'].append(reason)

    try:
        if lock_path.exists():
            with lock_path.open('r') as lock:
                try:
                    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
                except BlockingIOError:
                    mark('blocked', 'profile_lock_held')
                else:
                    fcntl.flock(lock, fcntl.LOCK_UN)
        if marker.exists():
            guard = json.loads(marker.read_text())
            if not isinstance(guard, dict):
                raise ValueError('invalid guard')
            if 'inflight' in guard:
                if not isinstance(guard['inflight'], dict) or not guard['inflight']:
                    raise ValueError('invalid in-flight marker')
                mark('blocked', 'unresolved_request')
            if guard.get('resumeAfter', 0) > time.time():
                mark('blocked', 'local_cooldown')
    except (OSError, ValueError, TypeError):
        mark('unknown', 'guard_unreadable')

    out = Path(plan['out'])
    try:
        if plan.get('requireMount'):
            mount = Path(plan['requireMount'])
            if not mount.is_mount() or not out.is_relative_to(mount):
                mark('blocked', 'mount_unavailable')
        ancestor = out
        while not ancestor.exists() and ancestor != ancestor.parent:
            ancestor = ancestor.parent
        if not ancestor.is_dir():
            mark('blocked', 'output_parent_not_directory')
            return result
        if not os.access(ancestor, os.W_OK | os.X_OK):
            mark('blocked', 'output_parent_not_writable')
        if shutil.disk_usage(ancestor).free < plan['minFreeBytes']:
            mark('blocked', 'insufficient_space')
        ledger = out / 'ledger.json'
        if ledger.exists():
            state = json.loads(ledger.read_text())
            if not isinstance(state, dict):
                raise ValueError('invalid ledger')
            if state.get('planFingerprint') != digest(plan):
                mark('blocked', 'plan_fingerprint_mismatch')
            else:
                if state['status'] not in {'ready', 'paused-budget', 'paused-slow', 'complete',
                                            'unknown', 'running', 'failed', 'blocked'}:
                    raise ValueError('invalid ledger status')
                if not isinstance(state['chunks'], list) or not state['chunks']:
                    raise ValueError('invalid ledger chunks')
                if state['status'] in {'unknown', 'running', 'failed', 'blocked', 'paused-slow'}:
                    mark('blocked', 'ledger_requires_review')
                for chunk in state['chunks']:
                    if not isinstance(chunk, dict) or chunk.get('status') not in {
                        'pending', 'running', 'unknown', 'failed', 'blocked', 'complete',
                        'split', 'abandoned'}:
                        raise ValueError('invalid chunk status')
                    expected = scope(chunk['start'], chunk['end'], chunk['prefix'])
                    if chunk['id'] != expected['id']:
                        raise ValueError('invalid chunk identity')
                    if chunk['status'] in {'running', 'unknown', 'failed', 'blocked'}:
                        mark('blocked', 'chunk_requires_review')
                    if chunk['status'] == 'complete':
                        path = (out / chunk['file']).resolve()
                        if not path.is_relative_to(out):
                            raise QueryError('chunk escapes output')
                        readback(path, chunk['sha256'], chunk['rows'])
    except (OSError, ValueError, TypeError, KeyError):
        mark('unknown', 'ledger_or_storage_unreadable')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plan', required=True)
    args = parser.parse_args()
    try:
        result = inspect(args.plan)
    except (OSError, ValueError, KeyError, TypeError):
        print(json.dumps({'localStatus': 'unknown', 'serverStatus': 'unknown',
                          'reasons': ['invalid_plan']}))
        return 2
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result['localStatus'] == 'clear' else 2


if __name__ == '__main__':
    sys.exit(main())
