"""Build commit-pinned, source-matched research summaries from PUBLIC GitHub repos.

Runs in GitHub Actions; Python standard library only (3.10+; tested locally on 3.13).
READMEs are author assertions, not independent scientific verification.
No LLM or inference is used: texts are verbatim, truncated excerpts or exact
source-matched manifest quotations. Results need a matching artifact SHA-256
for the stronger 'artifact checked' badge; even then results are not reproduced.
"""
from __future__ import annotations

import base64
import hashlib
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

USERNAME = 'PialBarua1999'
BASE = Path(__file__).resolve().parents[1]
OUTPUT = BASE / 'data' / 'research-audit.json'
REPOS_FILE = BASE / 'data' / 'github-repos.json'
API_BASE = 'https://api.github.com'
MAX_REPOS = 24
MAX_BYTES = 210_000
FIELDS = ('goal', 'methodology', 'contribution', 'limitations', 'future_work')
HEADINGS = {
    'goal': (r'objectives?', r'research questions?', r'problem statement', r'purpose', r'goals?', r'aims?'),
    'methodology': (r'methodology', r'implementation', r'how it works', r'workflow', r'approach', r'experiment(al)? setup'),
    'contribution': (r'contributions?', r'novelty', r'what is new', r'originality'),
    'limitations': (r'limitations?', r'caveats?', r'known issues', r'current status', r'what this is not'),
    'future_work': (r'future work', r'roadmap', r'next steps?', r'future directions?', r'planned work'),
    'results': (r'results?', r'findings?', r'experiment(al)? (results|progress)', r'benchmarks?', r'evaluation'),
}


def headers() -> dict[str, str]:
    hdr = {
        'Accept': 'application/vnd.github+json',
        'User-Agent': 'pial-research-source-audit',
        'X-GitHub-Api-Version': '2022-11-28',
    }
    token = os.getenv('GH_PUBLIC_READ_TOKEN') or os.getenv('GITHUB_TOKEN', '')
    if token:
        hdr['Authorization'] = f'Bearer {token.strip()}'
    return hdr


def api_json(path: str) -> dict:
    req = Request(f'{API_BASE}{path}', headers=headers())
    with urlopen(req, timeout=18) as response:
        data = response.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError('API response exceeds size limit')
    parsed = json.loads(data)
    if not isinstance(parsed, dict):
        raise ValueError('Expected an object from GitHub API')
    return parsed


def safe_path(path: str) -> bool:
    """Only bounded, relative, text-like source files within the repository."""
    if not isinstance(path, str) or len(path) > 150 or path.startswith(('/', '.', '\\')):
        return False
    parts = path.split('/')
    return bool(parts) and all(re.fullmatch(r'[A-Za-z0-9_.-]+', p) and p not in ('..', '.') for p in parts) and path.lower().endswith(('.md', '.txt', '.json', '.csv', '.tsv'))


def fetch_repo_file(repo_name: str, rev: str, path: str) -> str | None:
    if not re.fullmatch(r'[\w.-]{1,100}', repo_name) or not re.fullmatch(r'[a-f0-9]{40}', rev) or not safe_path(path):
        return None
    try:
        value = api_json(f'/repos/{USERNAME}/{repo_name}/contents/{quote(path, safe="/")}?ref={rev}')
        if value.get('encoding') != 'base64' or value.get('size', 0) > MAX_BYTES:
            return None
        decoded = base64.b64decode(value['content'], validate=False)
        if len(decoded) > MAX_BYTES:
            return None
        return decoded.decode('utf-8', errors='replace')
    except (HTTPError, URLError, TimeoutError, ValueError, OSError, KeyError, json.JSONDecodeError):
        return None


def get_head_commit(repo_name: str, branch: str) -> str | None:
    if not re.fullmatch(r'[\w.-]{1,100}', repo_name) or not re.fullmatch(r'[\w./-]{1,100}', branch):
        return None
    try:
        data = api_json(f'/repos/{USERNAME}/{repo_name}/commits/{quote(branch, safe="")}')
        sha = data.get('sha', '')
        return sha if re.fullmatch(r'[a-f0-9]{40}', str(sha)) else None
    except (HTTPError, URLError, TimeoutError, ValueError, OSError, json.JSONDecodeError):
        return None


def excerpt(text: str, maximum: int = 520) -> str:
    """Preserve source wording; remove visual Markdown and code blocks, not facts."""
    text = re.sub(r'```[\s\S]*?```', ' ', text)
    text = re.sub(r'!\[[^\]]*\]\([^)]*\)', '', text)
    text = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', text)
    text = re.sub(r'(?m)^\s*[-*+]\s+', '• ', text)
    text = re.sub(r'[\r\n]+', ' ', text)
    text = re.sub(r'[`*_#~|<>]+', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    if len(text) <= maximum:
        return text
    # Stop at a word boundary without inserting new claims.
    shortened = text[:maximum].rsplit(' ', 1)[0]
    return shortened + '…' if shortened else text[:maximum] + '…'


def parse_readme(readme: str) -> dict[str, dict]:
    """Use headed sections as direct source quotations, never generated novelty."""
    groups = []
    current_header = ''
    current_lines: list[str] = []
    for raw in readme.splitlines():
        match = re.match(r'^\s{0,3}#{2,4}\s+(.+?)\s*#*\s*$', raw)
        if match:
            if current_header:
                groups.append((current_header, '\n'.join(current_lines)))
            current_header = match.group(1).strip().lower()
            current_lines = []
        elif current_header:
            current_lines.append(raw)
    if current_header:
        groups.append((current_header, '\n'.join(current_lines)))
    extracted = {}
    for field, patterns in HEADINGS.items():
        for header, body in groups:
            if any(re.search(r'\b' + p + r'\b', header, re.I) for p in patterns):
                cleaned = excerpt(body)
                if len(cleaned) >= 24:
                    extracted[field] = {'text': cleaned, 'check': 'README excerpt', 'source_path': 'README.md'}
                    break
    return extracted


def cited_link(repo: str, sha: str, path: str) -> str:
    return f'https://github.com/{USERNAME}/{repo}/blob/{sha}/{quote(path, safe="/")}'


def source_matched_field(field: dict, get_file) -> dict | None:
    if not isinstance(field, dict):
        return None
    path, quote_text = field.get('source'), field.get('quote')
    if not safe_path(path) or not isinstance(quote_text, str) or not (24 <= len(quote_text) <= 2500):
        return None
    material = get_file(path)
    if not material or quote_text not in material:
        return None
    return {'text': excerpt(quote_text), 'source_path': path,
            'check': 'Exact source quote matched'}


def audit_one_repo(repo: dict, sha: str, get_file) -> dict:
    """get_file(relative_path) returns text or None; injection makes tests offline."""
    name = repo.get('name', '')
    result = {
        'repo': name,
        'url': f'https://github.com/{USERNAME}/{name}',
        'commit': sha,
        'title': excerpt(repo.get('description') or name, 120),
        'fields': {},
        'results': [],
         'audit_state': 'readme_not_available',
        'note': 'Repository excerpts are author-reported and not independently reproduced.',
        'source_checked_fields': 0,
        'source_checked_artifacts': 0,
        
    }
    readme = get_file('README.md')
    if not readme:
        return result
    from_readme = parse_readme(readme)
    result['audit_state'] = 'readme_checked'
    for key, info in from_readme.items():
        info['source_url'] = cited_link(name, sha, 'README.md')
        if key == 'results':
            result['results'].append(info | {'check': 'README-reported; not independently reproduced'})
        else:
            result['fields'][key] = info

    manifest_raw = get_file('portfolio.research.json')
    if manifest_raw:
        try:
            manifest = json.loads(manifest_raw)
        except json.JSONDecodeError:
            manifest = {}
        if isinstance(manifest, dict) and manifest.get('schema_version') == 1:
            for field in FIELDS:
                claim = source_matched_field(manifest.get('fields', {}).get(field), get_file) if isinstance(manifest.get('fields'), dict) else None
                if claim:
                    claim['source_url'] = cited_link(name, sha, claim['source_path'])
                    result['fields'][field] = claim
            seen = set()
            checked = []
            for entry in manifest.get('results', [])[:5] if isinstance(manifest.get('results'), list) else []:
                claim = source_matched_field(entry, get_file)
                if not claim:
                    continue
                # Hashing confirms the cited FILE was the same artifact declared
                # by the manifest; it does NOT validate the experiment or result.
                raw = get_file(claim['source_path'])
                digest = hashlib.sha256(raw.encode('utf-8')).hexdigest()
                if not isinstance(entry.get('sha256'), str) or digest.lower() != entry['sha256'].lower():
                    continue
                if (claim['source_path'], claim['text']) in seen:
                    continue
                seen.add((claim['source_path'], claim['text']))
                claim['check'] = 'Exact quote + SHA-256 artifact match; result not reproduced'
                claim['source_url'] = cited_link(name, sha, claim['source_path'])
                checked.append(claim)
            if checked:
                result['results'] = checked
    # Counts are about source evidence only, not claims of independent validity.
    result['source_checked_fields'] = len(result['fields'])
    result['source_checked_artifacts'] = sum('SHA-256' in x['check'] for x in result['results'])
    return result


def build_audit(repos: list[dict], fetch_file=fetch_repo_file, get_head=get_head_commit) -> dict:
    records = []
    statuses = []
    for repo in repos[:MAX_REPOS]:
        name = repo.get('name', '')
        if not re.fullmatch(r'[\w.-]{1,100}', name):
            continue
        if repo.get('private') or repo.get('fork') or repo.get('archived'):
            continue
        sha = get_head(name, repo.get('default_branch') or 'main')
        if not sha:
            statuses.append(name + ': commit SHA unavailable')
            continue
        cache = {}
        def get_file(path):
            if path not in cache:
                cache[path] = fetch_file(name, sha, path)
            return cache[path]
        records.append(audit_one_repo(repo, sha, get_file))
    return {
        'username': USERNAME,
        'generated_at': datetime.now(timezone.utc).isoformat(timespec='seconds'),
        'disclaimer': 'Automatic source matching, not scientific peer review or result reproduction.',
        'case_studies': records,
        'warnings': statuses[:12],
    }


def main() -> int:
    try:
        snapshot = json.loads(REPOS_FILE.read_text(encoding='utf-8'))
        repos = snapshot.get('repos', [])
        if not isinstance(repos, list) or not repos:
            raise ValueError('Repository metadata snapshot missing')
        output = build_audit(repos)
        if not output['case_studies']:
            raise ValueError('No source-anchored repository checks completed')
        staged = OUTPUT.with_suffix('.json.tmp')
        staged.write_text(json.dumps(output, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
        staged.replace(OUTPUT)
        print('Source-audited %s public projects; %s source-checked sections.' % (
            len(output['case_studies']),
            sum(x['source_checked_fields'] for x in output['case_studies'])))
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        if OUTPUT.exists():
            print(f'Source audit unavailable ({exc}); retaining latest cached evidence records.')
            return 0
        print(f'Source audit failed without any snapshot: {exc}')
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
