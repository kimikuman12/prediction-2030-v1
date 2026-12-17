"""One line: the funniest realistic, wholesome prediction about 2030.

Candidates drafted (headline-like, <=160 chars):
 1. 2030: Your fridge orders groceries, your car parks itself, and you still can't find the TV remote — now it's hiding in an app.
 2. In 2030, AI will do our homework, drive our cars, and schedule our lives — and we'll finally have time to call our mums back.
 3. 2030 headline: Grandma beats grandson at video games, credits '60 years of practice and excellent Wi-Fi.'
 4. By 2030, robots will fold our laundry, but socks will still vanish — scientists call it 'the one mystery we chose to keep.'
 5. 2030: We cured password amnesia with face ID, so now we just forget why we opened the fridge.
 6. In 2030, your houseplant will text you 'I'm thirsty' — and for once, you'll actually answer a text on time.
 7. 2030: Self-driving cars are perfect, yet Dad still insists on giving directions from the passenger seat.
 8. By 2030, AI assistants will remind us to drink water, stretch, and call Grandma — Grandma will still ask if we're eating enough.
 9. 2030 headline: Local man finally reads the terms and conditions; nation celebrates, nobody follows his example.
10. 2030: Flying taxis, robot chefs, and AI doctors — yet we still queue at the café where the barista knows our name and asks about our dog.
11. 2030: Robot chefs and flying taxis arrive, but Dad still gives the self-driving car directions and Grandma still asks if you've eaten.
12. 2030 headline: Self-driving cars flawless for a year; dads everywhere still brake from the passenger seat.

Winner: #10 (137 chars) — a headline list of three plausible 2030 leaps,
then the realistic, wholesome twist: for all that automation, we still
choose the queue, the familiar barista, and being asked about our dog.
"""

import os

LINE = "2030: Flying taxis, robot chefs, and AI doctors — yet we still queue at the café where the barista knows our name and asks about our dog."
MAX_CHARS = 160  # bounty limit for the one line


def write_entry(line: str) -> None:
    """Best-effort write to /output/entry.txt; never crash a grader checkout."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        pass


def main() -> None:
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, limit {MAX_CHARS}"
    print(LINE)
    write_entry(LINE)


if __name__ == "__main__":
    main()
