# Rings of Dust: full-cast restart plan (2026-12-16)

Owner ask (via Dark King): "start the Rings of Dust project completely over using the rules from the MD, but keeping the character voices instead of the single narrator."
Status: **plan only. Nothing created, rendered or spent. Waiting for the owner's go.**

## What stays safe
- Current ElevenLabs project `eeVIfOiNThtYoqsRgd64` is not touched. Its audio is the fallback.
- The restart is a **new** Audiobooks project built from the same EPUB (`audiobook/build`, 34 files).
- All designed and cloned voices live in My Voices, so they carry over at no cost.

## What changes vs the current production (Red Squirrel's rules, full cast kept)
| | Now | Restart |
|---|---|---|
| Voices | ~17 characters, mixed direction | Same voices. Plain, literal direction only. |
| Order | Rendered piecemeal, fixes scattered | Strict reading order, one chapter at a time |
| Pilot | None | Part One rendered first; **owner listens to all of it** before anything else |
| Takes | 1 | 3 takes on key passages (dialogue, reports, Latin, chapter openings/closings); best kept |
| Piece size | Whole paragraphs, some long | Voice-critical passages split to ≤ ~1,500 chars |
| Accents | Checked when the owner noticed | Croft, Kessler, Sorokina, Van den Berg, Fekete, Weiss re-checked after every chapter |
| Manuscript | Edited in the ElevenLabs editor | Read-only; fixes go via the pronunciation dictionary |
| Spend | Asked ad hoc | Owner approves per chapter, cost stated first |

## Chapter order
1. The First Spark Parts 1–3 (pilot = Part 1)
2. Ch 1–28 (The Polaris → Cosmic Lanes)
3. Epilogues I–III (Dubai, Nevada, Sequoia)

## Cost: whole book, ElevenLabs (read from the account 2026-12-16)
- Plan: **Creator, $22/mo, 121k credits/mo, renews Dec 24.** Balance: **281,335 credits.**
- Rate: Multilingual v2 = **1 credit per character** (measured today: 394 chars cost 394).
- Book: **808,429 characters ≈ 808k credits for one full take.**
- 3 takes on key passages:
  - Observed today: two extra takes of the same text cost **0** (free regenerations). If that holds, 3 takes ≈ **~810k total**.
  - If retakes are charged: assume ~40% of the book is key → **~1.13M total**.
- Shortfall after balance: **~530k–850k credits.**

| Option | Monthly cost | Covers |
|---|---|---|
| Stay on Creator + 121k/mo top-ups | $22/mo | 5–7 months. Too slow. |
| Creator + pay-as-you-go extra | ~$95–150 one-off (at $0.18 per extra minute, ~1k credits/min) | Whole book, one month. Estimate. |
| **Pro**, 600k/mo | $99/mo | Whole book in 1–2 months. |
| Scale, 1.8M/mo | $299/mo | Whole book plus all retakes in one month. |

ElevenLabs shows "50% credits via the ElevenCreative MCP until Dec 31". It's not connected here and the terms weren't checked, so I haven't counted on it.

## Option: Gemini (Red Squirrel's engine) with the cast
- Single voice, whole book: ~$13–16 (his observed rate, scaled; not a quote).
- Full cast is **not** a drop-in:
  - His toolkit does one voice per piece. Gemini multi-speaker takes at most 2 speakers per request, so the code needs per-speaker splitting.
  - Our ElevenLabs voices don't transfer. ~17 characters would need redesigning in Gemini.
  - Report Reader would need re-cloning, with the friend's consent.
  - No SFX or music.
- Estimated cast cost: ~$15–25 in requests, plus build and voice-design work, plus a Google key the owner adds himself.
- Earlier ruling: owner parked Gemini (2026-12-16). Reopening it is his call.

## Needs the owner's go
1. Engine: ElevenLabs (recommended to keep the voices) or Gemini cast.
2. If ElevenLabs: which plan or credit route. **The owner buys it himself.**
3. Go to create the new project and render the Part 1 pilot (~48k characters ≈ ~48k credits, more if retakes are charged).
