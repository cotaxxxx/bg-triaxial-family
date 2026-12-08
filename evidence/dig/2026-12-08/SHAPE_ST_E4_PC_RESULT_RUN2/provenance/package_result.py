#!/usr/bin/env python3
"""Register finished, explicitly approved E4 RUN2 originals without recalculation.

No numerical code or Git command is executed.  Original files are read only.
An optional new archive and the final registration receipt are created in ROOT.
"""
import datetime
import gzip
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import subprocess
import sys
import tarfile

ROOT = Path('/home/daybreak/SHAPE_ST_E4_RUN2_20261208_aaa1011')
BUNDLE = ROOT / 'EQUATOR_SHAPE_ST_IMPLEMENTATION'
PREFIX = 'evidence/dig/2026-12-08/SHAPE_ST_E4_PC_RESULT_RUN2'
DEST = ROOT / 'registration_checkout' / PREFIX
RECEIPT = ROOT / 'REGISTRATION_PREPARED.json'
BUNDLE_ARCHIVE = ROOT / 'EQUATOR_SHAPE_ST_IMPLEMENTATION_20261208.tar.gz'
BUNDLE_SHA = '2b5a880dc5769f4efafc9c801ba1c1b7adbd8569ba6ecdc74ac7d12a7c7ee016'
PIN = 'd0fe2b85ee229d3901efc57a694f52ccba3f5e3c'
APPROVALS = {
    'bundle_audit': '1de6b2f0cdc346cf7dc4394ce200fc783a2e2b81',
    'judge_e1_e3_approval': 'c01e681a93661fd713161e408bb6625cb15b6932',
    'e1_e3_result_audit': '28442f5c1ccc9726652e0bc0071ff4fc27c01dbd',
    'judge_e4_execution_approval': 'aaa101106737ebf2e178c26aa8ae8f0a1ad4df72',
}
PREVIOUS = '5ea35bb34e65878737ed0063ea13e6051066d204'
PREVIOUS_E4 = '2bf05698001fa898182d04f18e8e5077a8d4d345'
ORDER_RULING_COMMIT = '1c0a3928f80f7961f31a4da6e634a9c792f9979c'
APPROVAL_DOCUMENT_BLOBS = {
    'aaa101106737ebf2e178c26aa8ae8f0a1ad4df72': '7026be4ec2ea5da791e49c80fc969722423151b6',
    '1c0a3928f80f7961f31a4da6e634a9c792f9979c': '4801c3c3bc36f300a9b0086d91a58e2c520761a1',
}
ORDER_DECISION = 'complete_third_register_then_e4_run2'
PRECEDING_RECORD = ROOT / 'PRECEDING_STAGE_REGISTRATION.json'
REFERENCE = ROOT / 'reference_bench_20261126'
REFERENCE_REPO_PATH = 'evidence/dig/2026-11-26/E4_PC_RESULT/E4_RESULT/bench'
REFERENCE_HASHES = {
    'V60_ENDPOINT_COMPARISON.json': '0e499b3d5f1de83ac625ed5e25c2afab24bf054b0f85ae98858f90647f1f788e',
    'bench_1.log': '218d9dc1bdca79178369ed2927755048b545d3e1e62dfd4688ed0ce6a14e40b0',
    'bench_2.log': 'd49a33c020ba07ec5edc5103ca4084b57fd06848e0f9d4824ccc862aaeb16e88',
    'bench_3.log': 'e35a635533f4da06cccc006cf355f259066e3e05183fdc1ee2d02bcf56583de0',
    'bench_4.log': '62d0b91f7cd10206e0712a591e5ff7c49159b6f47797c724d6f1deb871842ae7',
    'bench_5.log': '3e09e3eb0c75dd55228364f62eaad68cc4e0053e8c70d0a9206f6b12baba16ab',
    'bench_6.log': '22adc227bcf17e03b5c07fc2485998c66d93b59fca2e94460b47758c65b4d0d1',
    'bench_7.log': 'a949b4476229d882132d77bbd26054e1a67faa496b9606042e30ebdda22e2021',
    'bench_8.log': '1ab5c659afba199cd56e6e7d1c4eb52f94505042f143e814cdb19fc11c17eebb',
    'capture.json': '6dd03870415f8af8347962911b6889b0de8c8dbd11e3fcd4e533f385910b8fe8',
    'receipt.json': '319f466224b0e99f7ebd6906fcd25b27ca309a36f3fd9e2626dbe035236b8c13',
}
ARCHIVE = ROOT / 'e4-originals.tar.gz'
PART_SIZE = 64 * 1024 * 1024
MAX_BLOB = 100 * 1024 * 1024


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def digest(path):
    result = hashlib.sha256()
    with path.open('rb') as stream:
        for data in iter(lambda: stream.read(1024 * 1024), b''):
            result.update(data)
    return result.hexdigest()


def new_json(path, obj):
    with path.open('x', encoding='utf-8') as stream:
        json.dump(obj, stream, ensure_ascii=False, sort_keys=True, indent=2)
        stream.write('\n')


def relative(value):
    if not isinstance(value, str) or not value or '\\' in value or '\0' in value:
        raise ValueError('invalid relative path')
    path = PurePosixPath(value)
    if path.is_absolute() or '..' in path.parts or path.as_posix() != value:
        raise ValueError('unsafe relative path: ' + repr(value))
    return path


def original(path):
    cursor = ROOT
    if ROOT.is_symlink():
        raise ValueError('source root is a symlink')
    for part in path.relative_to(ROOT).parts:
        cursor /= part
        if cursor.is_symlink():
            raise ValueError('source path contains a symlink: ' + str(cursor))
    if not stat.S_ISREG(path.stat().st_mode):
        raise ValueError('source is not a regular file: ' + str(path))
    return path


def object_json(path):
    original(path)
    with path.open(encoding='utf-8') as stream:
        obj = json.load(stream)
    if not isinstance(obj, dict):
        raise ValueError('JSON object required: ' + str(path))
    return obj


def process_stat(pid):
    fields = Path('/proc', str(pid), 'stat').read_text().rsplit(')', 1)[1].split()
    return int(fields[1]), int(fields[2])  # parent PID, process group


def stopped_operator():
    op = object_json(ROOT / 'OPERATOR_RESULT.json')
    latch = object_json(ROOT / 'RUN_STARTED.json')
    lines = original(ROOT / 'OPERATOR_EVENTS.jsonl').read_text(encoding='utf-8').splitlines()
    last = json.loads(lines[-1]) if lines else {}
    if last.get('stage') != 'OPERATOR_FINISHED' or last.get('status') != op.get('status'):
        raise ValueError('operator final event is absent or differs from its result')
    if not isinstance(op.get('steps'), list) or any(not isinstance(s, dict) for s in op['steps']):
        raise ValueError('invalid operator steps')
    pids = [latch.get('pid')] + [s['pid'] for s in op['steps'] if s.get('pid') is not None]
    groups = [s.get('pgid', s.get('pid')) for s in op['steps'] if s.get('pid') is not None]
    if any(type(pid) is not int or pid <= 0 for pid in pids + groups):
        raise ValueError('invalid recorded PID/PGID')
    if not Path('/proc').is_dir():
        raise ValueError('/proc is required for scoped process checks')
    alive = [pid for pid in sorted(set(pids)) if Path('/proc', str(pid)).exists()]
    if alive:
        raise ValueError('recorded processes still exist: ' + repr(alive))
    ancestors = set()
    cursor = os.getpid()
    while cursor > 0 and cursor not in ancestors:
        ancestors.add(cursor)
        try:
            cursor = process_stat(cursor)[0]
        except (OSError, ValueError, IndexError):
            break
    scoped = []
    scope = str(ROOT)
    for proc in Path('/proc').iterdir():
        if not proc.name.isdigit() or int(proc.name) in ancestors:
            continue
        try:
            _, group = process_stat(int(proc.name))
            reasons = ['recorded_process_group'] if group in groups else []
            for label in ['cwd', 'exe']:
                try:
                    target = os.readlink(proc / label)
                    if target == scope or target.startswith(scope + '/'):
                        reasons.append(label)
                except OSError:
                    pass
            try:
                if scope.encode() in (proc / 'cmdline').read_bytes():
                    reasons.append('argv')
            except OSError:
                pass
            if reasons:
                scoped.append({'pid': int(proc.name), 'reasons': reasons})
        except (OSError, ValueError, IndexError):
            continue
    if scoped:
        raise ValueError('scoped processes remain; no signal sent: ' + repr(scoped))
    return op, latch, {'checked_utc': now(), 'recorded_pids': sorted(set(pids)),
                       'recorded_pgids': sorted(set(groups)), 'scoped_processes': [],
                       'excluded_packager_ancestor_pids': sorted(ancestors)}


def text_cell(value):
    return str(value if value is not None else '未記録').replace('|', '\\|').replace('\n', ' ')


def jst(value):
    try:
        return datetime.datetime.fromisoformat(value.replace('Z', '+00:00')).astimezone(
            datetime.timezone(datetime.timedelta(hours=9))).isoformat()
    except (AttributeError, TypeError, ValueError):
        return text_cell(value)


def main():
    op, latch, process_before = stopped_operator()
    own_source = original(Path(__file__).resolve())
    if DEST.exists() or DEST.is_symlink() or RECEIPT.exists() or RECEIPT.is_symlink():
        raise ValueError('new registration destination and receipt required')
    cursor = ROOT
    for part in DEST.relative_to(ROOT).parts:
        cursor /= part
        if cursor.is_symlink():
            raise ValueError('registration destination contains a symlink')
    DEST.mkdir(parents=True, exist_ok=False)
    checks, sources, used_sources = [], {}, set()
    completed = op.get('status') == 'COMPLETED_PENDING_CHAT'
    build_done = any(s.get('stage') == 'BUILD' and s.get('returncode') == 0 for s in op['steps'])

    def check(kind, good, **detail):
        checks.append({'kind': kind, 'status': 'PASS' if good else 'MISMATCH', **detail})

    def missing(path, required=False):
        checks.append({'kind': 'missing', 'status': 'NOT_GENERATED', 'path': str(path), 'required': required})

    def error(kind, path, exc):
        checks.append({'kind': kind, 'status': 'ERROR', 'path': str(path), 'error': str(exc)})

    def add(path, name, required=False):
        relative(name)
        if path in used_sources:
            return
        if not path.exists() and not path.is_symlink():
            missing(path, required)
            return
        try:
            original(path)
            if name in sources:
                raise ValueError('duplicate registration name: ' + name)
            sources[name] = path
            used_sources.add(path)
        except (OSError, ValueError) as exc:
            error('source_file', path, exc)

    def tree(path, prefix, required=False):
        if not path.exists() and not path.is_symlink():
            missing(path, required)
            return
        if path.is_symlink() or not path.is_dir():
            error('source_directory', path, 'not an ordinary directory')
            return
        def onerror(exc):
            error('source_directory', exc.filename, exc)
        for base, dirs, names in os.walk(path, followlinks=False, onerror=onerror):
            base = Path(base)
            for name in list(dirs):
                if (base / name).is_symlink():
                    error('source_directory', base / name, 'symlink directory')
                    dirs.remove(name)
            dirs.sort()
            for name in sorted(names):
                file = base / name
                add(file, prefix + '/' + file.relative_to(path).as_posix(), True)

    # An externally redirected packager log is live, not a computation original.
    active_output_inodes = set()
    for fd in [1, 2]:
        try:
            info = os.fstat(fd)
            active_output_inodes.add((info.st_dev, info.st_ino))
        except OSError:
            pass
    reserved = {'REGISTRATION_PREPARED.json', 'README.md', 'RUN_IDENTITY.json',
                'RAW_COPY_INVENTORY.json', 'POSTRUN_IDENTITY_CHECKS.json',
                'ARCHIVE_MEMBERS.json', 'ARCHIVE_STORAGE.json', 'RESULT_SHA256SUMS.txt'}
    required_root = {'OPERATOR_RESULT.json', 'OPERATOR_EVENTS.jsonl', 'RUN_STARTED.json',
                     'INPUT_IDENTITY.json', 'OPERATOR_PREFLIGHT.json',
                     'PRECEDING_STAGE_REGISTRATION.json'}
    for name in sorted(required_root):
        add(ROOT / name, name, True)
    for path in sorted(ROOT.iterdir()):
        if path.name.startswith('.') or path.name in reserved or path.suffix not in {'.log', '.json', '.jsonl', '.txt'}:
            continue
        if path.is_file():
            info = path.stat()
            if (info.st_dev, info.st_ino) not in active_output_inodes:
                add(path, path.name)
    add(BUNDLE / 'E4_RUN.log', 'E4_RUN.log')
    for step in op['steps']:
        if isinstance(step.get('log'), str):
            try:
                name = relative(step['log']).as_posix()
                add(ROOT / name, 'logs/' + name, step.get('pid') is not None)
            except ValueError as exc:
                error('operator_log_path', step['log'], exc)
    for folder in sorted(ROOT.iterdir()):
        if folder.is_dir() and not folder.is_symlink() and folder.name.endswith('RUN'):
            for path in sorted(folder.rglob('*.log')):
                add(path, 'logs/' + path.relative_to(ROOT).as_posix())
    tree(BUNDLE / 'build', 'build', build_done or completed)
    tree(ROOT / 'e4_output', 'e4_output', completed)
    tree(ROOT / 'bench', 'bench', completed)
    tree(ROOT / 'approved', 'provenance/approved', True)
    tree(REFERENCE, 'provenance/reference_bench_20261126', True)
    if (ROOT / 'reference_record').exists():
        tree(ROOT / 'reference_record', 'provenance/reference_record')
    for path, name in [(BUNDLE_ARCHIVE, 'provenance/' + BUNDLE_ARCHIVE.name),
                       (ROOT / 'operator_once.py', 'provenance/operator_once.py'),
                       (ROOT / 'bench_receipt_record_run2.py', 'provenance/bench_receipt_record_run2.py'),
                       (ROOT / 'e4_register_once.py', 'provenance/e4_register_once.py'),
                       (own_source, 'provenance/package_result.py')]:
        add(path, name, True)
    for name in ['MANIFEST.sha256', 'MANIFEST.json', 'SOURCE_LOCK.json', 'README_PC.md']:
        add(BUNDLE / name, 'provenance/bundle/' + name, True)
    for name in ['receipt.json', 'BUDGET.json']:
        if not (ROOT / 'bench' / name).is_file():
            missing(ROOT / 'bench' / name, completed)

    inventory = []
    for name, path in sorted(sources.items()):
        try:
            info = path.stat()
            inventory.append({'registered_path': name, 'source_path': str(path),
                              'bytes': info.st_size, 'sha256': digest(path),
                              'source_mtime_ns': info.st_mtime_ns, 'mode': stat.S_IMODE(info.st_mode)})
        except OSError as exc:
            error('source_hash', path, exc)
    archived = any(row['bytes'] > MAX_BLOB for row in inventory)
    archive_storage = None
    if archived:
        if ARCHIVE.exists() or ARCHIVE.is_symlink():
            raise ValueError('archive work path already exists; no overwrite')
        with ARCHIVE.open('xb') as raw:
            with gzip.GzipFile(filename='', fileobj=raw, mode='wb', compresslevel=9, mtime=0) as gz:
                with tarfile.open(fileobj=gz, mode='w|', format=tarfile.PAX_FORMAT) as tar:
                    for row in inventory:
                        info = tarfile.TarInfo(row['registered_path'])
                        info.size, info.mode, info.mtime = row['bytes'], row['mode'], 0
                        info.uid = info.gid = 0
                        info.uname = info.gname = ''
                        with Path(row['source_path']).open('rb') as data:
                            tar.addfile(info, data)
        expected = {row['registered_path']: row for row in inventory}
        seen = set()
        with tarfile.open(ARCHIVE, 'r|gz') as tar:
            for member in tar:
                if member.name in seen or member.name not in expected or not member.isfile():
                    check('archive_member', False, name=member.name, reason='unexpected or duplicate member')
                    continue
                seen.add(member.name)
                value = hashlib.sha256()
                count = 0
                stream = tar.extractfile(member)
                if stream is None:
                    check('archive_member', False, name=member.name, reason='stream absent')
                    continue
                with stream:
                    for chunk in iter(lambda: stream.read(1024 * 1024), b''):
                        value.update(chunk)
                        count += len(chunk)
                row = expected[member.name]
                row['archive_sha256'] = value.hexdigest()
                row['archive_bytes'] = count
                check('archive_member', value.hexdigest() == row['sha256'] and count == member.size == row['bytes'],
                      name=member.name)
        check('archive_member_set', seen == set(expected))
        total = ARCHIVE.stat().st_size
        whole = digest(ARCHIVE)
        split = total > PART_SIZE
        stored = []
        with ARCHIVE.open('rb') as source:
            remaining, index = total, 1
            while remaining:
                name = ARCHIVE.name + ('.part' + str(index).zfill(4) if split else '')
                size, written = min(PART_SIZE, remaining), 0
                with (DEST / name).open('xb') as target:
                    while written < size:
                        data = source.read(min(1024 * 1024, size - written))
                        if not data:
                            raise ValueError('archive copy reached EOF early')
                        target.write(data)
                        written += len(data)
                stored.append({'path': name, 'bytes': written, 'sha256': digest(DEST / name)})
                remaining -= written
                index += 1
            check('archive_source_length', source.read(1) == b'')
        combined = hashlib.sha256()
        for part in stored:
            with (DEST / part['path']).open('rb') as data:
                for chunk in iter(lambda: data.read(1024 * 1024), b''):
                    combined.update(chunk)
        check('archive_registered_concatenation', combined.hexdigest() == whole)
        archive_storage = {'archive_name': ARCHIVE.name, 'source_work_path': str(ARCHIVE),
                           'bytes': total, 'sha256': whole, 'mode': 'parts' if split else 'single',
                           'part_bytes': PART_SIZE, 'files': stored}
    for row in inventory:
        row['inline'] = not archived or row['bytes'] < PART_SIZE
        if not row['inline']:
            continue
        target = DEST / row['registered_path']
        target.parent.mkdir(parents=True, exist_ok=True)
        with Path(row['source_path']).open('rb') as source, target.open('xb') as output:
            shutil.copyfileobj(source, output, 1024 * 1024)
        shutil.copystat(row['source_path'], target, follow_symlinks=False)
        check('copy_bytes', digest(target) == row['sha256'], path=row['registered_path'])

    def manifest(directory, filename, required=False):
        path = directory / filename
        if not path.is_file():
            missing(path, required)
            return
        original(path)
        before = digest(path)
        with (DEST / 'POSTRUN_HASH_CHECKS.log').open('ab') as log:
            log.write(('CHECK ' + str(path) + '\n').encode())
            log.flush()
            run = subprocess.run(['sha256sum', '-c', filename], cwd=directory,
                                 stdout=log, stderr=subprocess.STDOUT, check=False)
        check('producer_manifest', run.returncode == 0, path=str(path), returncode=run.returncode)
        check('producer_manifest_unchanged', digest(path) == before, path=str(path))

    manifest(BUNDLE, 'MANIFEST.sha256', True)
    manifest(BUNDLE / 'build', 'BUILD.sha256', build_done or completed)
    manifest(ROOT / 'e4_output', 'RESULT_SHA256SUMS.txt', completed)
    check('bundle_commit', op.get('bundle_commit') == PIN, observed=op.get('bundle_commit'))
    check('approval_ids', op.get('approvals') == APPROVALS, observed=op.get('approvals'))
    check('previous_registration', op.get('previous_primary_result_commit') == PREVIOUS,
          observed=op.get('previous_primary_result_commit'))
    check('previous_e4_registration', op.get('previous_e4_result_commit') == PREVIOUS_E4,
          observed=op.get('previous_e4_result_commit'))
    check('approved_attempt', op.get('attempt') == 2)
    check('no_automatic_retry', op.get('automatic_retry') is False)
    check('no_previous_attempt_reuse', op.get('previous_attempt_reused') is False)
    check('no_reexecution', op.get('reexecution') is False)
    check('no_added_limits', op.get('added_time_or_memory_limits') is False)
    check('user_order_decision', op.get('user_order_decision') == ORDER_DECISION)
    if 'order_ruling_commit' in op:
        check('operator_order_ruling_commit', op['order_ruling_commit'] == ORDER_RULING_COMMIT)
    preceding = None
    if PRECEDING_RECORD.is_file():
        try:
            preceding = object_json(PRECEDING_RECORD)
            expected_order = {'stage': 'LAGRANGE_CHECK', 'repository': 'cotaxxxx/GeoEnclosure',
                              'branch': 'dig/lagrange-points-check-result-20261208',
                              'registration_complete': True, 'order_decision': ORDER_DECISION}
            check('preceding_stage_registration_schema',
                  all(preceding.get(key) == value for key, value in expected_order.items())
                  and preceding.get('registration_complete') is True
                  and isinstance(preceding.get('commit'), str)
                  and re.fullmatch(r'[0-9a-f]{40}', preceding['commit']) is not None)
            check('preceding_stage_operator_copy', op.get('preceding_stage_registration') == preceding)
            check('preceding_stage_record_sha256',
                  op.get('preceding_stage_registration_sha256') == digest(PRECEDING_RECORD))
            if 'order_ruling_commit' in preceding:
                check('preceding_order_ruling_commit', preceding['order_ruling_commit'] == ORDER_RULING_COMMIT)
        except (OSError, ValueError, TypeError) as exc:
            error('preceding_stage_registration', PRECEDING_RECORD, exc)
    if BUNDLE_ARCHIVE.is_file():
        check('bundle_archive_sha256', digest(BUNDLE_ARCHIVE) == BUNDLE_SHA)
    helper = ROOT / 'bench_receipt_record_run2.py'
    if helper.is_file():
        check('receipt_helper_sha256', digest(helper) == op.get('receipt_helper_sha256'))
    else:
        missing(helper, True)
    check('reference_commit', op.get('reference_commit') == APPROVALS['judge_e4_execution_approval'])
    check('reference_repository_path', op.get('reference_repository_path') == REFERENCE_REPO_PATH)
    check('reference_hash_metadata', op.get('reference_files_sha256') == REFERENCE_HASHES)
    for name, fixed_hash in REFERENCE_HASHES.items():
        path = REFERENCE / name
        if path.is_file():
            check('fixed_reference_file', digest(path) == fixed_hash, path=str(path))
        else:
            missing(path, True)
    # Preserve both the initial approval and the amended document, under any
    # distinct filenames selected by the operator in ROOT/approved/.
    approval_documents = {commit: [] for commit in APPROVAL_DOCUMENT_BLOBS}
    for row in inventory:
        path = Path(row['source_path'])
        if path.is_relative_to(ROOT / 'approved'):
            data = path.read_bytes()
            blob = hashlib.sha1(b'blob ' + str(len(data)).encode('ascii') + b'\0' + data).hexdigest()
            for commit, expected_blob in APPROVAL_DOCUMENT_BLOBS.items():
                if blob == expected_blob:
                    approval_documents[commit].append(row['registered_path'])
    for commit, paths in approval_documents.items():
        check('approval_document_preserved', bool(paths), commit=commit,
              expected_git_blob=APPROVAL_DOCUMENT_BLOBS[commit], registered_paths=paths)
    for row in inventory:
        path = original(Path(row['source_path']))
        info = path.stat()
        check('original_unchanged', digest(path) == row['sha256']
              and info.st_size == row['bytes'] and info.st_mtime_ns == row['source_mtime_ns'],
              path=row['registered_path'])
    again, _, process_after = stopped_operator()
    check('operator_record_unchanged', again == op)
    failures = [c for c in checks if c['status'] in {'MISMATCH', 'ERROR'}
                or c['status'] == 'NOT_GENERATED' and c.get('required')]
    missing_rows = [c for c in checks if c['status'] == 'NOT_GENERATED']
    integrity = 'FAILED' if failures else 'PASS_WITH_NOT_GENERATED' if missing_rows else 'PASS'
    byte_kinds = {'source_file', 'source_directory', 'source_hash', 'archive_member', 'archive_member_set',
                  'archive_source_length', 'archive_registered_concatenation', 'copy_bytes', 'original_unchanged'}
    source_ok = not any(c['kind'] in byte_kinds and c['status'] in {'MISMATCH', 'ERROR'} for c in checks)
    native = op.get('e4_native_case_statuses', [])
    new_json(DEST / 'RAW_COPY_INVENTORY.json', {'files': inventory, 'count': len(inventory),
             'archive_used': archived, 'not_generated': missing_rows})
    new_json(DEST / 'ARCHIVE_MEMBERS.json', {'archive_used': archived,
             'members': inventory if archived else [], 'archive_storage': archive_storage})
    new_json(DEST / 'ARCHIVE_STORAGE.json', archive_storage or {'mode': 'not_needed'})
    new_json(DEST / 'POSTRUN_IDENTITY_CHECKS.json', {'registration_checks_status': integrity,
             'source_copy_checks_passed': source_ok, 'checks': checks,
             'process_exit_before': process_before, 'process_exit_after': process_after,
             'scientific_code_executed': False, 'git_operations_performed': False})
    new_json(DEST / 'RUN_IDENTITY.json', {'schema': 'shape_st_e4_result_registration_v1',
             'operator_status': op.get('status'), 'operator_reason': op.get('reason'),
             'bundle_commit': PIN, 'approvals': APPROVALS, 'previous_primary_result_commit': PREVIOUS,
             'previous_e4_result_commit': PREVIOUS_E4, 'attempt': 2, 'automatic_retry': False,
             'preceding_stage_registration': preceding,
             'preceding_stage_registration_sha256': op.get('preceding_stage_registration_sha256'),
             'user_order_decision': ORDER_DECISION,
             'order_ruling_commit': ORDER_RULING_COMMIT,
             'approval_section_4_superseded_by_section_5': True,
             'approval_documents': approval_documents,
             'reference_commit': op.get('reference_commit'),
             'reference_repository_path': REFERENCE_REPO_PATH,
             'reference_files_sha256': REFERENCE_HASHES,
             'evidence_grade': 'DIAGNOSTIC_ONLY', 'scientific_judgment': 'PENDING_CHAT_AND_JUDGE',
             'e4_native_case_statuses': native, 'main_launched': op.get('main_launched'),
             'started_utc': op.get('started_utc'), 'finished_utc': op.get('finished_utc'),
             'frozen_utc': now(), 'registration_checks_status': integrity,
             'original_manifests_modified': False, 'archive_storage': archive_storage})
    lines = ['# SHAPE s,t E4 RUN2 研究PC結果（2026-12-08）', '',
             '**DIAGNOSTIC_ONLY。数学的な採否は chat の監査と Judge の判断に委ねる。**', '',
             '- 操作の状態（原記録）：`' + text_cell(op.get('status')) + '`。',
             '- 原本登録の照合：`' + integrity + '`。計算の状態と区別する。',
             '- 停止理由（原文）：' + text_cell(op.get('reason')), '',
             '## 固定した対象', '', '- 束：`' + PIN + '`。',
             '- 束archive SHA-256：`' + BUNDLE_SHA + '`。',
             '- E4承認：`' + APPROVALS['judge_e4_execution_approval'] + '`。',
             '- ①の既登録結果：`' + PREVIOUS + '`。',
             '- 初回E4の停止結果：`' + PREVIOUS_E4 + '`。元登録は削除・置換していない。',
             '- 今回は新承認による RUN2 の一回。科学的な設定は同じ束で固定する。',
             '- 順序変更の正式裁定：`' + ORDER_RULING_COMMIT + '` の同承認文書§5。実行承認IDは `aaa101106737ebf2e178c26aa8ae8f0a1ad4df72` のまま。',
             '- 他の監査・承認IDは `RUN_IDENTITY.json` と無変更の `OPERATOR_RESULT.json` に記録した。', '',
             '## 実行の順序', '',
             'Judgeの順序変更を正式記録した追記§5に従い、実行中の③を完了・登録してからこの RUN2 を一回実施する。同追記が§4を置き換え、同時実行はしない。aaa...の元の承認文書と1c0a...の追記済み文書を両方、無変更で保全し、Git blobで同一性を確認した。',
             '- 直前の③の登録commit（メタデータのみ）：`' + text_cell(preceding.get('commit') if preceding else None) + '`。',
             '- 順序の確認記録：`PRECEDING_STAGE_REGISTRATION.json`。③のソース・計算結果はこの登録処理から読み込まない。', '',
             '## 実行記録', '', '- 開始（日本時間）：' + jst(op.get('started_utc')),
             '- 終了（日本時間）：' + jst(op.get('finished_utc')),
             '- 操作全体の壁時計秒：' + text_cell(op.get('wall_seconds')),
             '- E4 主実行の起動：`' + text_cell(op.get('main_launched')) + '`。', '',
             '| 段階 | 状態 | 終了コード | 壁時計秒 | 子CPU秒 |', '|---|---|---:|---:|---:|']
    for step in op['steps']:
        lines.append('| ' + ' | '.join(text_cell(step.get(k)) for k in
                     ['stage', 'status', 'returncode', 'wall_seconds', 'child_cpu_seconds']) + ' |')
    lines += ['', '変更した運用手順は bench の起動を11/26の形（GER2引数・cwd・-Iを含む）へ訂正したことと、新しいE4承認IDである。入力、八組、回数予算、分割、深さ、角度段階、精度、合否基準を変更していない。この承認されたRUN2内では追加起動・自動再試行を行わない。E4の予算は承認されたbench較正とランナーの内部時計による。①の3時間・8GB制限やE1–E3の6000秒制限は加えていない。', '',
              '## E4のケース状態（operatorの記録）', '']
    if native:
        lines += ['```json', json.dumps(native, ensure_ascii=False, sort_keys=True, indent=2), '```']
    else:
        lines += ['ケース状態は未記録。E4の結果が生成されていない場合も、先行段階の原本と停止理由を保全した。']
    lines += ['', 'COVERED、BUDGET、UNRESOLVED、NONPOSITIVE、INCONSISTENT、PARTIALを別の状態として保存する。終了コード0や登録照合のPASSを数学的な合格へ読み替えない。', '',
              '## 保存内容と登録確認', '',
              '- `build/`、`bench/`、存在する `e4_output/` の全ファイル、空のログ、途中状態、未実行を示す記録を保存した。benchの8本のログ・capture・receipt・BUDGETは、存在するものを保存し、未生成のものは補わない。',
              '- 元のマニフェストは変更していない。`INPUT_IDENTITY.json` の準備時のフラグも変更せず、実行状態は操作記録で区別する。',
              '- 承認文書、11/26の固定bench参照11ファイル、元の束archive、運用ラッパー、RUN2のreceipt作成器、登録スクリプトは `provenance/` に保存した。参照への登録時確認はSHA-256だけで、benchを再実行していない。',
              '- 全PIDの終了、記録されたprocess groupと作業先に属するプロセスの不在を読み取り専用で確認した。停止のためのシグナルは登録処理から送っていない。',
              '- 登録処理の子コマンドは既存マニフェストへの `sha256sum -c` だけ。核、bench、E4、台帳の数学検算、Gitは起動していない。',
              '- 未生成件数：' + str(len(missing_rows)) + '。照合失敗件数：' + str(len(failures)) + '。',
              '- 個別のパス・バイト数・SHAは `RAW_COPY_INVENTORY.json`、照合の成否は `POSTRUN_IDENTITY_CHECKS.json` を参照。', '',
              '## 原本の照合と復元', '', '```bash', 'set -e', 'sha256sum -c RESULT_SHA256SUMS.txt']
    if archive_storage:
        if archive_storage['mode'] == 'parts':
            lines.append('cat e4-originals.tar.gz.part[0-9][0-9][0-9][0-9] > e4-originals.tar.gz')
        lines += ["printf '%s  %s\\n' '" + archive_storage['sha256'] + "' 'e4-originals.tar.gz' | sha256sum -c -",
                  'tar -xzf e4-originals.tar.gz']
    lines += ['if [ -f e4_output/RESULT_SHA256SUMS.txt ]; then',
              '  (cd e4_output && sha256sum -c RESULT_SHA256SUMS.txt)', 'fi', '```', '']
    if archive_storage:
        lines += ['単一原本が100MiBを超えたため、全保存原本を損失なくarchive化した。登録先には64MiB未満の原本を併記し、archiveは必要に応じて固定64MiB partsにした。全memberのパス・サイズ・SHAと、実際のpartsを連結したSHAを照合している。`ARCHIVE_MEMBERS.json` と `ARCHIVE_STORAGE.json` を参照。', '']
    else:
        lines += ['今回の保存原本は通常ファイルとして登録した。archiveは不要だった。', '']
    lines += ['復元とバイト照合のために科学計算を再起動する必要はない。', '']
    with (DEST / 'README.md').open('x', encoding='utf-8') as stream:
        stream.write('\n'.join(lines))
    files = sorted(p for p in DEST.rglob('*') if p.is_file())
    oversize = [p.relative_to(DEST).as_posix() for p in files if p.stat().st_size > MAX_BLOB]
    if oversize:
        raise ValueError('oversized registered files remain: ' + repr(oversize))
    outer = DEST / 'RESULT_SHA256SUMS.txt'
    with outer.open('x', encoding='utf-8') as stream:
        for path in files:
            stream.write(digest(path) + '  ' + path.relative_to(DEST).as_posix() + '\n')
    outer_bad = []
    for line in outer.read_text(encoding='utf-8').splitlines():
        expected, name = line.split('  ', 1)
        if digest(DEST / name) != expected:
            outer_bad.append(name)
    ready = not failures and not outer_bad and source_ok
    receipt = {'schema': 'shape_st_e4_registration_prepared_v1', 'destination': str(DEST),
               'prefix': PREFIX, 'status': 'READY' if ready else 'CHECK_FAILED', 'ready': ready,
               'attempt': 2, 'approval_commit': APPROVALS['judge_e4_execution_approval'],
               'previous_e4_result_commit': PREVIOUS_E4,
               'preceding_stage_registration': preceding,
               'user_order_decision': ORDER_DECISION,
               'order_ruling_commit': ORDER_RULING_COMMIT,
               'registration_checks_status': integrity, 'source_copy_checks_passed': source_ok,
               'operator_status': op.get('status'), 'file_count': len(files) + 1,
               'total_bytes': sum(p.stat().st_size for p in files) + outer.stat().st_size,
               'outer_manifest_sha256': digest(outer), 'outer_manifest_mismatches': outer_bad,
               'archive_storage': archive_storage, 'prepared_utc': now(),
               'scientific_code_executed': False, 'git_operations_performed': False}
    new_json(RECEIPT, receipt)
    print(json.dumps(receipt, ensure_ascii=False, sort_keys=True), flush=True)
    return 0 if ready else 2


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, TypeError, tarfile.TarError) as exc:
        print('STOP: registration preparation failed: ' + str(exc), file=sys.stderr)
        raise SystemExit(2)
