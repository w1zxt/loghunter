import argparse
import json
from pathlib import Path
from .analyzer import analyze


def main():
    p = argparse.ArgumentParser(description='Summarize access logs and JSONL logs.')
    p.add_argument('log', type=Path)
    p.add_argument('--output', type=Path)
    a = p.parse_args()
    try:
        with a.log.open(encoding='utf-8', errors='replace') as source:
            result = analyze(source)
        data = json.dumps(result, indent=2, ensure_ascii=True)
        if a.output:
            with a.output.open('x', encoding='utf-8') as f:
                f.write(data + '\n')
        else:
            print(data)
    except OSError as e:
        p.exit(1, str(e) + '\n')


if __name__ == '__main__':
    main()
