# SensorProof Calibration Drift Detector

## SensorProof

Detects sensor drift by comparing redundant observations and measuring disagreement before an IoT automation trusts them.

```mermaid
flowchart LR
S[Physical sensors] --> E[Edge decision layer] --> O[Compact IoT output] --> H[Human or gateway action]
```

## Run

```bash
python run.py
```

Creates `artifacts/sensor_health.csv`. The package is hardware-neutral and can later connect to ESP8266, ESP32, MQTT, LoRa, Blynk, or a local gateway. All sample values are synthetic. This is a prototype, not a certified safety, medical, electrical, environmental, or industrial-control system.

## License

MIT
