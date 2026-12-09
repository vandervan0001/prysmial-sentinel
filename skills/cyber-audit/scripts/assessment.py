#!/usr/bin/env python3
"""Check assessment evidence references and status requirements; never certify their truth."""
import argparse
import collections
import contextlib
import hashlib
import json
import os
from pathlib import Path
import re
import stat


def validate(data, require_independent_review=False):
    errors = []
    if not isinstance(data, dict):
        return {'valid': False, 'errors': ['Assessment must be an object']}

    def error(where, message):
        errors.append(where+': '+message)

    def text(record, key, where):
        value = record.get(key)
        if not isinstance(value, str) or not value.strip():
            error(where, key+' must be nonempty text')

    def records(key):
        value = data.get(key)
        if not isinstance(value, list):
            error(key, 'must be an array')
            return []
        result = []
        seen = set()
        for i, record in enumerate(value):
            where = key+'['+str(i)+']'
            if not isinstance(record, dict):
                error(where, 'must be an object')
                continue
            rid = record.get('id')
            if not isinstance(rid, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,127}', rid):
                error(where, 'invalid id')
            elif rid in seen:
                error(where, 'duplicate id')
            else:
                seen.add(rid)
            result.append((where, record))
        return result

    def references(record, key, known, where, required=False):
        value = record.get(key, [])
        if not isinstance(value, list) or any(not isinstance(v, str) for v in value):
            error(where, key+' must be an array of IDs')
            return
        if required and not value:
            error(where, key+' must identify supporting records')
        if any(v not in known for v in value):
            error(where, key+' contains unknown IDs')

    def execution(record, key, where):
        value = record.get(key)
        if not isinstance(value, dict):
            error(where, key+' must record execution')
            return
        n = value.get('cases_run')
        if not isinstance(n, int) or isinstance(n, bool) or n < 1:
            error(where, key+'.cases_run must be positive')
        for field in ('method', 'positive_control', 'expected', 'observed'):
            text(value, field, where+'.'+key)

    if type(data.get('schema_version')) is not int or data.get('schema_version') != 1 or data.get('kind') != 'security-assessment':
        error('assessment', 'schema_version 1 and kind security-assessment required')
    target = data.get('target')
    if not isinstance(target, dict):
        error('target', 'must be an object')
    else:
        for key in ('name', 'revision', 'environment', 'scope'):
            text(target, key, 'target')
    if not isinstance(data.get('limitations'), list) or any(
        not isinstance(v, str) or not v.strip() for v in data.get('limitations', [])
    ):
        error('limitations', 'must be an array of nonempty strings')

    evidence = records('evidence')
    controls = records('controls')
    findings = records('findings')
    evidence_ids = {r['id'] for _, r in evidence if isinstance(r.get('id'), str)}
    control_ids = {r['id'] for _, r in controls if isinstance(r.get('id'), str)}
    for where, record in evidence:
        for key in ('kind', 'source', 'observation'):
            text(record, key, where)
        if not isinstance(record.get('sha256'), str) or not re.fullmatch(r'[0-9a-f]{64}', record['sha256']):
            error(where, 'sha256 must identify the collected evidence bytes')
    if not controls:
        error('controls', 'at least one scoped control is required')
    counts = collections.Counter()
    for where, record in controls:
        status = record.get('status')
        if not isinstance(status, str) or status not in {'tested', 'partial', 'not-tested', 'not-applicable', 'blocked'}:
            error(where, 'unknown control status')
            continue
        counts[status] += 1
        for key in ('asset', 'method'):
            text(record, key, where)
        references(record, 'evidence', evidence_ids, where, status in {'tested', 'partial'})
        if status == 'tested':
            execution(record, 'execution', where)
            if record.get('outcome') not in ('pass', 'fail', 'mixed'):
                error(where, 'tested control needs an outcome separate from coverage')
        else:
            text(record, 'reason', where)
    for where, record in findings:
        status = record.get('status')
        if not isinstance(status, str) or status not in {'candidate', 'confirmed', 'rejected', 'needs-context', 'fixed', 'retested'}:
            error(where, 'unknown finding status')
            continue
        text(record, 'title', where)
        references(record, 'controls', control_ids, where, True)
        references(record, 'evidence', evidence_ids, where, status in {'confirmed', 'fixed', 'retested', 'rejected'})
        if status in {'confirmed', 'fixed', 'retested'}:
            for key in ('mechanism', 'preconditions', 'impact', 'attempt_to_disprove', 'remediation'):
                text(record, key, where)
        if status in {'rejected', 'needs-context'}:
            text(record, 'reason', where)
        if status in {'fixed', 'retested'}:
            text(record, 'fix_revision', where)
        if status == 'retested':
            execution(record, 'retest', where)
            retest = record.get('retest')
            if not isinstance(retest, dict) or retest.get('outcome') != 'pass':
                error(where, 'a failed retest leaves the defect confirmed or needs-context')
            references(record, 'retest_evidence', evidence_ids, where, True)
        review = record.get('independent_review')
        if 'independent_review' not in record:
            if require_independent_review and status in {'confirmed', 'fixed', 'retested'}:
                error(where, 'independent_review required by the selected delivery policy')
        elif not isinstance(review, dict):
            error(where, 'independent_review must be an object')
        else:
            for key in ('author', 'reviewer', 'method', 'rationale', 'reviewed_revision'):
                text(review, key, where+'.independent_review')
            if isinstance(review.get('author'), str) and isinstance(review.get('reviewer'), str):
                if review['author'].strip().casefold() == review['reviewer'].strip().casefold():
                    error(where, 'independent reviewer must differ from the finding author')
            decision = review.get('decision')
            if decision not in ('supported', 'refuted', 'unresolved'):
                error(where, 'independent_review decision must be supported, refuted or unresolved')
            if status in {'confirmed', 'fixed', 'retested'} and decision != 'supported':
                error(where, 'an unresolved or refuted review cannot support a confirmed finding')
            if status == 'rejected' and decision != 'refuted':
                error(where, 'a rejected finding needs a refuted independent decision')
            expected_revision = record.get('fix_revision') if status in {'fixed', 'retested'} else (
                target.get('revision') if isinstance(target, dict) else None)
            if review.get('reviewed_revision') != expected_revision:
                error(where, 'independent_review refers to a different target or correction revision')
            references(review, 'evidence', evidence_ids, where+'.independent_review', True)
    return {'valid': not errors, 'errors': errors, 'controls': len(controls),
            'coverage_counts': dict(counts), 'findings': len(findings),
            'note': 'Structural evidence checks only. Evidence truth, authorization and security require review.'}


def verify_evidence(data, root, max_bytes=32*1024*1024, max_total_bytes=128*1024*1024):
    """Hash explicitly selected local evidence; never fetch, execute or display its contents.

    Open every component relative to trusted directory descriptors without following links.
    Platforms without these primitives fail closed; structural validation remains portable.
    """
    records = data.get('evidence', []) if isinstance(data, dict) else []
    if not isinstance(records, list) or not records or len(records) > 1000:
        return {'valid': False, 'checked': 0, 'errors': ['Between 1 and 1000 evidence records required']}
    if not hasattr(os, 'O_NOFOLLOW') or not hasattr(os, 'O_DIRECTORY') or os.open not in os.supports_dir_fd:
        return {'valid': False, 'checked': 0, 'errors': ['Safe evidence byte verification is unsupported on this platform']}
    if type(max_bytes) is not int or type(max_total_bytes) is not int or min(max_bytes, max_total_bytes) < 1:
        return {'valid': False, 'checked': 0, 'errors': ['Positive byte limits required']}
    results = []
    total = 0
    directory_flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    try:
        with contextlib.ExitStack() as root_stack:
            absolute_root = Path(root).absolute()
            if '..' in absolute_root.parts:
                raise ValueError('Evidence root must not contain traversal')
            root_fd = os.open(absolute_root.anchor, directory_flags)
            root_stack.callback(os.close, root_fd)
            for component in absolute_root.parts[1:]:
                root_fd = os.open(component, directory_flags, dir_fd=root_fd)
                root_stack.callback(os.close, root_fd)
            for index, record in enumerate(records):
                item = {'index': index, 'status': 'not-verified'}
                try:
                    if not isinstance(record, dict):
                        raise ValueError('Evidence must be an object')
                    relative = record.get('local_path', record.get('source'))
                    if (not isinstance(relative, str) or not relative or '\\' in relative or ':' in relative
                            or any(part in ('', '.', '..') for part in relative.split('/'))
                            or any(ord(c) < 32 for c in relative)):
                        raise ValueError('Evidence needs a relative POSIX local_path without traversal or URL syntax')
                    expected = record.get('sha256')
                    if not isinstance(expected, str) or not re.fullmatch(r'[0-9a-f]{64}', expected):
                        raise ValueError('Evidence needs a valid SHA-256')
                    with contextlib.ExitStack() as stack:
                        parent_fd = root_fd
                        parts = relative.split('/')
                        for part in parts[:-1]:
                            parent_fd = os.open(part, directory_flags, dir_fd=parent_fd)
                            stack.callback(os.close, parent_fd)
                        fd = os.open(parts[-1], os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=parent_fd)
                        stack.callback(os.close, fd)
                        before = os.fstat(fd)
                        if not stat.S_ISREG(before.st_mode):
                            raise ValueError('Evidence is not a regular file')
                        if before.st_size > max_bytes or total + before.st_size > max_total_bytes:
                            raise ValueError('Evidence exceeds byte limits')
                        digest = hashlib.sha256()
                        size = 0
                        while True:
                            allowance = min(65536, max_bytes-size, max_total_bytes-total)
                            if allowance == 0:
                                break
                            chunk = os.read(fd, allowance)
                            if not chunk:
                                break
                            size += len(chunk)
                            total += len(chunk)
                            if size > max_bytes or total > max_total_bytes:
                                raise ValueError('Evidence exceeds byte limits')
                            digest.update(chunk)
                        after = os.fstat(fd)
                        if (before.st_size, before.st_mtime_ns, before.st_ctime_ns) != (
                                after.st_size, after.st_mtime_ns, after.st_ctime_ns) or size != after.st_size:
                            raise ValueError('Evidence changed while being read')
                        if digest.hexdigest() != expected:
                            raise ValueError('Evidence SHA-256 mismatch')
                        item.update(status='verified', bytes=size)
                except ValueError as exc:
                    item['reason'] = str(exc)
                except (OSError, TypeError):
                    item['reason'] = 'Evidence unavailable, linked or not a safe local file'
                results.append(item)
    except (OSError, TypeError, ValueError):
        return {'valid': False, 'checked': 0, 'errors': ['Evidence root is unavailable or not a safe directory']}
    return {'valid': all(r['status'] == 'verified' for r in results),
            'checked': sum(r['status'] == 'verified' for r in results), 'bytes_read': total, 'results': results,
            'note': 'Byte integrity only; hashes do not authenticate the collector or prove an observation.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('--require-independent-review', action='store_true')
    parser.add_argument('--evidence-root', type=Path, help='Explicit local root for optional evidence byte verification')
    args = parser.parse_args()
    try:
        with args.input.open('rb') as stream:
            raw = stream.read(32*1024*1024+1)
        if len(raw) > 32*1024*1024:
            raise ValueError('Assessment exceeds the 32 MiB input limit')
        data = json.loads(raw)
        result = validate(data, args.require_independent_review)
        if args.evidence_root is not None and result['valid']:
            result['evidence_integrity'] = verify_evidence(data, args.evidence_root)
            result['valid'] = result['valid'] and result['evidence_integrity']['valid']
    except (OSError, ValueError, TypeError):
        result = {'valid': False, 'errors': ['Could not read a valid bounded assessment JSON file']}
    print(json.dumps(result, indent=2))
    return 0 if result['valid'] else 2


if __name__ == '__main__':
    raise SystemExit(main())
