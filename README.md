# Virtual Master League

A football league management project covering teams, transfers, competitions and standings. The full application uses Django, PostgreSQL, Redis and Celery, with a web client and a Capacitor mobile build.

## Scheduling a season

[fixtures.py](fixtures.py) isolates the pairing logic from the tournament engine. The sample keeps input order deterministic so a schedule can be reproduced without a database.

1. Fix one team and rotate the remaining teams after each round.
2. Pair opposite positions. An extra empty position gives one team a bye when the league has an odd number of teams.
3. Reverse home and away assignments for the return leg.

| Teams | Rounds including return leg | Matches | Byes per round |
| ---: | ---: | ---: | ---: |
| 4 | 6 | 12 | 0 |
| 5 | 10 | 20 | 1 |

## Run the sample

Run `python fixtures.py` with Python 3.10 or later. No dependencies are required. The script checks leagues of 2 through 20 teams, then prints a six-round schedule for A, B, C and D.

The checks verify that each ordered pair occurs exactly once and that each round has the expected number of distinct participants. Calendar dates, cup breaks and database writes stay in the full application.
