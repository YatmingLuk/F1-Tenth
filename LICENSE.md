# Licensing and reuse

This archive contains software, research records and media under separate terms. No single license covers the repository. Existing file notices, package licenses and third-party terms continue to apply. The archive version does not change those terms.

## Software

| Scope | Recorded terms |
| --- | --- |
| [car_console](src/car_console/package.xml), [car_lead](src/car_lead/package.xml), [car_relocalize](src/car_relocalize/package.xml), [car_v2v](src/car_v2v/package.xml) | The package manifests declare [MIT](https://opensource.org/license/mit). Retain the applicable copyright and permission notices. The bundled firmware has its own notices below. |
| [vehicle_state_estimator](src/vehicle_state_estimator/package.xml) | [Apache License 2.0](src/transport_drivers/LICENSE) |
| [VESC driver suite](src/vesc) | [BSD 3-Clause](src/vesc/LICENSE), F1TENTH Foundation |
| [ROS 2 transport drivers](src/transport_drivers) | [Apache License 2.0](src/transport_drivers/LICENSE) |
| [car_control](src/car_control/package.xml), [map_to_centerline](src/map_to_centerline/package.xml), [my_cartographer_config](src/my_cartographer_config/package.xml), [my_robot_bringup](src/my_robot_bringup/package.xml) | `NOASSERTION` records the absence of a confirmed package-wide license. It grants no permission. File-specific notices, including those in ROS test templates, still apply. |

For material without an explicit license, obtain permission from its rights holders before copying, modifying or redistributing it beyond what applicable law or platform terms allow. A maintainer or institutional credit alone does not identify every rights holder. Software installed separately, including ROS 2 and its dependencies, retains its own terms.

## Research and media

The journals, presentation extracts, photographs, maps, GUI captures, charts, data tables and track videos retain their original rights. Inclusion in this portfolio grants no additional reuse rights. See the [evidence register](docs/SHOWCASE_EVIDENCE.md#documentation-and-rights) for scope and [source index](docs/research/evidence/manifest.csv) for provenance.

## Bundled ESP32-C3 firmware

The [bundled binary](src/car_v2v/firmware/micropython/ESP32_GENERIC_C3-v1.24.1.bin) matches the [MicroPython ESP32_GENERIC_C3 release](https://micropython.org/download/ESP32_GENERIC_C3/) file `ESP32_GENERIC_C3-20241129-v1.24.1.bin` byte for byte. It is 1,779,264 bytes. Its SHA-256 is `8e081c262c90b1f6bf296e2493bb7dab6bde17e659b542365bf6d23223df313c`.

The [MicroPython v1.24.1 notice](LICENSES/micropython.txt) includes the upstream copyright, permission text and port-specific exceptions. This notice applies to the interpreter distribution. The adjacent project script is tracked separately.

### Component notices

Version strings in the binary identify ESP-IDF v5.2.2, Mbed TLS 3.6.0 and newlib 4.3.0. The table follows the SDK's submodule revisions and includes reference texts for the corresponding dependencies. It does not establish which individual objects were linked into this board image. The exact newlib toolchain patch set and a build-specific component inventory were unavailable.

| Distribution or component | Included notice and source |
| --- | --- |
| MicroPython | [Notice](LICENSES/micropython.txt) · [v1.24.1 source](https://raw.githubusercontent.com/micropython/micropython/v1.24.1/LICENSE) |
| ESP-IDF | [Apache 2.0 text](src/transport_drivers/LICENSE) matches [v5.2.2](https://raw.githubusercontent.com/espressif/esp-idf/v5.2.2/LICENSE), [Wi-Fi](https://raw.githubusercontent.com/espressif/esp32-wifi-lib/d9a4b032efee9b50914cf38a6c1f41049811fa1e/LICENSE), [PHY](https://raw.githubusercontent.com/espressif/esp-phy-lib/792ba5917ee8191e7264143e69f9e6f8c1c0eacc/LICENSE) and [coexistence](https://raw.githubusercontent.com/espressif/esp-coex-lib/2717868407a01878a49d19794538b6da120597ae/LICENSE) license files byte for byte in Git. |
| FreeRTOS kernel | [Notice](LICENSES/freertos.txt) · [SDK source](https://raw.githubusercontent.com/espressif/esp-idf/v5.2.2/components/freertos/FreeRTOS-Kernel/LICENSE.md) |
| lwIP | [Notice](LICENSES/esp-lwip.txt) · [SDK revision](https://raw.githubusercontent.com/espressif/esp-lwip/f79221431fa9042b3572d271d687de66da7560c4/COPYING) |
| Mbed TLS | [Dual-license text](LICENSES/mbedtls.txt) · [SDK revision](https://raw.githubusercontent.com/espressif/mbedtls/72aa687352a469044cbb946f3fdb261430e41ce1/LICENSE) |
| newlib | [Collection of notices](LICENSES/newlib.txt) · [4.3.0 reference](https://raw.githubusercontent.com/mirror/newlib-cygwin/newlib-4.3.0/COPYING.NEWLIB) |

Keep applicable notices with redistributed components. Check the specific build and any additional third-party terms before repackaging the firmware independently.
