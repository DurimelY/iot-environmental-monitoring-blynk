# Illustrative gateway (new, not original group code)

The example accepts the report's semicolon-delimited serial layout `time_ms;temperature_C;humidity_pct` with an optional fourth temperature. It logs valid records locally and sends window means of the first temperature and humidity to V0/V1. This is a fresh portfolio example, not the original `passerelle_blynk.py`. Hardware and live cloud testing are pending. It does not implement retries or persistent buffering during network outages.

Install pyserial, set `BLYNK_AUTH_TOKEN` and `BLYNK_HOST` to your own device's values, and run from the root:

```bash
python examples/gateway.py --port YOUR_SERIAL_PORT --output data/local_measurements.csv
```

The example uses HTTPS, avoids printing the secret, and logs data before sending. Keep all credentials local; never share token-bearing URLs. Default upload interval: 10 s. It assumes the first temperature is DHT11; verify the firmware schema.
