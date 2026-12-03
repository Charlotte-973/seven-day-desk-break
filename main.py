import os

TEXT = """Seven-Day Desk Break - 5 min a day, no equipment.
Mon 9:30 - Neck: roll shoulders back 10x, chin tucks 5x (hold 5 sec), slow neck half-circles 5 each way.
Tue 11:00 - Eyes: look 20 ft away for 20 sec, blink slowly 10x, rub palms, cup over closed eyes for 30 sec.
Wed 13:00 - Back: seated twist, hold 20 sec each side; stand, hands on hips, lean back gently 10 sec; squeeze shoulder blades 10x.
Thu 15:00 - Hands: prayer stretch 15 sec, reverse prayer 15 sec, fist then spread fingers wide 10x.
Fri 10:00 - Posture: sit tall, chin tucked, shoulders down and back; stand and sit slowly 5x; walk to the farthest tap.
Sat 12:00 - Breathing: inhale 4 sec, hold 4, exhale 6 - 6 rounds; finish with 10 slow shoulder rolls.
Sun 16:00 - Full reset: eyes 20 ft for 20 sec, neck half-circles 5 each way, seated twist 20 sec each side, 6 slow breaths.
Stop any move that hurts; keep everything gentle."""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(TEXT)
os.chmod(path, 0o644)
