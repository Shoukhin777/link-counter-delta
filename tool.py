# Created and owned by Shoukhin.
"""Compare two counter snapshots without retaining interface identifiers."""
import argparse
import json
import math

COUNTERS = ("rx_bytes", "tx_bytes", "rx_packets", "tx_packets",
            "rx_errors", "tx_errors", "rx_dropped", "tx_dropped")

def compare(previous, current, seconds):
    if type(seconds) not in (int,float) or not math.isfinite(seconds) or seconds <= 0:
        raise ValueError("seconds must be finite and positive")
    if not isinstance(previous,dict) or not isinstance(current,dict):
        raise ValueError("snapshots must be objects")
    result = {}
    for key in COUNTERS:
        if key not in previous or key not in current:
            continue
        old,new = previous[key],current[key]
        if any(type(x) is not int or not 0 <= x < 2**64 for x in (old,new)):
            raise ValueError("counters must be unsigned 64-bit integers")
        if new < old:
            result[key] = {"status":"reset_or_wrap"}
            continue
        delta = new-old
        rate = delta/seconds
        if not math.isfinite(rate):
            raise ValueError("rate overflow")
        result[key] = {"status":"ok","delta":delta,"per_second":rate}
        if key.endswith("_bytes"):
            bits = rate*8
            if not math.isfinite(bits):
                raise ValueError("rate overflow")
            result[key]["bits_per_second"] = bits
    if not result:
        raise ValueError("no shared recognized counters")
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("previous")
    p.add_argument("current")
    p.add_argument("seconds",type=float)
    a=p.parse_args()
    try:
        with open(a.previous,encoding="utf-8") as f: old=json.load(f)
        with open(a.current,encoding="utf-8") as f: new=json.load(f)
        print(json.dumps(compare(old,new,a.seconds),indent=2,allow_nan=False))
    except (OSError,ValueError,OverflowError):
        p.error("invalid snapshots or elapsed time")
if __name__=="__main__":
    main()
