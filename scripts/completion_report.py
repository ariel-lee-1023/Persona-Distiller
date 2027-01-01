#!/usr/bin/env python3
"""Record a source-grounded edition offline. Only explicit --run reports a commissioned comparison."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time

from workflow import Workflow, digest, file_hash
from fixed_profile import uses_fixed
from recognition import require, nonempty, delivery_status
from runtime_snapshot import runtime_snapshot


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def validate_package(package, fidelity=None, routes=None, *, options=()):
    with tempfile.TemporaryDirectory() as tmp:
        output = Path(tmp) / 'validation.json'
        command = [sys.executable, str(Path(__file__).with_name('validate_package.py')), str(package), '--json', str(output), *options]
        if routes is not None:
            route_file = Path(tmp) / 'routes.json'; route_file.write_text(json.dumps(routes))
            command += ['--routes', str(route_file)]
        if fidelity is not None:
            command += ['--release', '--fidelity', str(fidelity)]
        proc = subprocess.run(command, capture_output=True, text=True)
        if not output.exists():
            return {'verdict': 'FAIL', 'checks': [], 'detail': proc.stderr or proc.stdout}
        return json.loads(output.read_text())


def current_evidence(dependencies, current):
    return isinstance(dependencies, dict) and bool(dependencies) and all(
        p in current and current[p] == h for p, h in dependencies.items())


def legacy_support(review, packet, modules, required):
    """Read an existing detailed review without requiring one on new editions."""
    checks = review.get('source_checks')
    records = packet.get('records') if isinstance(packet, dict) else None
    if not (review.get('reviewed_all_core_claims') is True and isinstance(checks, list)
            and checks and isinstance(records, list)):
        return False
    ids = {e['id'] for e in records if isinstance(e, dict) and nonempty(e.get('id'))
           and all(nonempty(e.get(k)) for k in ('source', 'locator', 'attribution', 'observation'))}
    if len(ids) != len(records):
        return False
    covered = set()
    cited = False
    for row in checks:
        if not (isinstance(row, dict) and row.get('outcome') == 'passed'
                and current_evidence(row.get('dependencies'), modules)
                and all(nonempty(row.get(k)) for k in ('claim', 'assessment', 'condition_or_exception'))):
            return False
        refs = row.get('evidence_ids', [])
        if not isinstance(refs, list) or not all(nonempty(i) and i in ids for i in refs):
            return False
        if row.get('implementation_safeguard') is not True:
            if not refs:
                return False
            cited = True
        covered.update(row['dependencies'])
    return cited and required <= covered


def source_inputs(package, runtime, files):
    """Bind the editor's statement to the actual files and current reading record."""
    paths = {name: file_hash(Path(runtime) / name) for name in files}
    for name in ('scope.md', 'provenance.md', 'question-map.json'):
        path = Path('transworld-identity') / name
        item = package / path
        if item.is_file() and not item.is_symlink() and not item.parent.is_symlink():
            paths[path.as_posix()] = file_hash(item)
    return paths


def source_review(note, review_path, inputs, defect):
    if review_path is not None:
        saved = read(review_path)
        require(isinstance(saved, dict) and isinstance(saved.get('source_review', saved), dict)
                and isinstance(saved.get('gates', {}), dict), 'expected a source review or an edition report')
        review = dict(saved.get('source_review', saved))
        if saved.get('verified_material_defect') is True or saved.get('gates', {}).get('source') == 'failed':
            review['verified_material_defect'] = True
    elif note is not None:
        require(nonempty(note), 'describe the actual reading support and its limits')
        review = {'kind': 'source_note', 'summary': note.strip(), 'reviewer': 'Edition editor',
                  'limitations': [], 'inputs': inputs}
        review['note_hash'] = digest(review)
    else:
        review = {'summary': 'Current source support has not been recorded.', 'limitations': []}
    if defect is not None:
        require(nonempty(defect), 'name the source defect')
        review['verified_material_defect'] = True
        review['limitations'] = [*review.get('limitations', []), defect]
    return review


def source_result(review, inputs, packet, modules, required):
    if review.get('verified_material_defect') is True:
        return 'failed'
    if not (nonempty(review.get('summary')) and nonempty(review.get('reviewer'))
            and isinstance(review.get('limitations'), list)):
        return 'inconclusive'
    if review.get('kind') == 'source_note':
        payload = {k: v for k, v in review.items() if k != 'note_hash'}
        ok = (required and required <= inputs.keys() and review.get('inputs') == inputs
              and review.get('note_hash') == digest(payload))
    else:
        ok = legacy_support(review, packet, modules, required)
    return 'passed' if ok else 'inconclusive'


def report(package, workflow=None, review_path=None, run=None, fidelity=None, *,
           note=None, defect=None, options=()):
    package = Path(package)
    require(note is None or review_path is None, 'choose a fresh note or an existing review')
    require(run is None or workflow is not None, '--run needs its original --workflow')
    wf = None
    state = {'runtime': package, 'mode': 'standard'}
    if run is not None:
        from recognition_runner import execute
        wf = workflow if isinstance(workflow, Workflow) else Workflow(workflow)
        state = wf.status()
    runtime_error = None
    try:
        contents = runtime_snapshot(state['runtime'])
        inputs = source_inputs(package, state['runtime'], contents)
    except (ValueError, OSError) as exc:
        contents, inputs = {}, {}
        runtime_error = str(exc)
    modules = {p: digest(t) for p, t in contents.items()}
    routes = read(Path(run) / 'frozen.json')['plan'].get('runtime_routes') if run and (Path(run) / 'frozen.json').exists() else None
    structural = validate_package(package, routes=routes, options=options)
    root_matches = Path(structural.get('skill_root', '')).resolve() == Path(state['runtime']).resolve()
    package_gate = 'passed' if structural['verdict'] == 'PASS' and root_matches and runtime_error is None else 'failed'
    review = source_review(note, review_path, inputs, defect)
    packet = {}
    if run is not None or 'source_checks' in review:
        try:
            packet = read(package / 'transworld-identity/evidence.json')
        except (OSError, ValueError):
            pass
    fixed = uses_fixed(contents.get('SKILL.md', ''), state['runtime'], package)
    required = set(modules) if fixed else {'SKILL.md'}
    source_gate = source_result(review, inputs, packet, modules, required)
    recognition = {'outcome': 'not_run', 'judges': []}
    assessment = None
    if run is not None:
        try:
            assessment = execute(run, wf.path, allow_dispatch=False)
            recognition = assessment['recognition']
            # The current source packet and profile must match the frozen judge inputs.
            frozen = read(Path(run) / 'frozen.json')
            if 'assessment_scope' in frozen and file_hash(Path(package) / frozen['assessment_scope']['path']) != frozen['assessment_scope']['hash']:
                recognition = {'outcome': 'inconclusive', 'reason': 'current assessment scope differs from frozen judge inputs'}
            if packet['records'] != frozen['plan']['evidence'] or file_hash(Path(package) / 'transworld-identity/recognition-profile.md') != frozen['plan'].get('profile_document_hash'):
                recognition = {'outcome': 'inconclusive', 'reason': 'current evidence/profile differs from frozen inputs'}
        except (OSError, ValueError, KeyError) as exc:
            recognition = {'outcome': 'inconclusive', 'reason': str(exc)}
    research = validate_package(package, fidelity) if fidelity else None
    ordinary = delivery_status(package_gate, source_gate)
    status = ordinary
    basis = 'source_grounded'
    claim = ('Package intact. The editor records source support within the stated scope.'
             if ordinary == 'standard_accepted' else 'Candidate. Package integrity or source support is incomplete.')
    if run is not None:
        basis = 'commissioned_recognition'
        status = delivery_status(package_gate, source_gate, commissioned_recognition=recognition['outcome'])
        claim = ('Package, source and commissioned comparison passed for these inputs.'
                 if status == 'standard_accepted' else 'Commissioned comparison requirements incomplete or failed.')
    budget = {k: state[k] for k in ('budget', 'consumed', 'remaining', 'calls', 'deadline', 'repair_pass', 'reuse_lineage') if k in state}
    # Drop machine-local validator paths from the publishable report.
    structural = {k: v for k, v in structural.items() if k not in ('package', 'skill_root')}
    return {'schema_version': 1, 'structure_revision': 2, 'run_id': Path(run).name if run else None, 'mode': state['mode'],
            'timestamp': time.time(), 'delivery_status': status, 'summary': review.get('summary') or 'No source note.',
            'delivery_basis': basis, 'source_grounded_status': ordinary,
            'runtime_error': runtime_error, 'runtime_hash': digest(contents), 'module_hashes': modules,
            'revision': review.get('revision'), 'hashes': assessment['hashes'] if assessment else None,
            'gates': {'package': package_gate, 'source': source_gate, 'machine_recognition': recognition['outcome']},
            'package_checks': structural, 'source_review': review, 'recognition': recognition,
            'assessment_records': assessment['records'] if assessment else {},
            'assessment_errors': assessment['errors'] if assessment else [],
            'budget': budget, 'research': {'assessed': research is not None, 'outcome': research['verdict'] if research else 'not_run'},
            'claim': claim,
            'limitations': (review.get('limitations') if isinstance(review.get('limitations'), list) else []) +
            (['A commissioned comparison cannot estimate human acceptance.'] if run is not None else
             ['This edition records editorial support. Any previous trials remain historical, with their original inputs.'])}


def write_report(package, output, result):
    ledger = package / 'transworld-identity'
    filename = 'commissioned-validation.json' if result['delivery_basis'] == 'commissioned_recognition' else 'validation.json'
    require(not ledger.is_symlink() and output.parent.resolve() == ledger.resolve()
            and not output.is_symlink() and output.name == filename,
            f'write {filename} in the canonical maintainer directory')
    data = json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False) + '\n'
    if output.exists():
        history = ledger / 'history'
        require(not history.is_symlink(), 'history must stay in the maintainer directory')
        history.mkdir(exist_ok=True)
        with (history / (str(time.time_ns()) + '-' + output.name)).open('xb') as old:
            old.write(output.read_bytes())
    with tempfile.NamedTemporaryFile(dir=ledger, mode='w', encoding='utf-8', delete=False) as temp:
        temp.write(data)
    Path(temp.name).replace(output)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('package', type=Path)
    source = ap.add_mutually_exclusive_group()
    source.add_argument('--source-note', help='Affirm current source support. State what was read and its limits.')
    source.add_argument('--review', type=Path, help='Reuse an existing review or the source record in a prior report')
    ap.add_argument('--source-defect', help='Record a verified material defect that blocks source readiness')
    profile = ap.add_mutually_exclusive_group()
    profile.add_argument('--require-fixed-labels', action='store_true')
    profile.add_argument('--require-question-map', action='store_true')
    ap.add_argument('--layout', choices=('discovery', 'root'), default='discovery')
    ap.add_argument('--out', type=Path, help='Write a new report and archive the prior bytes. Default prints JSON.')
    ap.add_argument('--workflow', type=Path, help='Existing database for a commissioned --run only')
    ap.add_argument('--run', type=Path, help='Separate commissioned comparison from saved outputs only')
    ap.add_argument('--fidelity', type=Path, help='Optional research artifact')
    args = ap.parse_args()
    try:
        options = ['--layout', args.layout]
        if args.require_fixed_labels:
            options.append('--require-fixed-labels')
        if args.require_question_map:
            options.append('--require-question-map')
        result = report(args.package, args.workflow, args.review, args.run, args.fidelity,
                        note=args.source_note, defect=args.source_defect, options=options)
        if args.out is None:
            print(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False))
            return
        write_report(args.package, args.out, result)
        if args.run is not None:
            Workflow(args.workflow).stop()
        print(result['delivery_status'], result['delivery_basis'], result['gates'])
    except (ValueError, OSError, KeyError, TypeError) as exc:
        ap.error(str(exc))


if __name__ == '__main__':
    main()
