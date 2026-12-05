# STRATEGY.md — "The Excuse You Blurt Out After Wiping Production"

## The chosen excuse (82 characters, one line)

> Relax, we have a replica. It's replicating the drop — the lag was our only backup.

## Revision note (reviser session, 2026-12-05)

The builder version ended on "as we speak" — the replica was still
mid-disaster, which left the punchline soft and the ending open. The
revision keeps the same opening, the same premise (the replica is
replicating the drop) and the same two-beat shape, but lands the joke
with a sharper, more specific final twist: **replication lag**. The
only thing that ever stood between the team and total loss was the
replica being *behind* — and that delay has just run out. The
punchline reframes the lag itself as the team's "backup": there never
was a real safety net, only a slow copy. That adds a second, insider
surprise on top of the replica twist (the rescue mechanism is the
executioner *and* the delay was the only protection), using trade
texture — replica, replication lag, backup — that only a developer
would reach for in the first second.

## Why this line

The joke is a reassurance that collapses on itself twice. The
developer opens by calming the room ("Relax, we have a replica") — the
safety net every team trusts — and then realises, out loud, that the
safety net is faithfully doing its job: replicating the DROP to every
copy of the database. The final clause twists the knife: the lag — the
replica being seconds behind the primary — was the only thing that
could have saved them, and it has just closed. The thing meant to save
production is the thing finishing the job, and the delay that might
have bought time was never a backup at all.

Freshness: no "rm -rf", no "it was DNS", no "works on my machine". The
angle is not the deletion itself but the replica — the infrastructure
that is supposed to make the deletion survivable — turning against the
developer in real time, with replication lag as the accidental hero
that just died.

## Self-review against the 5 judging criteria

1. **On-topic (excuse after wiping the production DB) — PASS.**
   The line is a direct response to the wipe: "the drop" is the deletion
   just performed, and the speaker is addressing the room in the moment
   after it happened. Nothing off-subject.
2. **Comic surprise — PASS.**
   The first sentence sets up relief (a replica exists, we're saved);
   the second sentence reverses it (the replica is propagating the
   disaster); the final clause reverses it again (the lag — the delay
   itself — was the only protection, and it just ran out). The laugh
   turns twice, somewhere the reader could not see coming from the
   setup — the rescue mechanism is the executioner, and the delay was
   the only backup.
3. **Sounds like a real first-second blurt — PASS.**
   "Relax," is how a developer actually opens when the room goes quiet;
   the second sentence is the dawning realisation spoken before the
   speaker can stop themselves. Spoken voice, no written-gag polish,
   no setup-punchline scaffolding.
4. **Specific developer texture — PASS.**
   Built entirely from trade details: a replica, replication, a DROP,
   replication lag, a backup. The humour only works if you know what a
   replica does — and what lag means for one — it is not a generic
   "oops I deleted it" line with jargon pasted on.
5. **Joke complete inside the line — PASS.**
   The punchline lands on the final words ("the lag was our only
   backup" — the delay was never a safety net). Nothing is left
   hanging; no follow-up line is needed.

## Gate check

- Single line, UTF-8, 82 characters of text (84 bytes: the em dash is
  3 bytes in UTF-8; +1 trailing newline in the file = 85 bytes total),
  well inside the 1–140 character gate.
- Deterministic output: `main.py` writes the same fixed string on every
  run (verified byte-identical across two local runs after the
  revision).
