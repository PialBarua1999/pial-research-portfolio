"""Teaching demo only. Synthetic policy scores, not validated research or real savings.
Run: python lab-examples/policy_demo.py  (designed to run with Python 3.15.2)
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class Region:
    name: str
    carbon: float          # synthetic carbon intensity, gCO2/kWh
    deadline_slack: float  # heuristic slack 0..1


def score(region: Region) -> float:
    if not 0 <= region.deadline_slack <= 1 or region.carbon < 0:
        raise ValueError('Expected nonnegative carbon and 0..1 deadline_slack')
    cleanliness = 1 - min(region.carbon / 800, 1)
    return round(.65 * cleanliness + .35 * region.deadline_slack, 3)


if __name__ == '__main__':
    regions = [Region('Alpha', 240, .7), Region('Beta', 420, .9), Region('Gamma', 160, .3)]
    for r in sorted(regions, key=score, reverse=True):
        print(f'{r.name}: illustrative score = {score(r):.3f}')
