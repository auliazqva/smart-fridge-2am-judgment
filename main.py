"""Smart-fridge group-chat line: workshop and entry.

Brief (RULES.txt): exactly one short sentence, 1-180 UTF-8 characters in
/output/entry.txt -- the message a smart fridge sends to the family group
chat after the fourth door opening at 2 AM. Judge order: premise first
(fourth opening + 2 AM explicit), punchline in the final words, relatable
specificity, originality, clean family-friendly English. Opening words
must not be wasted on setup.

Fifteen fresh candidates, scored 1-5 (H=humor, V=fridge-as-witness voice /
group-chat tattling, S=specificity, C=clarity). Stock fridge jokes
(running-fridge puns, diet-shaming, "close me, I'm cold") penalised -2 H
where noted.

 1. H3 V4 S3 C4  "Fourth visit at 2 AM and the cheese hasn't moved -- shall
    I tell everyone you're in a committed relationship with staring?"
    Tattling is good, but two jokes compete and it runs long.
 2. H3 V3 S4 C4  "2 AM, fourth opening: you've now checked on the leftover
    pasta more than anyone checks on me." Sweet, not sharp; fridge pity
    is a familiar angle.
 3. H3 V3 S3 C5  "Fourth time at 2 AM -- the yogurt is flattered, but it
    still doesn't know what you're looking for." Clean, gentle, low sting.
 4. H4 V4 S4 C3  "Alert: 2 AM, visit four -- someone is using my light as a
    confession booth for a slice of cheese." Vivid image; "confession
    booth" needs a beat to parse in a chat.
 5. H4 V3 S5 C5  "2 AM update: fourth opening, zero food taken, one person
    still hoping the shelves rearranged themselves." Very relatable
    behaviour; voice is reporter more than tattletale.
 6. H4 V3 S4 C5  "Fourth 2 AM visit: the milk has seen you more tonight
    than your pillow has." Tight, final-word turn; less group-chat energy.
 7. H3 V4 S4 C4  "Family, at 2 AM they opened me a fourth time just to
    confirm the pickles hadn't formed a snack." Good address; punchline
    image slightly muddled.
 8. H4 V3 S3 C5  "2 AM, opening four: I am a fridge, not a slot machine --
    the leftovers aren't going to jackpot into cake." Strong turn, but
    slot-machine fridge is a known comparison (stock penalty applied).
 9. H4 V3 S4 C4  "Fourth visit at 2 AM: whoever keeps auditioning the
    cheese, it got the part an hour ago." Fresh verb; premise of taking
    nothing is implied, not shown.
10. H3 V4 S4 C4  "2 AM report: fourth opening, same cold glow, same person
    pretending this counts as grocery shopping." Specific glow; ending
    joke is broad.
11. H3 V4 S3 C5  "Fourth time tonight at 2 AM -- even the condiments are
    pretending to be asleep now." Charming, but no snack behaviour shown.
12. H2 V3 S3 C4  "At 2 AM, fourth opening: stop asking the butter for life
    advice; it only knows how to spread." Pun-first, stock penalty.
13. H3 V3 S4 C4  "2 AM, visit four: the leftover rice has filed for a
    restraining order against being stared at." Legal-formula joke,
    familiar template.
14. H4 V3 S3 C4  "Fourth 2 AM opening and still no snack chosen -- this is
    now a museum tour with my door as the gift shop." Original frame;
    gift-shop logic wobbles.
15. H5 V5 S5 C5  "Family, 2 AM, fourth opening, nothing taken -- you're
    not snacking anymore, you're visiting the cheese." Tattles to the
    family in word one, premise in the first half, one joke only, and
    the laugh lands on the final three words: a social visit to cheese
    explains opening-without-taking perfectly.

Pairwise playoff (judge order: premise, final-words punch, specificity,
originality):
- 15 vs 5: both nail premise and nothing-taken; 15 wins on voice
  ("Family," is a tattletale addressing the chat) and a warmer, more
  quotable final image than shelves rearranging.
- 15 vs 6: 6 is tighter but could be said by any observer; only the
  fridge-witness can report "nothing taken", and 15 ends funnier.
- 15 vs 8: 8's cake turn is loud, but slot machine is stock; 15's
  "visiting the cheese" is the fresher angle.
- 15 vs 4: 4 has the best single image (confession booth) but clarity
  costs it in a fast chat read; 15 lands instantly.
- 5 vs 6 (for runner-up): 5's zero-food-taken specificity beats 6.

Revision pass on the winner:
- Draft: "Family, it's 2 AM and they've opened me four times and taken
  nothing, so they're not snacking, they're visiting the cheese."
  Cut "it's/and they've/so" setup; front-load the evidence as a chat
  report ("2 AM, fourth opening, nothing taken") so the sentence reads
  like a fridge's own log entry, then one turn at the end.
- "anymore" kept: it marks the escalation from visit one to visit four.
- Checked alternatives for the final noun: leftovers (broader, blander),
  pickles (funny, less universal), cheese (specific, beloved, slightly
  absurd as a social call) -- cheese wins.
- One sentence, no exclamation (deadpan suits a witness report), clean.

Final line (see LINE below) is asserted against the gate before writing.
"""

import os

# Colon, not an em dash: reads as the fridge's own log entry in the chat,
# and fewer bytes help the smaller-text tie-break.
LINE = (
    "Family, 2 AM, fourth opening, nothing taken: "
    "you're not snacking anymore, you're visiting the cheese."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    assert LINE.count(".") == 1 and LINE.endswith(".")
    assert "!" not in LINE and "?" not in LINE  # one deadpan sentence
    assert "2 AM" in LINE and "fourth" in LINE  # premise, judge rule 1
    assert LINE.endswith("visiting the cheese.")  # punchline last
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
