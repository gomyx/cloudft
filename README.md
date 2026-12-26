# cloudft

Clock page CLK2612262130A, published 2026-12-26 21:30 UTC.

On a muggy morning the clouds sit low enough to swallow the hilltops.

This folder holds `cloudft`, a short script for the height of the cloud base from temperature and dew point, with no packages to install.

## Source

Nothing is hidden; this is the complete `cloudft.py`:

```python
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
```
## Worked values

For a quick lookup without running `cloudft`, scan the grid below.

| temp_c | dew_c | cloudft says |
|---|---|---|
| 12 | -2 | 1750 metres above ground |
| 12 | 3 | 1125 metres above ground |
| 12 | 7 | 625 metres above ground |
| 12 | 9 | 375 metres above ground |
| 12 | 11 | 125 metres above ground |
| 16 | -2 | 2250 metres above ground |
| 16 | 3 | 1625 metres above ground |
| 16 | 7 | 1125 metres above ground |
| 16 | 9 | 875 metres above ground |
| 16 | 11 | 625 metres above ground |
| 20 | -2 | 2750 metres above ground |
| 20 | 3 | 2125 metres above ground |
| 20 | 7 | 1625 metres above ground |
| 20 | 9 | 1375 metres above ground |
| 20 | 11 | 1125 metres above ground |
| 25 | -2 | 3375 metres above ground |
| 25 | 3 | 2750 metres above ground |
| 25 | 7 | 2250 metres above ground |
| 25 | 9 | 2000 metres above ground |
| 25 | 11 | 1750 metres above ground |
| 31 | -2 | 4125 metres above ground |
| 31 | 3 | 3500 metres above ground |
| 31 | 7 | 3000 metres above ground |
| 31 | 9 | 2750 metres above ground |
| 31 | 11 | 2500 metres above ground |

## Assumptions

The rule of 125 metres per degree of spread works for fair weather heaps of cloud, not for flat sheets or fog.

## Errors

There are no options or config files for `cloudft`. Give it the wrong number of values and it exits after showing usage. Values that cannot be parsed as floats stop it with a traceback.

## Sample calls

What a terminal shows when `cloudft` is run over those inputs.

```console
$ python3 cloudft.py 12 -2
1750 metres above ground
$ python3 cloudft.py 12 3
1125 metres above ground
$ python3 cloudft.py 12 7
625 metres above ground
$ python3 cloudft.py 12 9
375 metres above ground
$ python3 cloudft.py 12 11
125 metres above ground
$ python3 cloudft.py 16 -2
2250 metres above ground
$ python3 cloudft.py 16 3
1625 metres above ground
$ python3 cloudft.py 16 7
1125 metres above ground
$ python3 cloudft.py 16 9
875 metres above ground
$ python3 cloudft.py 16 11
625 metres above ground
$ python3 cloudft.py 20 -2
2750 metres above ground
$ python3 cloudft.py 20 3
2125 metres above ground
$ python3 cloudft.py 20 7
1625 metres above ground
$ python3 cloudft.py 20 9
1375 metres above ground
$ python3 cloudft.py 20 11
1125 metres above ground
$ python3 cloudft.py 25 -2
3375 metres above ground
$ python3 cloudft.py 25 3
2750 metres above ground
$ python3 cloudft.py 25 7
2250 metres above ground
$ python3 cloudft.py 25 9
2000 metres above ground
$ python3 cloudft.py 25 11
1750 metres above ground
$ python3 cloudft.py 31 -2
4125 metres above ground
$ python3 cloudft.py 31 3
3500 metres above ground
$ python3 cloudft.py 31 7
3000 metres above ground
$ python3 cloudft.py 31 9
2750 metres above ground
$ python3 cloudft.py 31 11
2500 metres above ground
```

## Run it

From the folder holding `cloudft.py`, type:

```sh
python3 cloudft.py 20 7
```

The reply from `cloudft` is:

```
1625 metres above ground
```

The order is temp_c, dew_c; decimals are fine.

## Import it

To reuse the sum, import `calc` from `cloudft`; no unit text is attached:

```python
>>> from cloudft import calc
>>> calc(20.0, 7.0)
1625
```

