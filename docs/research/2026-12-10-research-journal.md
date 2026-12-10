# F1TENTH research journal | 2026-12-10

**Yiming Lu** · [Original research journal (PDF)](2026-12-10-research-journal.pdf)

## System and field results

The [December 3 research journal](2026-12-03-research-journal.pdf) records bidirectional
ESP-NOW packet reception over USB-connected ESP32-C3 boards. The December 10 laboratory
integration paired that link with a shared map, automatic global relocalization, and distinct
vehicle roles. The team reports that both vehicles drove autonomously on the physical track
and that yahboom overtook the lead vehicle, chanky. Video is retained separately. The source archive predates the successful runs, and the exact
software revision used for those runs has yet to be captured.

| Layer | December 10 laboratory integration |
| --- | --- |
| Perception and localization | Hokuyo `/scan` and VESC IMU `/sensors/imu/raw` feed Cartographer. The `map -> base_link` transform feeds the motion estimator and V2V bridge. The archived global relocalizer uses a LiDAR scan and the occupancy grid to initialize localization on the frozen map. |
| Shared geometry | Both vehicles used `map_20261210_1737` at 0.05 m/cell. The PBStream, PGM, YAML, and reverse centerline match byte for byte. The forward centerlines have the same 500 parsed x/y rows and different file bytes. |
| Speed and state | The estimator publishes six pose-derived motion topics, including signed forward speed. The bridge reads local pose from TF and obtains speed from odometry or VESC telemetry. It exchanges position, track-relative coordinates, speed, and vehicle state. |
| Diagnostics | The console shows local and peer data, pose validity, link status, and role-specific status. Archived bridge diagnostics add `pose_hold`, `ego_pose_valid`, `ego_s`, `ego_d`, and `ego_v` to `/v2v/link`. |
| Vehicle roles | The chanky workspace contains `car_lead` for lead-vehicle behavior. The separate yahboom workspace contains `car_overtake` and `car_gui` for the overtaking vehicle. |

The chanky archive reports a LiDAR matching score of 0.99 for automatic relocalization,
approximately 10 Hz LiDAR and 50 Hz IMU after resolving the VESC serial conflict, and radio
signal strength around −69 to −77 dBm during the recorded test. The matching score measures
scan agreement. The archive reports 39 unit tests and 20/20 isolated integration checks.

## Forward centerline file comparison

The two archived copies of `map_20261210_1737_centerline.csv` contain the same `x,y` header
and the same 500 coordinate pairs in the same order. The offline comparison read both
files directly from their original archives and compared each coordinate as an exact decimal.

| Archive copy | Line endings, including header | Size | Archived bridge `cl_id` |
| --- | --- | ---: | --- |
| chanky | 501 CRLF line endings | 19,821 bytes | `0xb5b5` |
| yahboom | 501 LF line endings | 19,320 bytes | `0x4298` |

Replacing CRLF with LF in memory made the two byte streams identical. The 501 extra
carriage returns account for the entire size difference. The archived V2V bridge computes
its 16-bit centerline ID from the raw file bytes, which produced different IDs for the
two copies. When the bridge detects different IDs, its track-relative gap calculation
is suppressed. The exact centerline files and bridge revisions used in the successful field
run remain to be confirmed.

## Source changes and rationale

Yiming Lu pushed the December 3 update to GitHub directly from the race car's
Jetson terminal. The December 10 integration was developed on a shared computer.

The weekly diff is anchored to embedded chanky commit `35dc532` in the [December 10 source
archive](https://github.com/satellist/two-vehicle-communication/tree/2a69cca106c95f322631173e47b8550495098f59).
That earlier chanky commit already has the V2V bridge, console, and global relocalizer as
workspace packages. The December 3 public integration pinned the V2V submodule to
`cb58bc4`. The second-stage repository update tracks the archived chanky V2V package directly
under `src/car_v2v`, alongside `car_console`, `car_relocalize`, and `car_lead`.

| Archive path | Change and reason |
| --- | --- |
| `src/vehicle_state_estimator/vehicle_state_estimator/cartographer_velocity.py` | Rename the output publisher dictionary from `self.publishers` to `self.out_pubs` at creation and use. ROS 2 `Node.publishers` is read-only, and assigning to it prevented the node from starting. The six topics, filtering, and velocity math are retained. This fix is included here. |
| `src/car_v2v/car_v2v/bridge_node.py` and `src/car_v2v/config/v2v.yaml` | Add a pose-discontinuity hold and publish local validity diagnostics. A jump during relocalization could otherwise be interpreted as a continuous peer position. The validity change affects decisions made by the peer. |
| `src/car_console/car_console/main.py`, `ros_side.py`, `lead_tab.py`, `src/car_console/package.xml`, and `start_console.sh` | Add role-specific status and controls, show local and peer data, improve VESC device selection, and wire the console to its new lead-vehicle dependency. |
| `src/car_lead/` | Introduce a separate lead-vehicle package with state reporting, command supervision, and tests. |
| `src/vesc/vesc_driver/params/vesc_config.yaml` | Use a stable host-side device identity in the lab, because USB enumeration could assign the VESC's previous serial index to the ESP32. |

The first-stage update published the journal and estimator fix. The second-stage update
imports the team-validated chanky lab snapshot for the modules above, including its VESC port
setting. The original two-car archives preserve the lab workspace and the map and centerline
assets. The exact deployment revisions used in the successful field run are still pending.

### Estimator fix

```diff
-        self.publishers = {
+        self.out_pubs = {
...
-            self.publishers[name].publish(Float64(data=value))
+            self.out_pubs[name].publish(Float64(data=value))
```

## Open validation

The archive records a Cartographer abort after repeated global relocalization requests and a
console status light that could stay green while localization had stopped. Their status during
the final session is unknown. Next steps are to preserve the exact field revision, collect
independent pose and speed references, measure repeatability and relative-position error, and
quantify packet timing and loss. The field demonstration establishes system functionality.
