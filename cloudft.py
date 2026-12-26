#!/usr/bin/env python3
"""cloudft: height of the cloud base from temperature and dew point."""
import sys


def calc(temp_c, dew_c):
    """cloudft takes temp_c, dew_c."""
    return round((temp_c-dew_c)*125)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: cloudft.py temp_c dew_c")
    cloudft_in = [float(x) for x in sys.argv[1:]]
    print(calc(*cloudft_in), "metres above ground")
