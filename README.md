# link-counter-delta

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Compare two interface counter snapshots to calculate traffic rates and detect counter resets.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | cli |
| Runtime | Python 3.10+ |
| Input | Two JSON counter snapshots and elapsed seconds |
| Output | Counter differences, rates and reset/wrap indicators |
| Limits | A decreasing counter is not assumed to be traffic; no live interface polling. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py before.json after.json 2
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#Ethernet #Metrics #NetworkMonitoring #Networking #Python #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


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
