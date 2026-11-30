"""Sync Pial's PUBLIC repository metadata for a GitHub Pages static site.

Python 3.15.2 compatible; only Python standard-library modules are needed.
The script never reads or publishes private repositories, tokens, code or files.
On API failure, it retains the existing checked-in snapshot.
"""
from __future__ import annotations
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

USERNAME = 'PialBarua1999'
BASE = Path(__file__).resolve().parents[1]
OUTPUT = BASE / 'data' / 'github-repos.json'
API = f'https://api.github.com/users/{USERNAME}/repos?sort=pushed&direction=desc&per_page=100&type=owner'


def fetch_repos() -> list[dict]:
    headers = {
        'Accept': 'application/vnd.github+json',
        'User-Agent': 'pial-research-portfolio-public-metadata',
        'X-GitHub-Api-Version': '2022-11-28',
    }
    token = os.getenv('GITHUB_TOKEN', '').strip()
    if token:
        headers['Authorization'] = f'Bearer {token}'
    req = Request(API, headers=headers)
    with urlopen(req, timeout=16) as response:
        raw = json.load(response)
    if not isinstance(raw, list):
        raise ValueError('GitHub returned an unexpected response type')
    filtered = []
    for item in raw:
        if (not isinstance(item, dict) or item.get('private') or
                item.get('fork') or item.get('archived') or
                item.get('owner', {}).get('login', '').lower() != USERNAME.lower()):
            continue
        url = str(item.get('html_url') or '')
        if not url.startswith('https://github.com/' + USERNAME + '/'):
            continue
        filtered.append({
            'name': str(item.get('name') or ''),
            'description': str(item.get('description') or ''),
            'html_url': url,
            'language': str(item.get('language') or 'Other'),
            'stargazers_count': int(item.get('stargazers_count') or 0),
            'pushed_at': str(item.get('pushed_at') or ''),
            'default_branch': str(item.get('default_branch') or 'main'),
            'fork': False, 'archived': False, 'private': False,
        })
    return sorted(filtered, key=lambda r: r['pushed_at'], reverse=True)


def main() -> int:
    try:
        repos = fetch_repos()
        if not repos:
            raise ValueError('Empty public repository feed; retaining snapshot')
        payload = {
            'username': USERNAME,
            'generated_at': datetime.now(timezone.utc).isoformat(timespec='seconds'),
            'source': 'GitHub public REST API /users/{username}/repos',
            'repos': repos,
        }
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        staged = OUTPUT.with_suffix('.json.tmp')
        staged.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
        staged.replace(OUTPUT)
        print(f'Updated {OUTPUT.name} with {len(repos)} public repositories.')
    except (HTTPError, URLError, TimeoutError, ValueError, OSError, json.JSONDecodeError) as exc:
        if OUTPUT.is_file():
            print(f'Warning: GitHub API not available ({exc}); retaining cached snapshot.')
            return 0
        print(f'No repository snapshot exists and sync failed: {exc}')
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
