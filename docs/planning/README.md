# Planning · When is a pass worth the detour?

[Portfolio](../../README.md) · [Team records](../research/2026-fall-technical-summary.md#team-records) · [Rear console](../gui/README.md)

## Objective

Yahboom must choose between following and passing, then decide when it has room to return. Passing on the outside adds distance. The team studied how to trade that detour against clearance and relative progress.

## Candidate generation and decision logic

![Five Frenet paths around the lead car, with the outer left candidate C5 selected](../media/paths.png)

*Slide 28 shows C5 selected on the left of the orange lead vehicle. This is a simulation illustration.*

The simulator represents progress along the track as s and lateral offset as d. It updates dynamics every 0.01 s and replans every 0.1 s. The planner considers a center route and two alternatives on each side. A three-circle footprint approximates the vehicle for wall checks. Time-aligned forecasts compare both vehicles’ positions and reject candidates with insufficient clearance or poor trackability.

The planner ranks feasible paths on the same side. It penalizes excess length and clearance deficits, and rewards progress relative to the lead car. Fixed reference scales make the three terms comparable. Switching hysteresis discourages repeated changes between similar paths. The decision logic distinguishes cruising, following, passing, returning and stopping when no path remains feasible.

## What the weights changed

| Example from slides 34–36 | Length | Risk | Progress |
| --- | ---: | ---: | ---: |
| Conservative | 0.10 | 0.75 | 0.15 |
| Progress-oriented | 0.10 | 0.05 | 0.85 |
| Historical simulation replay | 0.20 | 0.50 | 0.30 |

In the ESP example on slide 35, the native and conservative policies chose C5. The progress-oriented policy chose C1. The presentation distinguishes the historical replay from the final vehicle policy. The records do not establish the weights of each benchmark run or the exact December 10 deployment.

## December 13 offline benchmark

The snapshot reports **132 episodes**, each 90 s, across 11 maps, three lead speeds (0.3, 0.4 and 0.5 m/s) and two seeds. This gives 66 scenario combinations. An episode ledger would be needed to confirm pairings and denominators for each policy.

![Reported time, passes and collision episodes for the two policies](../media/planning-comparison.svg)

| Metric | Earlier | Weighted |
| --- | ---: | ---: |
| Path selection | 6.3 ms | 0.7 ms |
| Successful overtakes | 10 | 4 |
| Episodes with a collision | 10 | 14 |

The reported time ratio was 9×. Faster selection coincided with six fewer passes and four more collision episodes. The source describes stops followed by a rear impact after the lead car completed another lap, loss of trackable paths near walls and insufficiently smooth centerlines. It does not quantify the frequency of each failure.

A separate rear-car unit test found matching candidate values but only about 1.3× speedup against a 5× target. That test measured a different comparison. Its result belongs alongside the 38/39 unit-test outcome, separate from the aggregate 9× timing ratio.

## Field evidence and open questions

The team reported a completed pass on December 10. The December 15 notes describe five changes of order around a nearly stationary lead in 93 s, including one during startup recovery. In a different 121 s segment with a moving lead near 0.65 m/s, the follower stayed roughly 0.7–1.7 m behind and never passed.

The outside path and intermittent slowing could both reduce relative progress. To distinguish them, the team would need synchronized commanded and measured speeds, rejected candidates and vehicle trajectories. The 17 reported bags and raw benchmark episodes were unavailable for this analysis.

## Sources

- Joint final presentation, slides 27–36 for methods and examples, slides 40–41 for field limitations.
- [Reported aggregate CSV](../research/evidence/2026-12-13-reported-simulation-summary.csv) · [December 15 field and test record](../research/2026-12-15-research-journal.md)
- [Rear workspace evidence](https://github.com/satellist/20261215__car_final/blob/3330b670845c1ffbf5ada0e94e7f6cc66ab56bad/20261210_car/f1tenth-main/README.md) · [Chanky snapshot with the shared benchmark](https://github.com/satellist/20261215_oldcar_final/blob/85917125b55791bd44576a2c5ee164d5f5a28e94/README.md)
