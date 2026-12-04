# IoT Environmental Monitoring — Arduino & Blynk

Academic team project — Group 1, Master Intelligence en données de santé, University of Strasbourg, November 2026. Course: Projet IoT, de la mesure au service (M. Hajjam).

## Objective
Characterize ambient temperature and relative humidity, compare sensor behavior under stable and changing conditions, and transmit measurements to an online dashboard. Potential applications include monitoring storage environments for materials and health products. This is a classroom prototype, not a validated pharmaceutical or medical monitoring system.

## Implemented architecture
DHT11 (temperature/humidity) and DS18B20 or KY-028 thermistor (temperature) → Arduino Uno R3 → USB serial (9600 baud) → computer/Python → HTTPS → Blynk Cloud dashboard.

The Uno R3 has no integrated Wi-Fi. An ESP32 is proposed as future work, not used in the tested system. The experiments used different sensor combinations, not all three simultaneously. The primary sampling interval was 2 s; the 2 November recording used 5 s. The report describes local logging, invalid-reading rejection, and averaging measurements over 10 s for cloud transmission. Blynk V0 stores temperature and V1 stores integer relative humidity.

## Experimental results (reported by the team)
| Indicator | Result |
|---|---:|
| Total observations across five recordings | 2,077 |
| Invalid readings reported | 0 |
| DHT11 temperature at rest (experiment 1) | 22.37 ± 0.05 °C |
| DHT11 humidity at rest (experiment 1) | 61% |
| DHT11 − DS18B20, before perturbation (7 Nov) | +0.07 ± 0.06 °C |
| DHT11 − DS18B20, equilibrium (7 Nov) | +0.15 ± 0.03 °C |
| Correlation DHT11 / DS18B20 (7 Nov) | 0.96 |
| Earlier response relative to DHT11 | DS18B20: 16 s; KY-028: 13 s (separate experiments) |
| Cloud requests accepted (7 Nov) | 10/10 |

A mis-specified thermistor circuit model initially yielded −3.09 °C against an approximate comparison value of 20.6 °C. Correction and single-point adjustment improved agreement, but absolute accuracy remains unknown. Differences reached up to 5 °C during dynamic conditions. Stable readings do not establish measurement accuracy. See [aggregate results](results/README.md).

## Blynk configuration
See [architecture and cloud setup](docs/blynk_setup.md). The reported dashboard used two gauges and a chart. The final short test did not establish long-term reliability or implement threshold alerts.

## Repository contents
- `results/`: aggregate results and experimental counts transcribed from the report; no fabricated individual records.
- `docs/`: architecture, protocol and cloud setup.
- `examples/`: newly prepared illustrative Python serial-to-cloud gateway, not the original group code; it has not been tested with the actual hardware or Blynk account.
- `tests/`: offline unit tests for the example parser and averaging.
- `firmware/`, `data/`, `presentations/`, `references/`: documentation and placeholders for authorized original deliverables.

## Reproduction status
The supplied ZIP contains course datasheets, example Arduino sketches and libraries; it does not contain the original Group 1 acquisition/gateway/analysis programs or raw measurement CSVs described in the report. Those artifacts need to be supplied before original results can be reproduced. The example gateway is deliberately distinguished from the reported implementation. Install `requirements.txt` to use the example with your own serial device; see `examples/README.md`. Run `python -m unittest discover -s tests` for offline tests.

## Limitations and future work
- No independent calibrated thermometer; one-point thermistor adjustment used DHT11 as reference.
- Sensor inertia, airflow, nearby heat sources and imperfectly documented conditions limit comparisons.
- Only one run per main experimental condition, short cloud test, no long-term validation or alerts.
- Multi-point calibration, repeated experiments, an ESP32 Wi-Fi gateway and long-duration monitoring are proposed improvements.

## Credits
Group 1: Yohaldère DURIMEL, Abelard MUGISHA, Cornelius NKRUMAH and Raha ASADIDOMAKANI. Supervisor: M. Hajjam. The oral notes attribute the main hardware assembly, programs, experiments 1–4 (slide numbering) and Blynk test primarily to Abelard; another member performed the 2 November recording, Raha prepared presentation material, and all members reviewed the report. This portfolio entry describes participation in a team project, not sole authorship or an unverified personal implementation role.

Sources: Group 1 project report (November 2026), presentation (13 slides), and oral notes. Original reports, slides and teaching resources are not redistributed in this upload package; review permissions and redact account/device information before sharing. Never commit Blynk tokens, Wi-Fi passwords or screenshots exposing credentials.
