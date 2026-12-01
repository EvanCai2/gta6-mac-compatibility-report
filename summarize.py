"""Print scene statistics from the timestamped runtime reports, using Python 3."""

import csv
from collections import defaultdict
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from statistics import median


def timestamp(sample):
    return datetime.fromisoformat(sample["timestamp_utc"].replace("Z", "+00:00"))


def main():
    data = Path(__file__).parent / "telemetry.csv"
    runs = defaultdict(list)
    with data.open(encoding="utf-8", newline="") as source:
        for sample in csv.DictReader(source):
            runs[sample["run"]].append(sample)

    print("run          samples  scene  span(s)  FPS range   med FPS  med frame(ms)  med copy(ms)  >=6  >=10")
    for name, samples in runs.items():
        start = next(i for i, row in enumerate(samples)
                     if row["story_resource_open"] == "1" and int(row["draws_per_frame"]) >= 100)
        scene = samples[start:]
        flags = [int(row["scene_window"]) for row in samples]
        if flags != [0] * start + [1] * len(scene):
            raise ValueError(f"Scene flags disagree with threshold in {name}")
        fps = [Decimal(row["fps"]) for row in scene]
        elapsed = (timestamp(scene[-1]) - timestamp(scene[0])).total_seconds()
        frame = median(Decimal(row["frame_ms"]) for row in scene)
        copy = median(Decimal(row["copy_ms"]) for row in scene)
        fps_range = f"{min(fps):.1f}–{max(fps):.1f}"
        print(f"{name:<12} {len(samples):>7} {len(scene):>6} {elapsed:>8.1f}  {fps_range:<10}"
              f" {median(fps):>6.1f} {frame:>14,.2f} {copy:>13,.2f}"
              f" {sum(value >= 6 for value in fps):>4} {sum(value >= 10 for value in fps):>5}")


if __name__ == "__main__":
    main()
