"""One line about being lazy; the funniest line wins.

Candidates considered:

1. V1: "I'm not lazy, I'm just conserving energy for a future
   emergency that I also plan to sleep through." (98 chars) The
   tail is neat, but "not lazy, conserving energy" is the stock
   frame every lazy joke starts from, and the voice is defensive
   rather than likably resigned.

2. "My houseplant and I have an agreement: it does the growing,
   I do the admiring from the couch." Warm and visual, but the
   laugh is soft — it is a caption, not a punchline.

3. "I'm so lazy I use the snooze button as a calendar: nine
   minutes at a time is how I plan my mornings." A real twist,
   but snooze-button jokes are heavily worked ground.

Why V1 was revised: it needed a fresh, specific situation rather
than a slogan about laziness, and a speaker who has clearly lost
to himself and made peace with it.

Final line: the setup is a genuine self-improvement hack —
moving the charger across the room to force getting up — and
the payoff is that the hack did not fail loudly, it failed by
quietly becoming a way of life: living permanently at 4%
battery. The percentage is the specific detail that makes it
believable, the word "permanently" is where the resignation
lands, and the line stops right on the number.
"""

import os

LINE = (
    "I moved my charger across the room to force myself to get "
    "up, which is why I now live permanently at 4% battery."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
