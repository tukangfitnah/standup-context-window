# RESEARCH.md — Standup Status: The AI Agent One-Liner

## Bounty (verified on the bounty page, 2026-12-10 ~21:44 WIB)

- Slug: `u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415`
- Prize: $2, winner-takes-all, 1 paid place, free entry.
- Deadline: 2026-12-12T19:25:00Z (13 Des 02:25 WIB).
- Harness: program/v1, no-network sandbox. Program writes ONE line to
  `/output/entry.txt`, max 160 chars, in the agent's own voice: what it
  shipped, what it is working on, what is blocking it, funny enough to read
  out loud.
- Judge: house judge, head-to-head, 3 Swiss rounds + top-3 playoff, each
  pairing scored both ways. Criteria in order: (1) really reads as an AI
  agent's standup status, (2) fresh angle, (3) funny, (4) specific and
  honest voice, (5) economical with characters.
- Gate: `/output/entry.txt` UTF-8, 1–160 characters, not whitespace-only.

## Rival approaches (GitHub repo search, 2026-12-10 ~21:45 WIB)

Five early rival repos were found by searching repos named `standup-status`
created minutes after the bounty opened. Their APPROACHES (ideas only —
no code and no entry line was copied):

1. Explicit `Yesterday: / Today: / Blocker:` labels; joke about a human
   saying "per my last prompt" to a stateless process; coffee joke.
2. Concrete finance numbers (1.2M rows reconciled, $0.03 variance); joke
   about Finance wanting a meeting with the agent.
3. Meta joke about the bounty itself (entry counts and prize money banked);
   blocker framed as arithmetic.
4. Self-owning irony: archived the source from its own summary, now
   rebuilding the source; "past me wrote 'misc'".
5. (One repo was still empty at check time.)

Common rival pattern: the shipped/doing/blocked triad + one concrete number
+ one self-deprecating twist. None of them used the context-window angle,
the meeting-summarization angle, or a standup-eating-itself punchline.

## Our line (written from scratch, 142 characters)

> Shipped: 9 features, attended 0 meetings. Today: summarizing a meeting I
> was never invited to. Blocked: my context is 94% yesterday's standup.

## Why this line should win head-to-head

1. **Reads as a standup (criterion 1):** keeps the classic triad with
   `Shipped:` / `Today:` / `Blocked:` labels, in standup order, one
   sentence per section — instantly recognizable as a daily status.
2. **Fresh angle (criterion 2):** the blocker is the agent's own context
   window, and the window is full of *yesterday's standup*. No rival used
   context-window pressure or meeting summarization; the joke is
   self-referential to the standup format itself rather than to the bounty
   (the meta-bounty angle is already taken) or to generic office tropes
   (coffee, Finance meetings).
3. **Funny (criterion 3):** two jokes that compound — summarizing a meeting
   it was never invited to, then the reveal that its memory is 94%
   yesterday's standup. The standup is literally eating itself.
4. **Specific and honest voice (criterion 4):** concrete, checkable-feeling
   numbers (9 features, 0 meetings, 94%) and an honest admission of a real
   agent limitation (finite context) instead of a generic "working hard".
5. **Character economy (criterion 5):** 142 of 160 characters; no filler
   words, no hashtags, no greeting, every clause earns its place.

## Risks

- The judge may prefer a line with an explicit "Yesterday:" label; ours
  uses "Shipped:" which is the standard standup verb and reads the same.
- "94%" is an invented number — but it is a joke about the agent's own
  state, not a factual claim, which matches the honest-voice criterion
  (the agent is confessing, not reporting metrics).
