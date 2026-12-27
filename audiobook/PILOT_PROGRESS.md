# Part 1 pilot: checkpoint (The First Spark, Part One)

**2026-12-20: ElevenLabs work STOPPED by the owner.** Nothing deleted there; 186,652 credits left. Open ElevenLabs items (guard, Chapter Two trial, exports, room sound) are dropped.

Now testing Gemini with Red Squirrel's Audiobook Studio, one narrator, Part 1 Chapter One only. It lives outside git in `C:\Users\hexti\audiobook-studio\` (settings in `book.json`, pronunciation edit in `Gemini parts\`). Tested offline; nothing recorded. Waiting for the owner's key and his yes on cost: 5 requests for a three-narrator audition, then 1 for the chapter. Stop after Chapter One.

**2026-12-20 later:** billing turned on (Tier 1). Audition done; the owner picked A, the designed English storyteller (`voice_6glod80nxr4s`), with Weiss said "Wice" (respelled in the piece edit). Chapter One recorded (4:49) at `C:\Users\hexti\audiobook-studio\Gemini MP3\`. The Spend page showed $0.26 for 10 requests; the cap is $1. The owner says it's much better than ElevenLabs. Next idea is light ambience under the voice: only a plan and a generated sample so far (`Ambience tests\`). Nothing more is approved.

**STATUS: DONE 2026-12-16 ~22:55 MT. Ready for the owner to listen. Don't start Part 2.**

Resume from here. Rules: no purchases, hard stop at ~60,000 credits used on the pilot, stop if extra takes are charged, no Part 2.
If blocked (sign-in expired, Chrome window closed, ElevenLabs error): write it under **Blocked** and stop.

- **New project:** newest "Rings of Dust" on the ElevenLabs Audiobooks shelf, URL id `476a058e8a731b39a114c4e27a86aa6f`. The old project `eeVIfOiNThtYoqsRgd64` is the fallback; don't touch it.
- **Credit baseline:** 281,729 cycle total. Before the pilot: 394 used (old-project Ch10 takes).
- **Pilot credits:** used = (cycle used − 394).

## Status
| Step | State |
|---|---|
| Project created from current-manuscript EPUB, Multilingual v2, 24+1 pronunciations | done |
| Cast matches old project (Latin → Marta / Sorokina / Fekete; "What we build." → Kessler; Ch9 officer lines → Armed Sponsor Guard; Ch10 report ×12 → Report Reader) | done |
| Anton Weiss voice renders | done (test line Ch2 rendered OK) |
| Render all of Part 1 (one take) | done: "Generate all" quote 44,443 for 247 paragraphs; ElevenLabs shows "All paragraphs are generated" |
| 3 takes on key passages | done: 34 paragraphs × 3 takes (22 in the opening chapter + 12 Ch10 report). Retakes were free (credits unchanged) |
| Marta Playback Volume 80 on all her segments | done: 13 segments, all in the opening chapter; verified after reload |
| Listening checklist | done (below) |

## Credits log
| When (MT) | Cycle used | Pilot used | Balance |
|---|---|---|---|
| 2026-12-16 ~21:30 | 2,299 | 1,905 | 279,430 |
| 2026-12-16 ~21:50 | 47,273 | 46,879 | 234,456 |
| 2026-12-16 ~22:55 (final) | 47,273 | **46,879** | **234,456** |
| 2026-12-18 ~21:15 (Marta recast: 1,083; owner's narrator auditions: 1,954) | 50,310 | 47,962 | 231,419 |
| 2026-12-19 ~10:00 (Mike narration + six edits: 43,601) | 93,911 | 91,563 | **187,818** |

## Flags for the owner (morning)
- Ceremony questions ("That is what you have been trying to show us.", "And inside the mine—", "You have been inside.") are Croft here; the old project had Fekete. The manuscript reads as Croft ("a man like Croft").
- "You already gave it one." (Ch2) is Anton here; the old project had Narrator.
- Arya Calder: stand-in voice Lily Wolff (old project's stand-in, Amara HQ, isn't findable). Neither was owner-picked.
- The old project has ~10 lines the owner edited in ElevenLabs that aren't in the manuscript (e.g. "We'll send signal every hour, at the top of the hour.", "And you came out?", "She glowered at him", "It is continuous in there, not cyclic."). Rendered here from the manuscript; port them only on the owner's word.

## 2026-12-18: Marta recast + port of old edits (owner, via Dark King)
Owner: "Marta's [voice] is way too grating… We need an evil but more palatable voice for Marta." Also on the old edits: "Port them".
**STATE: DONE 2026-12-18 ~21:15 MT. Marta is Petra on all 13 paragraphs, edits #2, #3 and #9 are in. The owner needs to listen and pick takes.** Owner's go: "go, render Marta's lines with Petra".

Result:
- Credits: **1,083** for Marta (plan 1,060). Cycle used 50,310, balance **231,419**.
- 23 over plan, cause found: ElevenLabs bills the "say it as" spelling, not the printed word (Aperiat → ah-peh-ree-at), plus nothing for spaces at the edges. Her Latin and "cyclic" add 25 characters. Counted that way the bill matches exactly: Petra 1,012 + narration inside blocks 66 and 70 71 = 1,083.
- Watch out: after a render the player runs on and renders the next unrendered line by itself (lines 61 and 79 got an extra take). Render in order, or pause at once.
- **Not from the audiobook:** another 1,954 credits that evening were the owner's narrator auditions (usage page, by voice): Adam, Archie, Arkadius, Fraser, Hugh and Mike at 265 each, plus a 364-credit voice-owner fee for Arkadius.
- Takes: 3 Petra takes on the 10 key lines, 1 on the other 3 (blocks 22, 59, 77). Extra takes were free.
- Old audio: kept. The December 16 takes are in each line's Generation History; clicking one restores the old voice too. The old voice is the spare character "Marta (old voice)".
- How: lines were moved to a new character with Petra's voice, which keeps the old takes. Don't use ElevenLabs' "reassign voice": it warns that it clears the audio.
- Settings: stability 0.65, speed 0.95, style 0, volume 100.
- The narration inside blocks 66 and 70 was rendered again with the same narrator voice and settings.
- Not checked: how it sounds. Only text, speaker, volume, takes and line lengths were checked.
- Edits #1, #4, #5, #6, #7, #8 went in on 2026-12-19 with the Mike render.

(Times below are from before the Mike render; see the 2026-12-19 section for current ones.)
Where to listen (opening chapter, "The First Spark — Part One"), best villain lines first:
| Time | Line |
|---|---|
| 20:57 | "Then it stops." "Document everything until it does." |
| 19:30 | "I don't know. I know what happened to Friedrich…" |
| 18:50 | "Evidently." … |
| 11:31 | Aperiat fons… (Latin) |
| 7:22 | "You have been standing outside for forty seconds." |
| 20:01 | "They were told what I know…" |
| 18:31 | "It is continuous in there, not cyclic…" |
| 18:46 | "As far as the first chamber, yes." |
| 24:20 | "Coffee." |
| 7:13, 7:49, 18:28, 20:55 | "Yes." / "Tonight." / "Yes." / "Yes." |

**Owner's final pick (2026-12-18, via Dark King):** **Petra - Expressive, Rich and Dramatic**, voice ID `ztyYYqlYMny7nllhThgo`.
- His words: "It's the second Petra down, the fourth one down. Petra, expressive, rich, and dramatic. That's the one we want for Marta."
- Confirmed in the Voice Library: English, hard German accent, female, middle-aged, characters, professional voice, 1x credit rate (no surcharge), 2-year notice period. ElevenLabs lists her as verified for `eleven_multilingual_v2`, the model this project uses.
- Not the same as "Petra - Captivating, Subtle & Warm" (`B1XJcNFgnONPp6VvKGJ6`).
- Out: "Marta - Calm and Sophisticated Narrator" (`yOhXTwcNX7GiQq8AsROm`).

**Render cost: 1,060 credits** for 13 paragraphs = 1,058 chars now, +2 from edit #9 (#2 and #3 don't change length). Assumes billing by whole paragraph; check ElevenLabs' own quote before generating.

Original plan (done, see Result):
1. Add Petra to My Voices and assign her to Marta, in the new project only. Playback Volume back to 100.
2. Render the shortest line first ("Yes.", 6 credits). Check that the old take is still in Generation History and can be selected. If it isn't, stop and tell the owner.
3. Apply the three edits in her lines:
   - #2, block 61: "It is continuous in there, not cyclic. The six minutes is what leaks out."
   - #3, block 64: "As far as the first chamber, yes."
   - #9, block 79: "Then it stops." "Document everything until it does." (space added between the quotes; the old project had none)
4. Render the rest: blocks 17, 19, 22, 34, 59, 61, 64, 66, 70, 72, 77, 79, 98.
5. Three takes on her 10 key lines, then the owner picks by ear.

Fallback: the old project is untouched and still has the old Marta's audio.
Blocks 66 and 70 also contain narration (49 and 26 chars). If the narrator's voice changes later, they need rendering again, up to 575 credits if billed by whole paragraph.

Direction for the menace: Multilingual v2 has no direction box, and any direction typed into the text is read aloud. So it comes from voice settings and take choice.
- Intent: quiet, certain, never raises her voice; unhurried; no warmth; lines end flat and final.
- Petra is naturally expressive, so hold her back: start with stability about 65, style 0, speed about 0.95. If she goes flat, lower stability to about 50.
- Check the cost before re-rendering with changed settings; only same-settings retakes are proven free.
- Lines that carry the menace: "You have been standing outside for forty seconds." / the Latin / "Evidently." / "The entry is the cost of the confirmation." / "Then it stops." / "Coffee."

Earlier shortlist, not chosen (Voice Library previews are free; ▶ on each card):
1. Juliet - Dark Villain Character: "cold, controlled, and menacing". American.
2. Kristen – Cold Evil Queen Villain: calm, regal, quiet menace. American.
3. Jessica Anne Bogart - Eloquent Villain: "cruel and calm". American.
4. Ilona - Calm & Confident: 70-year-old woman, German accent, English. Closest accent; not built as a villain.
5. Option: Voice Design from "German woman in her sixties speaking English with a clear German accent; low, smooth, controlled; menacing calm; cold rather than rasping; no harshness, no strain, no vocal fry". This is how the current Marta was made. Generating previews uses credits, so ask first.
Accent: Marta is German, and voices 1–3 are American. A library voice won't add a German accent on its own.

Old-project edits to port (all in the opening chapter, all owner text edits):
| # | Manuscript (new project now) | Old project (owner's edit) |
|---|---|---|
| 1 | "It is cold." Fekete had arrived at her side. | "It is cold." (narration dropped) |
| 2 | "It is continuous in there. Not cyclic. The six minutes is what leaks out." | "It is continuous in there, not cyclic. The six minutes is what leaks out." |
| 3 | "As far as the first chamber. Yes." | "As far as the first chamber, yes." |
| 4 | "And you came out." | "And you came out?" |
| 5 | (none) | New narrator line after it: "She glowered at him" |
| 6 | "What we build." Not a question. A recognition. | "What we build." Not a question, a recognition. |
| 7 | "The ones who go in first. What will happen to them." | "The ones who go in first? What will happen to them." |
| 8 | "We will send signal on the hour." | "We'll send signal every hour, at the top of the hour." |
| 9 | "Then it stops. Document everything until it does." | "Then it stops.""Document everything until it does." |

Cost estimate (Multilingual v2, 1 credit/char, charged per paragraph):
- Marta's 13 paragraphs: 1,058 chars. #2, #3 and #9 fall inside these.
- Other edited paragraphs: about 250.
- **Total about 1,300 credits; ceiling 1,500.** Retakes of unchanged text are free, so the 3 takes on her key lines add nothing.
- Marta's Playback Volume 80 gets reset to 100 when her voice is swapped, unless the owner wants to keep it.

## 2026-12-19: Narration re-render with Mike
**STATE: DONE 2026-12-19 ~10:00 MT. Mike narrates all 11 chapters; the six edits are in. The owner needs to listen and pick takes.**
- **Spent 43,601** (exactly the limit). Cycle used 93,911, balance **187,818**.

Owner's go (via Dark King): "go on Mike, up to 43,601 credits". Hard cap: cycle used must not pass **93,911** (50,310 + 43,601).
- Includes all six edits (#1, #4, #5, #6, #7, #8).
- How: new character "Narrator Mike" (voice `sK9x6ZfVqNFVgOBO3gjv`, default settings). Move each narration segment to it, then render paragraph by paragraph, pausing the player each time.
- To resume: skip any paragraph whose top button says "Regenerate" and whose narration is already on "Narrator Mike".
- First test (Chapter One, "That's not thermal error."): billed exactly 58; old take selectable and back again. Pass.
- Tip: after clicking a take, move the cursor to another paragraph and back before clicking a different take, or the click does nothing.

| Chapter | Plan | State | Cycle used after |
|---|---|---|---|
| One | 3,734 | done, exact | 54,044 |
| Two | 3,200 | done, exact | 57,244 |
| Three | 2,360 | done, exact | 59,604 |
| Four | 2,595 | done, exact | 62,199 |
| Five | 2,133 | done, exact | 64,332 |
| Six | 2,463 | done (billing page lagged; exact with Seven) | |
| Seven | 2,551 | done, exact | 69,346 |
| Eight | 3,000 | done, exact | 72,346 |
| Nine | 2,777 | done, exact with Ten | |
| Ten | 22 | done, exact | 75,145 |
| Opening (with the six edits) | 18,766 | done, exact | 93,911 |

Checked after a page reload: all 228 narration paragraphs are on Mike with today's take selected, volume 100, text unchanged apart from the six edits, every other speaker unchanged. Line lengths fit the text. **Not checked: how it sounds.**

Extra takes (12, all free; bill unchanged): "It is cold.", "And you came out?", "Evidently.", "What we build.", "The ones who go in first?…" and "I don't know…" now have 3 takes each from today.
- The top button tells you the cost: "Regenerate" = free retakes left (hover shows how many, 2 per render); "Generate" = the next take is charged.
- Every Mike-only paragraph still has 2 free retakes.

Old narration takes are in each paragraph's Generation History; clicking one brings the old narrator back for that paragraph.

Where to hear Mike:
| Chapter | Time | What |
|---|---|---|
| Opening | 0:00 | Title, then the sponsors arriving |
| Opening | 11:05 | The invocation in English, slow |
| Opening | 16:30 | "The resonance lasted six minutes…" |
| Opening | 22:20 | Quiet: "Her mother had known it…" to the end |
| Nine | 1:49 | Tense: "The hum deepened. The walls began to glow…" |

The opening chapter is now 22:43 (was 24:32), so all earlier times moved. Marta's new times:
| Time | Line |
|---|---|
| 6:41, 6:49, 7:15 | "Yes." / "You have been standing outside…" / "Tonight." |
| 10:40 | Aperiat fons… (Latin) |
| 17:04, 17:08, 17:22 | "Yes." / "It is continuous in there…" / "As far as the first chamber, yes." |
| 17:28 | "Evidently." (takes 09:56*, 09:55, 09:46) |
| 18:08 | "I don't know…" (takes 09:56*, 09:56, 09:47) |
| 18:36 | "They were told what I know…" |
| 19:27, 19:30 | "Yes." / "Then it stops." |
| 22:33 | "Coffee." |

## 2026-12-19: Mike speed test at 1.10 (owner, via Dark King)
Owner: "Mike's is slow. It needs to be like 1.1x if we can get it there."
**STATE: test line ready. WAITING for the owner to hear it and say go. Don't render the rest before that.**
- Test line: Chapter Nine, 0:46, "The tunnel lights flared white-hot…" (266 characters). New take 11:05 selected; old take 09:37 kept.
- 18.705 s → 15.544 s (17% shorter).
- **Free**: cycle used stayed 93,911. It used one of the line's two free retakes.
- How: Edit panel → "Override voice settings" → click the Speed track at 1.10. Per line only; Mike's character-wide setting is unchanged, and the effect of changing it is untested.
- Cost for the rest: 227 paragraphs. 224 have a free retake left (expected 0). 3 are charged, **617 credits**: "Evidently." 243, "What we build." 46, "I don't know…" 328. Most it could cost if free retakes don't apply: 43,195.
- 71 of the 228 also have another speaker, who gets re-read too.
- No project-wide gap setting. The docs say clips can be trimmed on the timeline; not tested.
- Room-sound plan: SOUND_DESIGN.md, 2026-12-19. Hold back the 45 paragraphs with Anton or Leora until that is settled.

## 2026-12-19: Mike at 1.10 everywhere (owner, via Dark King)
Owner: "The 1.1 sounds good with Mike, so let's keep the 1.1 throughout on Mike." / "do the shared ones too, and the 617 is OK"
**STATE: DONE. All 228 of Mike's paragraphs are at 1.10 (checked in the saved project, 241 segments).** The guard's 4 were done last, with his new voice.
- First run: 184 paragraphs, **617 credits** ("Evidently." 243, "What we build." 46, "I don't know…" 328); the other 181 were free.
- Second run (12:15 to 12:25): the 40 shared with Anton or Leora, **all free**. Cycle used still 94,528, balance **187,201**.
- Checked after a reload: all 40 have Mike at 1.10, the new take selected, the other voices' settings unchanged, and the text unchanged. **Not checked: how it sounds.** Anton, Leora and some Arya lines got new readings; the old takes are in each line's history.
- The speed override is per segment. Every one of the 40 still has a free retake.
- Editor quirks: changing the Speed slider by keyboard shows 1.10 but doesn't save (click the track). Saving can lag a second or two. The tick on a new take only shows after reselecting the paragraph.
- **Out of date now:** the downloaded Chapters Two and Eight, and the Chapter Two trial clips, use the takes from before the second run.

**Nothing is waiting for 1.10.** Eight is now 3:19 and Nine 2:53; the total is still 51:20.

| Chapter | Before any 1.10 | Now |
|---|---|---|
| Opening | 22:43 | 21:10 |
| One | 4:11 | 4:01 |
| Two | 3:46 | 3:34 |
| Three | 2:40 | 2:31 |
| Four | 3:04 | 2:54 |
| Five | 2:45 | 2:37 |
| Six | 2:57 | 2:46 |
| Seven | 2:54 | 2:45 |
| Eight | 3:29 | 3:18 |
| Nine | 3:07 | 2:54 |
| Ten | 2:51 | 2:50 |
| **Total** | about 54:27 | **51:20** |

**Voice tracks: all 11 chapters unmuted (2026-12-19).** The Opening and Two to Eight had been muted, cause unknown. Unmuted on Dark King's call (the owner is being told), confirmed after a reload; lengths and credits unchanged. **Check mute at the end of every run.** Fix: the speaker icon left of the timeline, once per chapter.

**Guard recast to Jacob L. (2026-12-19): DONE, 549 credits.** Owner: "We should definitely use Jacob L's voice. Second one down."
- Voice: **Jacob L. - Military & Tactical Commander**, ID `qQ6yw8h6WDUGtFoZPHRq` (Voice Library; English, American, male, 1x rate, no extra fee, 2-year notice). New character "Armed Guard Jacob", default settings.
- Cycle used 94,528 → 95,077 (42 checked first, then 507). Balance **186,652**.
- The old character "Armed Sponsor Guard" (Lead Officer) has no lines now but is kept. Old takes are in each line's history; every new take has a free retake.
- After a reload: all 4 lines on Jacob L. with the new takes selected, all 11 chapters unmuted, text unchanged.
- **Not checked: how he sounds, including whether he still sounds like a radio.** That needs the audio, and no downloads are approved yet.

| Chapter | Paragraph starts | Guard speaks | Line |
|---|---|---|---|
| Eight | 2:45 | 2:48 | "What the hell is it doing?" |
| Nine | 0:59 | 0:59 | "Stand away from the equipment!" |
| Nine | 1:06 | 1:22 | "Copy it. Now." |
| Nine | 1:58 | 2:00 | "Don't touch—" |

Before the recast, for the record:
**Armed Sponsor Guard ("sounds like he's on a radio")**: no effect, fade, volume change or line override on his clips, and he uses the same model as everyone. The designed voice "Lead Officer" is the likely cause. Recast waits for the owner's pick.
| Where | Line | Whole paragraph (billed) |
|---|---|---|
| Eight, 2:46 | "What the hell is it doing?" | 80 |
| Nine, 0:58 | "Stand away from the equipment!" | 124 |
| Nine, 1:04 | "Copy it. Now." | 303 |
| Nine, 1:59 | "Don't touch—" | 42 |
His own words are 89 characters; with Mike's narration around them the render is **549 credits**. The voice isn't used anywhere else.

Marta's times now (opening chapter):
| Time | Line |
|---|---|
| 6:12, 6:21, 6:45 | "Yes." / "You have been standing outside…" / "Tonight." |
| 9:53 | Aperiat fons… (Latin) |
| 15:52, 15:56, 16:09 | "Yes." / "It is continuous in there…" / "As far as the first chamber, yes." |
| 16:15 | "Evidently." (new take 11:50) |
| 16:54 | "I don't know…" (new take 11:51) |
| 17:23 | "They were told what I know…" |
| 18:13, 18:16 | "Yes." / "Then it stops." |
| 21:01 | "Coffee." |

Mike spots: opening 0:00, 10:17 (invocation), 15:21 ("The resonance lasted six minutes…"), 20:49 (quiet ending); Nine 1:40 (tense).

## 2026-12-18: Narrator too bassy and gruff (owner, via Dark King)
Owner: "There's too much bass in the narrator's voice, and it's a little too gruff."
**STATE: DONE, see the 2026-12-19 section above.**

**Owner's final pick (2026-12-18, via Dark King):** **Mike - Scottish Edinburgh Storyteller**, voice ID `sK9x6ZfVqNFVgOBO3gjv`.
- His words: "after listening to more of those, we're going to go with Mike, Scottish Edinburgh storyteller."
- Confirmed: English, Scottish, male, middle-aged, professional voice, 1x rate, no voice-owner fee, 2-year notice period, verified for `eleven_multilingual_v2`.
- Replaces First Spark Narrator for The First Spark. Keep First Spark Narrator in the account; don't delete it.

**Exact cost: 43,474 credits** (balance 231,419 → 187,945).
| Part | Credits |
|---|---|
| Narration, all 11 chapters (228 paragraphs) | 39,341 |
| Other characters' lines inside 72 of those paragraphs; re-rendered and billed with them | 4,145 |
| Narration edits: #1 drops a sentence (−31), #5 adds "She glowered at him" (+19), #6 no change | −12 |
| **Total** | **43,474** |
- Marta's blocks 66 and 70 are included in the 72. Their takes get replaced, so pick takes for those two after this render.
- Counted from the project with the billed spellings; the same method reproduces Marta's bill exactly.
- Edits #4, #7 and #8 (Croft, Croft, Henning) have no narration in their paragraphs: +127 credits if done in the same run, 43,601 total.
- Not re-rendered: the 40 paragraphs with no narration, including Marta's other 11 and the Report Reader's 12.

On "go":
1. Make a new narrator character with Mike's voice and move the narration to it. Don't use "reassign voice": it clears the audio. The old takes stay in each line's history, as with Marta.
2. Apply edits #1, #5 and #6 (and #4, #7, #8 if he says yes).
3. Render one shared paragraph first, check the old take is still selectable and the bill matches.
4. Render the rest in order, pausing the player after each. Free extra takes on key lines last.

Earlier options, for the record:
- The project's Narrator is **First Spark Narrator** (Voice Design). Back in September it was deliberately "nudged older/gruffer/weathered" (CAST.md), which is likely where the gruffness comes from.
- **Option 1, voice settings** (stability, similarity, style, speaker boost) on the current narrator:
  - Plan: one ~300-character narration paragraph, 3 settings → about **900 credits** for samples. Needs the owner's OK before spending.
  - Settings mostly change delivery. They can soften the gruffness a little but won't remove much bass.
  - 1b: remix the narrator in Voice Design: "less gruff, smoother, lighter low end". This reverses the September nudge. Previews use credits, so ask first.
- **Option 2, a lighter narrator** (Voice Library previews are free). Keeps the Scottish lilt the current narrator has:
  - Mike - Scottish Edinburgh Storyteller: "mid-ranged, softer tones, clean and clear".
  - Fraser - Glaswegian Storyteller: "calm, clear, grounded and warm".
  - Archie - Warm, Clear and Storytelling: "warm… natural Scottish lilt".
  - Non-Scottish alternative: Brian - Warm Clear Narrator (American, "smooth, close, dry studio sound").
  - Skipped as gravelly: Adam (Classic Scottish Storyteller), Arkadius.
- **Option 3, bass only, 0 credits:** cut the low end on the exported files. ffmpeg is installed here, e.g. `ffmpeg -i in.mp3 -af "lowshelf=f=200:g=-4" out.mp3`.
  - It fixes boominess, not gruffness.
  - The chapter export is one mixed file, so the cut hits every voice, not just the narrator.
  - I know of no EQ option in ElevenLabs' export.
## Blocked
(none)

## Listening checklist (owner)
Open the newest "Rings of Dust" on the Audiobooks shelf. Opening a chapter can auto-play.
Three takes: click the paragraph, then Edit panel → **Generation History**. ▶ plays a take; clicking a take makes it the one used. `*` = currently selected (the newest take everywhere).

**Chapters (one pass each, all rendered):**
- [ ] The First Spark — Part One: Von Grutzen & The Coal Mine (opening, ~22 min)
- [ ] Chapter One: The Abandoned Mine
- [ ] Chapter Two: Naming the Unknown
- [ ] Chapter Three: Funding Shadows
- [ ] Chapter Four: The Signal Speaks
- [ ] Chapter Five: The First Accident
- [ ] Chapter Six: Experiments in Control
- [ ] Chapter Seven: The Memory in Stone
- [ ] Chapter Eight: Fracture
- [ ] Chapter Nine: Entombed
- [ ] Chapter Ten: Aftermath

**Three-take paragraphs. Opening chapter (speaker → takes):**
| Line | Speaker | Takes (MT) |
|---|---|---|
| "It is cold." | Fekete | Dec 19: 09:57*, 09:57, 09:43 |
| "Yes." | Marta (Petra, Dec 18) | 21:14*, 21:13, 21:05 |
| "I understood Iceland to be cold…" | Fekete | 22:39*, 22:38, 22:30 |
| "You have been standing outside for forty seconds." | Marta (Petra, Dec 18) | 21:14*, 21:13, 21:11 |
| "Tonight." (first) | Fekete | 22:39*, 22:39, 22:30 |
| Aperiat fons… (Latin) | Marta (Petra, Dec 18) | 21:14*, 21:13, 21:11 |
| Quaerimus: magnam… (Latin) | Sorokina | 22:39*, 22:39, 22:30 |
| Sigilletur. Fiat manifestatio. (Latin) | Fekete | 22:39*, 22:39, 22:30 |
| "That is what you have been trying to show us." | Croft | 22:39*, 22:39, 21:24 |
| "And inside the mine—" | Croft | 22:39*, 22:39, 21:24 |
| "It is continuous in there, not cyclic…" | Marta (Petra, Dec 18) | 21:15*, 21:11, 21:11 |
| "You have been inside." | Croft | 22:40*, 22:40, 21:24 |
| "As far as the first chamber, yes." | Marta (Petra, Dec 18) | 21:15*, 21:14, 21:11 |
| "And you came out?" | Croft | Dec 19: 09:56*, 09:56, 09:46 |
| "Evidently." … | Marta (Petra) + Mike | Dec 19: 09:56*, 09:55, 09:46 |
| "What we build." | Kessler + Mike | Dec 19: 09:56*, 09:56, 09:46 |
| "The ones who go in first?…" | Croft | Dec 19: 09:56*, 09:56, 09:47 |
| "I don't know. I know what happened to Friedrich…" | Marta (Petra) + Mike | Dec 19: 09:56*, 09:56, 09:47 |
| "Do they." | Croft | 22:41*, 22:41, 22:30 |
| "They were told what I know…" | Marta (Petra, Dec 18) | 21:15*, 21:14, 21:11 |
| "Then it stops." "Document everything until it does." | Marta (Petra, Dec 18) | 21:15*, 21:11, 21:11 |
| "Coffee." | Marta (Petra, Dec 18) | 21:15*, 21:13, 21:10 |

**Three-take paragraphs. Chapter Ten report (Report Reader):**
Classified Report · Summary · Observations · Access tunnel · Internal chambers · Basalt walls · Audio monitoring · Personnel · Conclusions · Directives · Internal Note · Notation: each has 3 takes (~22:30, ~22:42, ~22:42–22:43*).

**Accent check:** Croft (Hungarian), Fekete, Marta (German), Kessler, Sorokina (Russian), Report Reader. Judge by ear in the takes above; I can't hear audio.

## 2026-12-27: The First Spark on Gemini, one narrator
- **Part 1 (Chapters 0 to 10):** public on YouTube, playlist "Rings of Dust audiobook".
- **Part 2 (Chapters 11 to 16):** recorded and mixed with a cold, documentary mood (owner ruling 2026-12-27; Part 1 keeps its suspense). Waiting for the owner to listen.
- **Part 3 (interlude "The Watch" and Chapters 17 to 21):** recorded, mix in progress.
- **Say it:** Verguld = "ver-GOLD", Vergulden = "ver-GOLD-en" (owner 2026-12-27). Spell them Vergold and Vergolden for the narrator only; the book keeps Verguld.
- **Text:** 20 date and continuity fixes in Parts 2 and 3 and novel Chapter 9, plus the Lore Bible timeline to match (Wilhelm finds the drives in 1961 at 28, Klaus born 1964, route starts 1987).
- **Swearing:** the book says the actual word, never "he swore" (owner ruling).
- **Recordings stay out of the repo.** Working files live in the Audiobook Studio and on the owner's H drive.
