"""Sample CSV records without replacement using memory proportional to k."""
import argparse
import csv
import random
import sys
from pathlib import Path


def sample_rows(rows, k, rng):
    if k < 0:
        raise ValueError('sample size must be non-negative')
    sample = []
    for pos, row in enumerate(rows):
        if pos < k:
            sample.append((pos, row))
        elif k:
            slot = rng.randrange(pos + 1)
            if slot < k:
                sample[slot] = (pos, row)
    return [row for _, row in sorted(sample)]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv_file', help='UTF-8 CSV filename, or - for stdin')
    parser.add_argument('-k', type=int, required=True, metavar='N')
    parser.add_argument('--seed', type=int, default=0, help='repeatable random seed (default: 0)')
    args = parser.parse_args(argv)
    if args.k < 0:
        parser.error('-k must be non-negative')
    file = None
    try:
        if args.csv_file != '-':
            file = Path(args.csv_file).open(encoding='utf-8-sig', newline='')
        rows = csv.reader(file if file is not None else sys.stdin, strict=True)
        header = next(rows, None)
        if header is not None:
            sample = sample_rows(rows, args.k, random.Random(args.seed))
            writer = csv.writer(sys.stdout, lineterminator='\n')
            writer.writerow(header)
            writer.writerows(sample)
    except (OSError, UnicodeError, csv.Error) as exc:
        parser.exit(2, f'reservoir-rows: {exc}\n')
    finally:
        if file is not None:
            file.close()
    return 0


if __name__ == '__main__':
    sys.exit(main())
