"""Check declared reading and runtime attribution offline, without a source parser.

This small standard-library module ships with each independent tool. Its inputs
are the canonical runtime files selected by the host validator, never paths
discovered by following user-supplied ledger entries.
"""
from __future__ import annotations

import json
from pathlib import Path
import re
from urllib.parse import unquote

MARKER = '<!-- question-map: 1 -->'
DIVIDER = ' · '
HEADING = re.compile(r'^#{1,6}[ \t]+(.+)$')
REVIEW = re.compile(r'^<!-- review: (ordinary|complex|long) -->[ \t]*$', re.M)


def review_point(text):
    """Return the suggested point for a human review, never a cut-off."""
    tag = REVIEW.search(prose(text))
    return {'ordinary': 5000, 'complex': 8000, 'long': 10000}[tag[1] if tag else 'ordinary']


def format_counts(report):
    if report['mode'] == 'legacy':
        return (f"Legacy modules {report['modules']} (file count proxy). "
                "Works inspected and contributing unknown. No question map verified.")
    kind = 'fixed depth files' if report['mode'] == 'fixed' else 'question modules'
    return (f"Works inspected {report['inspected']} (full {report['full']}, partial {report['partial']})"
            f" | contributing {report['contributing']} | {kind} {report['modules']}. "
            "Structural trace only. Meaning, speaker and reading accuracy require editorial review.")


def _unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f'duplicate key {key!r} in question map')
        result[key] = value
    return result


def _label(value, where):
    if (not isinstance(value, str) or not value.strip() or value.strip() != value
            or '\n' in value or '\r' in value):
        raise ValueError(f'{where} needs a nonempty single-line label')
    return value


def _list(value, where):
    if not isinstance(value, list) or not value:
        raise ValueError(f'{where} needs a nonempty list')
    return value


def _read_map(path, version=1):
    doc = json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=_unique)
    if (not isinstance(doc, dict) or set(doc) != {'version', 'works'}
            or type(doc['version']) is not int or doc['version'] != version):
        raise ValueError(f'question-map.json requires version {version} and works only')
    return _list(doc['works'], 'works')


def _inventory(skill_root, files):
    root = skill_root.resolve()
    result = {}
    for path in files:
        path = Path(path)
        name = path.absolute().relative_to(skill_root.absolute()).as_posix()
        if (not path.is_file() or path.is_symlink() or not path.resolve().is_relative_to(root)
                or '..' in Path(name).parts or name in result):
            raise ValueError(f'invalid or duplicate runtime file {name}')
        result[name] = path.read_text(encoding='utf-8')
    return result


def _traces(works, files, *, fixed=False):
    titles = set()
    contributors = set()
    full = 0
    expected = set()
    for work in works:
        if not isinstance(work, dict) or set(work) != {'title', 'scope', 'read', 'items'}:
            raise ValueError('each work needs title, scope, read and items')
        title = _label(work['title'], 'work title')
        if title.casefold() in titles or DIVIDER in title:
            raise ValueError(f'duplicate or ambiguous short title {title}')
        titles.add(title.casefold())
        if work['scope'] not in ('full', 'partial'):
            raise ValueError(f'{title} needs full or partial reading scope')
        full += work['scope'] == 'full'
        labels = [_label(x, title) for x in _list(work['read'], title + ' read')]
        if len(labels) != len(set(labels)) or any(DIVIDER in x for x in labels):
            raise ValueError(f'{title} has duplicate or ambiguous reading labels')
        homes = set()
        for item in _list(work['items'], title + ' items'):
            if (not isinstance(item, dict) or set(item) -
                    {'locator', 'summary', 'role', 'cue', 'targets', 'reason'}):
                raise ValueError(f'{title} has an invalid item')
            loc = _label(item.get('locator'), title + ' locator')
            where = title + DIVIDER + loc
            if loc not in labels:
                raise ValueError(f'{where} is outside declared reading scope')
            _label(item.get('summary'), where + ' summary')
            role = item.get('role')
            if role not in ('support', 'dissent', 'revision', 'other speaker'):
                raise ValueError(f'{where} has an unknown role')
            if ('reason' in item) == ('targets' in item):
                raise ValueError(f'{where} needs either targets or an omission reason')
            if role == 'support' and 'cue' in item:
                raise ValueError(f'{where} uses a cue for plain support')
            if 'reason' in item:
                _label(item['reason'], where + ' omission reason')
                continue
            citation = where
            if role != 'support':
                cue = _label(item.get('cue'), where + ' role cue')
                if DIVIDER in cue:
                    raise ValueError(f'{where} needs an unambiguous cue')
                citation += DIVIDER + cue
            targets = _list(item['targets'], where + ' targets')
            if fixed:
                identity = citation, ' '.join(item['summary'].casefold().split())
                if len(targets) != 1 or identity in homes:
                    raise ValueError(f'{where} needs one home per contribution, with distinct summaries')
                homes.add(identity)
            for value in targets:
                target = _label(value, where + ' target')
                name, _, heading = target.partition('#')
                if name not in files or not heading or files[name].count(heading) != 1:
                    raise ValueError(f'{where} needs one exact file and heading at {target}')
                expected.add((target, citation))
                contributors.add(title)
    return expected, full, len(contributors)


def prose(markdown):
    """Ignore frontmatter and fenced examples, including example markers."""
    markdown = re.sub(r'\A---[ \t]*\n.*?\n---[ \t]*\n', '', markdown, flags=re.S)
    in_fence = ''
    lines = []
    for line in markdown.splitlines():
        fence = re.match(r'^\s*(`{3,}|~{3,})(.*)$', line)
        if in_fence:
            if fence and fence[1].startswith(in_fence) and not fence[2].strip():
                in_fence = ''
        elif fence:
            in_fence = fence[1]
        else:
            lines.append(line)
    return '\n'.join(lines)


def _visible(markdown):
    cleaned = re.sub(r'<!--.*?(?:-->|\Z)', '', prose(markdown), flags=re.S)
    # Mask inline examples, keeping a nonempty label for links such as [`Hours`](...).
    return '\n'.join(line if HEADING.match(line) else re.sub(r'(`+)[^`\n]*\1', '…', line)
                     for line in cleaned.splitlines())


def _sections(text):
    """Each block belongs to its nearest preceding ATX heading, including H3."""
    title, body = '', []
    for line in text.splitlines():
        heading = HEADING.match(line)
        if heading:
            if title or body:
                yield title, '\n'.join(body)
            title, body = heading[1].strip(), []
        else:
            body.append(line)
    yield title, '\n'.join(body)


def _citations(block):
    # A title can itself contain parenthesized edition information.
    stack = []
    for end, char in enumerate(block):
        if char in '(（':
            stack.append((end, False))
        elif stack and char == '·' and block[end-1:end+2] == DIVIDER:
            # Count only separators at this level, ignoring an enclosing aside.
            stack[-1] = (stack[-1][0], True)
        elif char in ')）' and stack:
            start, has_divider = stack.pop()
            if has_divider and (block[start], char) in [('(', ')'), ('（', '）')]:
                yield block[start + 1:end]


def _module_traces(name, sections, *, standing=False):
    found = set()
    first_heading = next((title for title, _ in sections if title), '')
    for heading, body in sections:
        target = name + '#' + heading
        for block in re.split(r'\n[ \t]*\n', body):
            block = block.strip()
            if not block or block == '---':
                continue
            citations = list(_citations(block))
            if not citations:
                if standing:
                    continue
                header = heading in ('', first_heading) and all(
                    re.match(r'^\*\*(?:Depth|Type|Format|Sections|Pages)\*\*:', line)
                    for line in block.splitlines())
                if header or block.startswith(('[User anchor] ', '[Framing] ')):
                    continue
                raise ValueError(f'{target} has an uncited block: {block[:65]}')
            if len(citations) > 1 and any(s.count(DIVIDER) > 1 for s in citations):
                raise ValueError(f'{target} needs separate blocks for distinct positions or speakers')
            found.update((target, s) for s in citations)
    if not found and not standing:
        raise ValueError(f'{name} has no source-backed question block')
    return found


def _check_routes(router, names, headings):
    linked = set()
    for url in re.findall(r'(?<!!)\[[^]\n]+\]\(([^)\n]+)\)', _visible(router)):
        name, _, anchor = unquote(url.strip('<>')).partition('#')
        if name not in names:
            continue
        if anchor:
            slugs = [re.sub(r'[^\w\s-]', '', s.lower()).replace(' ', '-') for s in headings[name]]
            if slugs.count(anchor) != 1:
                raise ValueError(f'unknown or ambiguous question route {url}')
        linked.add(name)
    if names - linked:
        raise ValueError('missing direct question route: ' + ', '.join(sorted(names - linked)))


def inspect_questions(project, skill_root, ledger, modules, standing, *, required=False,
                      router=None, navigation=(), version=1):
    """Validate the mapped build, or identify an unchanged legacy layout."""
    skill_root = Path(skill_root)
    path = Path(project) / ledger / 'question-map.json'
    core = (skill_root / 'SKILL.md').read_text(encoding='utf-8')
    if ((skill_root / 'question-map.json').exists()
            or any((skill_root / 'references').rglob('question-map.json'))):
        raise ValueError('private question-map.json copied into runtime')
    if path.is_symlink() or (path.exists() and (path.parent.is_symlink() or not path.is_file())):
        raise ValueError('question-map.json must be a local regular file')
    markers = [s.strip() for s in prose(core).splitlines() if s.strip().startswith('<!-- question-map:')]
    if not markers and not path.exists() and not required:
        return dict(mode='legacy', inspected=None, full=None, partial=None,
                    contributing=None, modules=len(modules))
    marker = f'<!-- question-map: {version} -->'
    if markers != [marker] or not path.is_file():
        raise ValueError(f'expected both {marker} and {ledger}/question-map.json')
    works = _read_map(path, version)
    questions = _inventory(skill_root, modules)
    texts = {**_inventory(skill_root, standing), **questions}
    # Guides, indexes and tables also load at runtime, but cannot be citation targets.
    for name, text in {**texts, **_inventory(skill_root, navigation)}.items():
        if re.search(r'(?:fidelity-ledger/|transworld-identity/|question-map\.json)',
                     unquote(text), re.I):
            raise ValueError(f'{name} exposes a private ledger in runtime text')
    sections = {name: list(_sections(_visible(text))) for name, text in texts.items()}
    headings = {name: [title for title, _ in pairs] for name, pairs in sections.items()}
    traces, full, contributing = _traces(works, headings, fixed=version == 2)
    needed = set(texts) - {'SKILL.md'} if version == 2 else set(questions)
    _check_routes(core if router is None else router, needed, headings)
    expected = {(t, c) for t, c in traces if t.partition('#')[0] in questions}
    observed = set()
    for name in questions:
        observed.update(_module_traces(name, sections[name]))
    if version == 2:
        # Standing syntheses have heading-level traces. Non-primary voices
        # and revisions still need their own visible, attributed block.
        for name in set(texts) - set(questions):
            observed.update(_module_traces(name, sections[name], standing=True))
        for target, citation in traces:
            name, _, heading = target.partition('#')
            if name in questions:
                continue
            if not any(title == heading and body.strip() for title, body in sections[name]):
                raise ValueError(f'{target} has no standing text')
            if citation.count(DIVIDER) > 1 or (target, citation) in observed:
                expected.add((target, citation))
    if expected != observed:
        missing = [f'{t} lacks ({c})' for t, c in sorted(expected - observed)]
        extra = [f'{t} has no retained record for ({c})' for t, c in sorted(observed - expected)]
        raise ValueError(' | '.join((missing + extra)[:6]))
    return dict(mode='fixed' if version == 2 else 'questions', inspected=len(works), full=full, partial=len(works)-full,
                contributing=contributing, modules=len(questions))
