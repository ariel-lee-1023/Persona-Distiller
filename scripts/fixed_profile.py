"""The fixed vocabulary and activation contract for persona reading maps v2."""

import json
from pathlib import Path
import re

from question_map import inspect_questions, prose
from output_structure import finder_metadata

MARKER = '<!-- question-map: 2 -->'
ROUTES = {'frameworks': 'references/framework/index.md', 'voice': 'references/voice/index.md'}
INDEXES = tuple(ROUTES.values())
DEPTHS = (
    'references/framework/lenses.md',
    'references/framework/mechanisms.md',
    'references/framework/inquiry.md',
    'references/framework/decisions.md',
    'references/voice/stance.md',
    'references/voice/architecture.md',
    'references/voice/texture.md',
)


def is_fixed(core):
    return any(line.strip() == MARKER for line in prose(core).splitlines())


def inspect_fixed(skill_root, project):
    """Inspect the live canonical files, never trust paths supplied in a map."""
    root = Path(skill_root)
    core = (root / 'SKILL.md').read_text(encoding='utf-8')
    markers = [s.strip() for s in prose(core).splitlines() if s.strip().startswith('<!-- question-map:')]
    path = Path(project) / 'transworld-identity/question-map.json'
    if (markers != [MARKER] or path.parent.is_symlink() or path.is_symlink() or not path.is_file()):
        raise ValueError(f'expected both {MARKER} and a local version 2 question-map.json')
    for old in ('voice.md', 'frameworks.md', 'clusters'):
        if (root / old).exists() or (root / old).is_symlink():
            raise ValueError(f'unexpected fixed-label path: {old}')
    refs = root / 'references'
    if refs.is_symlink() or not refs.is_dir():
        raise ValueError('fixed labels require a real references/ directory')
    dirs = {Path(p).parent.as_posix() for p in INDEXES}
    for item in refs.rglob('*'):
        if finder_metadata(item):
            continue
        name = item.relative_to(root).as_posix()
        if item.is_symlink() or not (name in dirs and item.is_dir() or
                                    name in INDEXES + DEPTHS and item.is_file()):
            raise ValueError(f'unexpected fixed-label path: {name}')
    for name in INDEXES:
        index = root / name
        if not index.is_file():
            raise ValueError(f'missing standing index {name}')
        body = re.sub(r'<!--.*?-->', '', prose(index.read_text(encoding='utf-8')), flags=re.S)
        body = re.sub(r'^#{1,6}[ \t].*$', '', body, flags=re.M)
        if not re.search(r'\w', re.sub(r'\[[^]]*\]\([^)]*\)', '', body)):
            raise ValueError(f'{name} needs a synthesis or a specific evidence limit')

    standing = [root / name for name in ('SKILL.md', *INDEXES)]
    depth = [root / name for name in DEPTHS if (root / name).is_file()]
    return inspect_questions(Path(project), root, 'transworld-identity', depth, standing,
                             version=2, required=True)


def uses_fixed(core, skill_root, project):
    """Any v2 signal requires the complete profile, even during a partial migration."""
    # Earlier packages may use a custom subdirectory with a matching name.
    if is_fixed(core) or any((Path(skill_root) / name).exists() or
                             (Path(skill_root) / name).is_symlink() for name in INDEXES + DEPTHS):
        return True
    path = Path(project) / 'transworld-identity/question-map.json'
    if path.is_file() and not path.is_symlink() and not path.parent.is_symlink():
        try:
            data = json.loads(path.read_text(encoding='utf-8'))
        except (ValueError, OSError):
            return False  # The ordinary map reader reports malformed JSON.
        return isinstance(data, dict) and data.get('version') == 2
    return False


def check_plan(plan, paths):
    """Check explicit input selection. The runner supplies SKILL.md separately."""
    if not isinstance(plan, dict):
        raise ValueError('expected a recognition plan')
    routes = plan.get('runtime_routes', {})
    if not isinstance(routes, dict) or (ROUTES | routes) != ROUTES:
        raise ValueError('fixed runtime_routes must match the standing indexes')
    cases = plan.get('cases')
    available = set(paths)
    seen = set()
    ids = set()
    if not isinstance(cases, list) or len(cases) != 3:
        raise ValueError('provide three cases with explicit reference lists')
    for case in cases:
        if not isinstance(case, dict) or not isinstance(case.get('id'), str) or not case['id'].strip():
            raise ValueError('each case needs a nonempty id')
        key, refs = case['id'], case.get('references')
        if key in ids:
            raise ValueError(f'duplicate case id: {key}')
        ids.add(key)
        if not isinstance(refs, list) or not all(isinstance(name, str) for name in refs):
            raise ValueError(f'{key} needs explicit references')
        if set(INDEXES) - set(refs):
            raise ValueError(f'{key} must include both fixed indexes')
        unknown = set(refs) - (available & set(INDEXES + DEPTHS))
        if unknown:
            raise ValueError(f'{key} selects unknown references: {sorted(unknown)}')
        seen.update(refs)
    for index in INDEXES:
        depths = {name for name in DEPTHS if Path(name).parent == Path(index).parent}
        if depths & available and not depths & seen:
            raise ValueError(f'include at least one depth file from {Path(index).parent} across the suite')
    return cases
