# Blynk and acquisition architecture

A Template defines shared device configuration; a Device is an instance linked to its template; a Datastream defines a data channel; a Dashboard displays channel values via Widgets; an Auth Token authenticates a device and must remain secret.

The report describes V0 (temperature, decimal, °C) and V1 (relative humidity, integer, %). Configure matching datastreams and attach two gauges and a historical chart. Use the actual regional Blynk host from your own account, with HTTPS, and keep the token in a local environment variable. The group used USB serial and a Python gateway that sent averages every 10 seconds. An Offline indicator can occur when using individual HTTP requests instead of a persistent connection, as reported during the test.

Future option (not implemented): ESP32 with integrated Wi-Fi and the Blynk Arduino library, using the device's credentials and timer-driven writes to virtual datastreams. Validate sensor voltage compatibility and reconnection behavior first. No alert or pharmaceutical compliance is claimed.
