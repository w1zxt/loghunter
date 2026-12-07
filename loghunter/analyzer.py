import json
import re
from collections import Counter
from datetime import datetime, timezone
from urllib.parse import urlsplit

ACCESS = re.compile(r'^\S+ \S+ \S+ \[([^\]]+)\] "(\S+) ([^ ]+) HTTP/[^"]+" (\d{3}) (?:\d+|-)')
LEVELS = {'DEBUG', 'INFO', 'WARNING', 'WARN', 'ERROR', 'CRITICAL', 'FATAL'}


def parse(line):
    if line.lstrip().startswith('{'):
        row = json.loads(line)
        if not isinstance(row, dict):
            raise ValueError('Expected object')
        ts = row.get('timestamp') or row.get('time')
        dt = datetime.fromisoformat(ts.replace('Z', '+00:00')) if isinstance(ts, str) else None
        status = row.get('status')
        status = int(status) if status is not None else None
        raw_path = row.get('path') or row.get('route')
        path = urlsplit(raw_path).path if isinstance(raw_path, str) else None
        level = str(row.get('level', '')).upper()
        if level not in LEVELS:
            level = None
        if status is None and level is None:
            raise ValueError('Missing status or level')
    else:
        match = ACCESS.match(line)
        if not match:
            raise ValueError('Unrecognized line')
        ts, method, raw_path, status = match.groups()
        dt = datetime.strptime(ts, '%d/%b/%Y:%H:%M:%S %z')
        status = int(status)
        path = urlsplit(raw_path).path
        level = None
    if status is not None and not 100 <= status <= 599:
        raise ValueError('Invalid HTTP status')
    if dt is not None:
        dt = dt.replace(tzinfo=timezone.utc) if dt.tzinfo is None else dt.astimezone(timezone.utc)
    return status, path, level, dt


def analyze(lines):
    codes, paths, levels, buckets = Counter(), Counter(), Counter(), Counter()
    total = invalid = errors = 0
    for line in lines:
        if not line.strip():
            continue
        total += 1
        try:
            if len(line) > 65536:
                raise ValueError('Line too long')
            status, path, level, dt = parse(line)
        except (ValueError, TypeError, OverflowError):
            invalid += 1
            continue
        if status is not None:
            codes[str(status)] += 1
        if path:
            paths[path] += 1
        if level:
            levels[level] += 1
        if dt:
            buckets[dt.strftime('%Y-%m-%dT%H:00Z')] += 1
        if (status is not None and status >= 500) or level in {'ERROR', 'CRITICAL', 'FATAL'}:
            errors += 1
    valid = total - invalid
    return {'total': total, 'valid': valid, 'invalid': invalid, 'errors': errors,
            'error_rate': round(errors / valid, 4) if valid else 0,
            'status_codes': dict(codes), 'top_paths': dict(paths.most_common(20)),
            'levels': dict(levels), 'hourly_utc': dict(sorted(buckets.items()))}
