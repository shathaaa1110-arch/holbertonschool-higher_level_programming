#!/usr/bin/python3
"""Read access logs and report cumulative file sizes and status counts."""
import sys


def print_stats(total_size, status_codes):
    """Print the total size followed by observed status codes in order."""
    print("File size: {}".format(total_size))
    for code in sorted(status_codes):
        if status_codes[code]:
            print("{}: {}".format(code, status_codes[code]))


if __name__ == "__main__":
    codes = dict.fromkeys(("200", "301", "400", "401", "403", "404",
                           "405", "500"), 0)
    total = 0
    count = 0
    try:
        for line in sys.stdin:
            parts = line.split()
            try:
                size = int(parts[-1])
                status = parts[-2]
            except (ValueError, IndexError):
                pass
            else:
                total += size
                if status in codes:
                    codes[status] += 1
            count += 1
            if count % 10 == 0:
                print_stats(total, codes)
    finally:
        print_stats(total, codes)
