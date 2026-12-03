"""Seven-Day Desk-Break Plan: writes one short desk-break plan to /output/entry.txt."""

import os

PLAN = """7-Day Desk Breaks (no equipment, 5 min or less/day)
Daily: breathe in 4 counts, out 6, x4; look 20 ft away 20s. Move slowly, small range; stop if sharp pain or dizziness.
Day 1 Neck/eyes 10:30: chin tucks x6, hold 3s; ear-to-shoulder stretch 15s/side, shoulders down.
Day 2 Shoulders 14:00: shoulder rolls x8 each way; squeeze shoulder blades 5s x6; arms wide at shoulder height, chest stretch 15s.
Day 3 Back/posture 11:00: sit tall, feet flat; seated cat-cow x6 slow; stand, hands on hips, gentle side bend 10s/side.
Day 4 Hips/legs 15:00: stand, march in place 30s; calf raises x10 holding desk; seated ankle-on-knee stretch 15s/side.
Day 5 Wrists 10:30: gentle prayer stretch 10s; open-close fists x10; wrist circles x5 each way; shake hands 10s.
Day 6 Posture 13:30: posture check, ears over shoulders, chin level; shoulder-blade squeezes x8; overhead reach 15s/side.
Day 7 Reset 16:00: repeat favourite stretch 20s/side; look 20 ft away 20s x2; breathing in 4, out 6, x6."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(PLAN + "\n")


if __name__ == "__main__":
    main()
