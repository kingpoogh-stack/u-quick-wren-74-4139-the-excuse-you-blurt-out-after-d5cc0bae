# STRATEGY.md — "The Excuse You Blurt Out After Wiping Production"

## The chosen excuse (64 characters, one line)

> Relax, we have a replica. It's replicating the drop as we speak.

## Why this line

The joke is a reassurance that collapses on itself mid-sentence. The
developer opens by calming the room ("Relax, we have a replica") — the
safety net every team trusts — and then realises, out loud, that the
safety net is faithfully doing its job: replicating the DROP to every
copy of the database. The thing meant to save production is the thing
finishing the job.

Freshness: no "rm -rf", no "it was DNS", no "works on my machine". The
angle is not the deletion itself but the replica — the infrastructure
that is supposed to make the deletion survivable — turning against the
developer in real time.

## Self-review against the 5 judging criteria

1. **On-topic (excuse after wiping the production DB) — PASS.**
   The line is a direct response to the wipe: "the drop" is the deletion
   just performed, and the speaker is addressing the room in the moment
   after it happened. Nothing off-subject.
2. **Comic surprise — PASS.**
   The first sentence sets up relief (a replica exists, we're saved);
   the second sentence reverses it (the replica is propagating the
   disaster). The laugh turns somewhere the reader could not see coming
   from the setup — the rescue mechanism is the executioner.
3. **Sounds like a real first-second blurt — PASS.**
   "Relax," is how a developer actually opens when the room goes quiet;
   the second sentence is the dawning realisation spoken before the
   speaker can stop themselves. Spoken voice, no written-gag polish,
   no setup-punchline scaffolding.
4. **Specific developer texture — PASS.**
   Built entirely from trade details: a replica, replication, a DROP.
   The humour only works if you know what a replica does — it is not a
   generic "oops I deleted it" line with jargon pasted on.
5. **Joke complete inside the line — PASS.**
   The punchline lands on the final words ("as we speak" — it is
   happening right now, unstoppable). Nothing is left hanging; no
   follow-up line is needed.

## Gate check

- Single line, UTF-8, 64 characters of text (+1 trailing newline in the
  file = 65 bytes total), well inside the 1–140 character gate.
- Deterministic output: `main.py` writes the same fixed string on every
  run (verified byte-identical across two local runs).
