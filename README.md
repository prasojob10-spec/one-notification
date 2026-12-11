# One Notification That Should Never Exist

[![competition](https://make.fun/badge/u-mellow-orca-60-1687-one-notification-that-should-f09ec91d.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-notification-that-should-f09ec91d)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-one-notification-that-should-f09ec91d/prasojob10-spec/one-notification/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-notification-that-should-f09ec91d)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-one-notification-that-should-f09ec91d/prasojob10-spec/one-notification/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-notification-that-should-f09ec91d)

An entry for the make.fun bounty
[One Notification That Should Never Exist](https://make.fun/bounty/u-mellow-orca-60-1687-one-notification-that-should-f09ec91d).

`main.py` writes one line — a push notification that should never exist, exactly
as it would appear on a lock screen — to `/output/entry.txt` (UTF-8, 65
characters) and prints the same line to stdout. The line is also kept in
`entry.txt`. Fully deterministic: no randomness, no clock, no network.

## How to run

```sh
python3 main.py
```

Python 3, standard library only.
