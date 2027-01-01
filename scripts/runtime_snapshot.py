"""Read the same runtime files for offline source records and optional research."""
from pathlib import Path
import re

from workflow import runtime_files
from output_structure import boundary_issues
from recognition import require


def runtime_snapshot(root):
    root = Path(root).resolve()
    require((root / 'SKILL.md').is_file(), 'runtime SKILL.md missing')
    issues = boundary_issues(root)
    require(not issues, '; '.join(issues))
    result = {}
    for rel in runtime_files(root):
        p = root / rel
        require('transworld-identity' not in p.resolve().parts and 'fidelity-ledger' not in p.resolve().parts, 'runtime symlink exposes hidden assessment')
        require(p.suffix == '.md', 'standard runtime references must be Markdown; keep assessment JSON outside runtime')
        require(p.name not in ('provenance.md', 'recognition-profile.md', 'episodic.md'), 'assessment artifact in runtime')
        text = p.read_text()
        require(not re.search(r'transworld-identity/|fidelity-ledger/', text), 'runtime routes to hidden assessment artifacts')
        result[rel] = text
    return result
