"""Round-robin pairings extracted from the league scheduling workflow."""
from itertools import permutations


def fixtures(teams, double=True):
    """Yield rounds of (home, away) pairs for distinct team names."""
    ring = list(teams)
    if None in ring or len(set(ring)) != len(ring):
        raise ValueError('Use unique team names and reserve None for byes')
    if len(ring) < 2:
        return
    if len(ring) % 2:
        ring.append(None)
    for leg in range(2 if double else 1):
        for week in range(len(ring) - 1):
            games = []
            for i in range(len(ring) // 2):
                a, b = ring[i], ring[-1-i]
                if a is None or b is None:
                    continue
                swap = week % 2 == (1 if i == 0 else 0)
                games.append((b, a) if swap != bool(leg) else (a, b))
            yield games
            ring = [ring[0], ring[-1], *ring[1:-1]]


if __name__ == '__main__':
    for size in range(2, 21):
        teams = list(range(size))
        rounds = list(fixtures(teams))
        games = [game for week in rounds for game in week]
        assert sorted(games) == sorted(permutations(teams, 2))
        for week in rounds:
            assert len({t for pair in week for t in pair}) == 2 * (size // 2)
    for n, week in enumerate(fixtures('ABCD'), 1):
        print(n, week)
