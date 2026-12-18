# Evidence register · Fall 2026

[Portfolio](../README.md) · [Research archive](research/README.md) · [Source revisions](../VERSION_RECORD.md) · [File index with SHA-256](research/evidence/manifest.csv)

Checksums cover file bytes. For existing Git records the index uses the stored blob before checkout line-ending conversion. New text uses UTF-8 with LF. The index excludes itself. Items labeled as held offline identify sources by hash without distributing their contents.

## Data availability

- **Available source material.** The repository preserves ten weekly PDFs. The team also supplied the original final journal, two full console screenshots, the joint presentation with four embedded clips and a separate sensing deck. Source files held offline have hashes in the [index](research/evidence/manifest.csv). The public sensing journal is a reading edition.
- **Derived evidence.** The November CSV transcribes rounded condition summaries. The field CSV collates observations from dated records. The December 10 file comparison comes from direct byte and coordinate checks on both archives. The December 13 table preserves the reported totals. The chart uses those three rows.
- **Unavailable for independent replay.** The original 12 reports and 25,354 TF entries, synchronized ground truth, packet timestamp definitions, complete episode ledger, 17 field bags and successful deployment IDs have not been recovered.

## Presentation index

| Material | Evidence and custody |
| --- | --- |
| Joint deck, 42 slides | Slides 2–6 cover the platform, 7–16 perception, 17–26 control and 27–36 planning. Slides 40–41 discuss results and limits. The original remains offline. |
| Sensing deck, 10 slides | Standalone sensing presentation, retained offline. Separate control and planning decks and signed individual reports were unavailable. |
| Embedded media | Slide 36 is a historical simulation replay retained offline. Slides 38, 39 and 42 contain the [three physical track demos](#track-footage). |
| [Final sensing journal](research/2026-12-17-final-semester-journal.pdf) | Pages 2–5 cover measurements, pp. 6–7 cover the displays and archived software, and pp. 8–9 cover outcomes and sources. |
| [Joint final report](research/joint-final-journal.pdf) | Fifteen pages in paper form on the three workstreams and the track experiment. A retrospective synthesis of the records in this register, with no new tests. It reuses the media listed below, adds one redrawn decision diagram and cites seven external references. |

## Offline checks

The [test index](research/evidence/offline-checks.csv) separates local results from workspace reports. On Windows with Python 3.9.13, pytest 8.4.2 and NumPy 2.0.2, **55 tests passed and two skipped**. The [relocalization tests](../src/car_relocalize/test/test_relocalize.py) could not find their map files. No GUI, vehicle, radio, ROS node or simulated drive was run for this review.

The suite covered [initial pose](../src/my_cartographer_config/test/test_initial_pose.py), [motion estimation](../src/vehicle_state_estimator/test/test_motion_math.py), [lead policy](../src/car_lead/test/test_policy.py), [route geometry](../src/car_lead/test/test_inset.py), [V2V messages](../src/car_v2v/test/test_protocol.py), [map transfer](../src/car_v2v/test/test_map_xfer.py) and relocalization. The [table checker](research/evidence/check_tables.py) also confirmed four aggregate tables. The original simulations were not rerun.

## Experiments

| Record | Unit and conditions | Source and limits |
| --- | --- | --- |
| [Synthetic localization](research/evidence/2026-11-27-synthetic-localization.csv) | mm and degrees. Six conditions repeated twice. P95 over the last five seconds. | [Nov 27, table 4](research/2026-11-27-research-journal.pdf) and [final journal, p. 4](research/2026-12-17-final-semester-journal.pdf). Six rounded summaries. The journal reports 12 reports and 25,354 TF records. The individual traces are unavailable here. The nonzero reference starts near zero. |
| [Field observations](research/evidence/field-observations.csv) | Approximate stream rates, a static scan, displayed timing, a scan score and two distinct driving cases. | Each row names its source in the [journal directory](research/README.md). The 0.99 score measures alignment. Independent pose and speed ground truth remain unavailable. |
| [Map comparison](research/evidence/2026-12-10-map-comparison.csv) | Archived map_20261210_1737, 0.05 m/cell. Byte lengths, SHA-256, forward IDs and equality flags (1 means equal). | [Dec 10 note](research/2026-12-10-research-journal.md). Five asset pairs compared in memory. Each forward file has 500 XY rows plus a header. Normalizing only CRLF to LF gives identical bytes. Blank cells mean the check does not apply. No runtime file was altered. |
| [Planning aggregates](research/evidence/2026-12-13-reported-simulation-summary.csv) | 11 maps, lead speeds of 0.3, 0.4 and 0.5 m/s, two seeds, 90 s per episode. | [Snapshot account](https://github.com/satellist/20261215_oldcar_final/blob/85917125b55791bd44576a2c5ee164d5f5a28e94/README.md). 132 episodes in total. The same table appears in the joint snapshot. Count it once. No episode ledger, per-method denominator, seeds, hardware profile or timing distribution was available. |
| [Later tests](research/2026-12-15-research-journal.md) | Chanky geometry checks and two integration checks. Yahboom field excerpts and unit tests. | Reported by the two workspaces. The rear car’s 17 bags were unavailable. The first trace includes startup recovery and a stop. The moving-lead trace contains zero passes. |

The November journal also reports four skipped tests and eleven lint failures in wider checks. A passing subset does not establish workspace-wide validation. The local [offline checker](research/evidence/check_tables.py) uses the Python standard library to check transcribed values, units and table consistency. It does not replay the simulation or load ROS.

## Track footage

The joint presentation includes three views of the indoor experiment. The map inset in the first two clips is part of the source footage. We cannot verify its synchronization with the camera.

| Source | Public copy | What to look for |
| --- | --- | --- |
| Slide 38 · `media2.mp4` | [Short run · 29.83 s](media/track-demo-38.mp4?raw=true) | The cars approach the bend together and take different lines. |
| Slide 39 · `media3.mp4` | [Extended run · 80.17 s](media/track-demo-39.mp4?raw=true) | The [README replay](media/outside-pass.webp) shows the outside pass at 00:25.5–00:43.5, played at 2× speed. |
| Slide 42 · `media4.mp4` | [Wide view · 95.53 s](media/track-demo-42.mp4?raw=true) | The camera shows more of the circuit. The original includes a segment labeled 4×. [Still image](media/track.png) |

The nine-second replay uses a continuous excerpt from the slide 39 MP4. The cyan triangle identifies the passing car by visual inspection. The marker carries no telemetry data. The caption gives the source interval and playback speed.

The three MP4s retain the presentation sequence at 1280 × 720, encoded as H.264 at 30 frames per second. We blurred the laptop displays and removed audio and source metadata. Durations refer to the exported video tracks. The [manifest](research/evidence/manifest.csv) records separate hashes for the originals and public copies.

The clips illustrate vehicle behavior. Without run IDs, synchronized logs or a deployment record, they cannot establish a pass rate, validate a particular revision or identify the [December 10 demonstration](research/2026-12-10-research-journal.md) or either [December 15 segment](research/2026-12-15-research-journal.md).

## Media

The [manifest](research/evidence/manifest.csv) identifies source versions and file hashes. Slides refer to the 42-slide joint presentation. Its date is a document reference wherever an individual capture date is unknown.

| Figure | Source and scope |
| --- | --- |
| [Two cars](media/cars.jpg) and [indoor course](media/track.png) | Joint slides 2 and 42. Original photo and embedded demo poster. Exact run IDs unknown. |
| [Lead console](media/chanky-gui.png) and [rear console](media/yahboom-gui.png) | Team-supplied December 15 screenshots. Desktop bars removed and sensitive areas covered with opaque pixels. [Reading guide](gui/README.md). |
| [October grid](media/early_occupancy_map.jpg) | Supplied showcase ZIP, also illustrated in the final sensing journal, Fig. 2. |
| [Old-map overlay](media/lidar_map_comparison.jpg) | Supplied ZIP, Nov 26 static scan reported Nov 27, reproduced as Fig. 3 in the final journal. |
| [Console crops](media/dual_vehicle_map.jpg) | Supplied ZIP, Dec 15 map panels corresponding to the two views on p. 6. Displayed markers do not independently measure position error. |
| [Delay compensation](media/prediction.png) and [five paths](media/paths.png) | Control slide 22 and planning slide 28. An explanatory illustration and a simulated path selection. |
| [Candidate-path schematic](media/candidate-paths.svg) | Redrawn from planning slide 28 for Fig. 5 of the joint final report. Shown on the portfolio page in place of the slide image, which stays in the planning report. Track outline, car positions and paths are illustrative. |
| [System diagram](media/vehicle-architecture.svg) | Based on joint slides 6 and 26, the vehicle workspaces and the [Chanky motion study](perception/README.md). Track geometry, car positions and paths are illustrative. |
| [Planning chart](media/planning-comparison.svg) | Drawn from the aggregate CSV. Zero baseline, independent time scale, common count scale. |

The reading edition of the [final sensing journal](research/2026-12-17-final-semester-journal.pdf) substitutes the two map panels for the original workstation screenshots on p. 6. The original file remains in the team archive. The source list refers to other authors’ weekly versions as well. In particular, its six-page December 10 citation differs from the five-page weekly PDF here. The repository retains its own weekly versions unchanged.

Two December 3 records also differ. The three-page repository PDF confirms packet exchange and treats shared-frame checks as follow-up. A four-page local version additionally describes map transfer and the joint display. The semester journal places the display in that earlier work, while the console panels reproduced here are dated December 15. Neither version establishes calibrated inter-vehicle distance.

## Documentation and rights

The [three team summaries](research/2026-fall-technical-summary.md) identify their sources. The portfolio includes only the three edited track videos and the short loop described above. The team retains the source footage and soundtracks. Publication here grants no additional rights to reuse the recordings. No license for the entire project is inferred from individual packages. Keep the original media, full consoles, raw deployment data and signed reports under team custody until cleared.
