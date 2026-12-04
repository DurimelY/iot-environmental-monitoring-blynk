"""Illustrative gateway, written for the portfolio; not the original group implementation."""
import argparse
import csv
import math
import os
import time
from pathlib import Path
from statistics import mean
from urllib.parse import urlencode
from urllib.request import urlopen


def parse_line(line):
    fields = line.strip().split(';')
    if len(fields) not in (3, 4):
        return None
    try:
        elapsed = int(fields[0])
        values = [float(v) for v in fields[1:]]
    except ValueError:
        return None
    if elapsed < 0 or not all(math.isfinite(v) and v != -127 for v in values):
        return None
    if not 0 <= values[1] <= 100:
        return None
    return (elapsed, *values)


def window_means(records):
    return round(mean(r[1] for r in records), 2), round(mean(r[2] for r in records))


def upload(host, token, temperature, humidity):
    if not (host == 'blynk.cloud' or host.endswith('.blynk.cloud')) or any(c not in 'abcdefghijklmnopqrstuvwxyz0123456789.-' for c in host):
        raise ValueError('Use a Blynk regional hostname without scheme or path')
    url = 'https://' + host + '/external/api/batch/update?' + urlencode({'token': token, 'V0': temperature, 'V1': humidity})
    try:
        with urlopen(url, timeout=5) as response:
            return 200 <= response.status < 300
    except Exception:
        return False  # Never log a token-bearing URL or exception text.


def main():
    import serial
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--port', required=True)
    p.add_argument('--output', default='data/local_measurements.csv')
    a = p.parse_args()
    host = os.environ.get('BLYNK_HOST', 'blynk.cloud').lower()
    token = os.environ.get('BLYNK_AUTH_TOKEN')
    if not token:
        p.error('Set BLYNK_AUTH_TOKEN locally before running')
    path = Path(a.output)
    path.parent.mkdir(parents=True, exist_ok=True)
    with serial.Serial(a.port, 9600, timeout=1) as connection, path.open('a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f, delimiter=';')
        if f.tell() == 0:
            writer.writerow(['time_ms', 'temperature_C', 'humidity_pct', 'second_temperature_C'])
        batch, deadline = [], time.monotonic() + 10
        while True:
            record = parse_line(connection.readline().decode('ascii', errors='replace'))
            if record is not None:
                writer.writerow(record if len(record) == 4 else (*record, ''))
                f.flush()
                batch.append(record)
            if time.monotonic() >= deadline:
                if batch:
                    print('Blynk upload accepted' if upload(host, token, *window_means(batch)) else 'Blynk upload failed; local measurements retained')
                    batch.clear()
                deadline = time.monotonic() + 10


if __name__ == '__main__':
    main()
