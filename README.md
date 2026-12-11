# link-counter-delta

Created and owned by Shoukhin.

Compute interface counter deltas and rates from two sanitized snapshots, detecting resets instead of inventing traffic.

## Usage (Python 3.10+)

```sh
printf '{"rx_bytes":100}' > before.json
printf '{"rx_bytes":200}' > after.json
python3 tool.py before.json after.json 2
python3 -m unittest -v
```

Input counters are unsigned 64-bit integers. A decreasing counter is reported as reset_or_wrap; no wrap width or traffic is assumed. Missing fields are omitted. The output contains only fixed metric names, but performance data may itself be sensitive.

## License
MIT. See LICENSE.
