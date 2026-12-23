#!/usr/bin/env python3
"""Build data/ from the City of Seattle's Fremont Bridge bike counter (standard library only).

Source: https://data.seattle.gov/resource/65db-xm6k.csv (one row per local clock hour since 2012-10-02 13:00).
    python3 scripts/build.py              download and build
    python3 scripts/build.py --file X     build from a saved copy of the same CSV
"""
import csv
import datetime as dt
import io
import pathlib
import sys
import time
import urllib.error
import urllib.request
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
URL = "https://data.seattle.gov/resource/65db-xm6k.csv?$limit=1000000&$order=date"
HEADER = ["date", "fremont_bridge", "fremont_bridge_nb", "fremont_bridge_sb"]
START = dt.datetime(2012, 10, 2, 13)

# The physical counter changed twice. The original logged its last bike early on 28 June 2025
# (Seattle Bike Blog, 3 July 2025) and temporary counters followed. The start of the new counter is
# read from the data: see archive/PROVENANCE.md.
TEMPORARY_FROM = dt.date(2025, 6, 28)
NEW_FROM = dt.date(2026, 1, 16)
OUTAGE_HOURS = 24  # a run of zeros this long is a dead counter; the longest real one, in a snowstorm, is 12


def counter(day):
    return "original" if day < TEMPORARY_FROM else "temporary" if day < NEW_FROM else "new"


def counter_label(days):
    kinds = {counter(d) for d in days}
    return kinds.pop() if len(kinds) == 1 else "mixed"


def spring_forward(day):
    """Second Sunday of March: the clock hour 02:00 does not exist."""
    return day.month == 3 and day.weekday() == 6 and 8 <= day.day <= 14


def download():
    for attempt in range(5):
        try:
            req = urllib.request.Request(URL, headers={"User-Agent": "DataHub (+https://datahub.io)"})
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read().decode("utf-8")
        except urllib.error.HTTPError:
            raise  # a refusal is an answer, not a dropped connection
        except OSError:
            if attempt == 4:
                raise
            time.sleep(5 * (attempt + 1))


def load(text):
    rows = csv.reader(io.StringIO(text))
    assert next(rows) == HEADER, "source columns changed"
    out = []
    for stamp, total, nb, sb in rows:
        t = dt.datetime.fromisoformat(stamp)
        assert t.minute == t.second == 0, stamp
        vals = [None if v == "" else int(float(v)) for v in (total, nb, sb)]
        if None in vals:
            assert vals == [None] * 3, f"half-blank row {stamp}"
        else:
            assert vals[0] == vals[1] + vals[2] and min(vals) >= 0, f"total is not the sum of the sidewalks: {stamp}"
            assert vals[0] < 3000, f"implausible hour {stamp}"
        out.append([t, *vals, ""])
    out.sort(key=lambda r: r[0])
    assert out[0][0] == START, "history no longer starts on 2 October 2012"
    assert len(out) >= 124000, "too few rows"
    for a, b in zip(out, out[1:]):
        assert b[0] - a[0] == dt.timedelta(hours=1), f"gap or repeat after {a[0]}"
    return out


def mark_gaps(rows):
    """Say why an hour has no count, and blank the zeros of a dead counter."""
    for r in rows:
        if r[1] is None:
            r[4] = "clock_change" if r[0].hour == 2 and spring_forward(r[0].date()) else "no_reading"
    i = 0
    while i < len(rows):
        j = i
        while j < len(rows) and rows[j][1] == 0:
            j += 1
        if j - i >= OUTAGE_HOURS:
            for r in rows[i:j]:
                r[1:] = [None, None, None, "outage"]
        i = max(j, i + 1)


def write(name, header, rows):
    with open(ROOT / "data" / f"{name}.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(["" if v is None else v for v in r] for r in rows)


def main():
    text = open(sys.argv[2]).read() if sys.argv[1:2] == ["--file"] else download()
    rows = load(text)
    mark_gaps(rows)
    write("hourly", ["date", "hour", "crossings", "nb_count", "sb_count", "gap"],
          [[r[0].date(), r[0].hour, *r[1:]] for r in rows])

    by_day = defaultdict(list)
    for r in rows:
        by_day[r[0].date()].append(r)
    days, full = [], {}  # full: total of each day with no hour missing except the one lost to the clock change
    for d, rs in by_day.items():
        seen = [r for r in rs if r[1] is not None]
        sums = [sum(r[k] for r in seen) if seen else None for k in (1, 2, 3)]
        days.append([d, *sums, len(seen), counter(d)])
        if len(rs) == 24 and all(r[4] in ("", "clock_change") for r in rs):
            full[d] = sums[0]
    write("daily", ["date", "crossings", "nb_count", "sb_count", "hours_counted", "counter"], days)

    def rollup(key):
        groups = defaultdict(list)
        for d in days:
            groups[key(d[0])].append(d)
        for k, ds in groups.items():
            whole = [full[d[0]] for d in ds if d[0] in full]
            yield k, ds, sum(d[1] or 0 for d in ds), len(whole), round(sum(whole) / len(whole)) if whole else None

    monthly = [[k, total, n, avg, counter_label([d[0] for d in ds])]
               for k, ds, total, n, avg in rollup(lambda d: d.replace(day=1))]
    write("monthly", ["month", "crossings", "full_days", "average_per_day", "counter"], monthly)
    annual = [[k, total, len({d[0].month for d in ds}), n, avg, counter_label([d[0] for d in ds])]
              for k, ds, total, n, avg in rollup(lambda d: d.year)]
    write("annual", ["year", "crossings", "months_covered", "full_days", "average_per_day", "counter"], annual)
    assert sum(m[1] for m in monthly) == sum(a[1] for a in annual) == sum(r[1] or 0 for r in rows)

    prof = defaultdict(list)
    for r in rows:
        if r[1] is not None:
            prof[r[0].year, "weekend" if r[0].weekday() >= 5 else "weekday", r[0].hour].append(r[1])
    write("hour-of-day", ["year", "day_type", "hour", "average_crossings", "hours_counted"],
          [[*k, f"{sum(v) / len(v):.1f}", len(v)] for k, v in sorted(prof.items())])
    print(f"{len(rows)} hours, {len(days)} days, {rows[0][0]} to {rows[-1][0]}; "
          f"{sum(r[4] == 'outage' for r in rows)} outage hours")


if __name__ == "__main__":
    main()
