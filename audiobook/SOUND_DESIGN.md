# Rings of Dust — sound design (music + SFX)

Owner briefs, logged as given. Cues are generated in ElevenLabs Music / Sound
Effects, then placed in the Audiobooks project (or mixed in post if the editor
cannot layer them). Nothing here is generated until the owner says go per cue.

## The First Spark — Part One

### Music
| Cue | Brief (owner, 2026-09-26) | Length | Status |
|---|---|---|---|
| Part One intro | **airy, austere, cold, suspenseful.** Lead-in under the part title and the first paragraph (sponsors arriving, Iceland 1938). | 1:30 | **generated 2026-09-26** in-project (Music panel, v2, instrumental): 3 takes "Cold Expedition 1938", "Iceland 1938 Expedition", "Iceland 1938 Ground" (~4k credits). **Owner picked "Iceland 1938 Expedition"; placed 2026-09-26 on the music track from 0:00 of the Part One intro chapter.** Owner: "too loud, and you can't hear the wind" → interstitial built: clip 1 at 35% vol, fade in 3 s, fade out 25 s (dips from 1:05 into the wind at 1:03); clip 2 (same take) at 1:28, 30% vol, fade in 10 s, fade out 20 s (music returns under the wind's tail). |

### SFX (Part One intro / Chapter One)
| Cue | Brief | Placement | Status |
|---|---|---|---|
| Cars pulling up | three vehicles on a rough track: engines approaching, tyres on frozen gravel, doors | "The sponsors arrived in three separate cars…" / "The cars stopped. The doors opened." | generated 2026-09-26, 4 takes × 20 s. Take 1 was placed at 3:00, then REPLACED 2026-09-26: owner said the multi-car takes "sound like crunches and noises, not an automobile". New cue "Old-fashioned vintage automobile… brakes squeal and screech as it stops" (20 s), **owner picked take 2; placed 2:46–3:06 (owner: screech was ~2 s late at 2:48, nudged back) so the brake screech lands on "The cars stopped." (~2:59).** Owner note: these are early-1930s cars, barely past horse-and-carriage (Model T feel: thin sputtering engines, rattle, hand-crank era). Alternate "Model T era" cue generated 2026-09-26 (4 takes × 20 s, in SFX History at the top): thin sputtering engines, rattling bodywork, leaf springs, tinny doors. Owner to compare against the placed take. |
| Wind | steady cold Icelandic wind, exposed ridge, no rain | under the ridge paragraphs | generated 2026-09-26, 4 takes × 30 s, Loop on. **Owner picked take 2; placed at the Hengill ridge paragraph.** Owner: "very hard to hear" → clip volume raised to 180% (editor max 200). |
| Footsteps on snow | crunching snow, several people walking | after the doors open | generated 2026-09-26, 3 takes × 10 s. **Owner picked take 2; placed at 3:34 (the Fekete "came out of the Horch" paragraph) on the sound-effects track.** |

## Rules
- Music under narration sits well below the voice; ducking, not a bed at full level.
- No cue may carry burn/attrition vocabulary in its label (see CAST.md rules).

## Notes
- In-project SFX panel: Duration "Auto" gave 1–3 s clips; set Custom explicitly (max 30 s). Each generate = 3 takes. Two junk gens from the first pass (1 s cars, 3 s snow) are in History; ignore.
- No "auto-suggest sound effects from text" feature found in the Audiobooks editor (2026-09-26); SFX are placed by hand per paragraph.
- Placement method that works: expand the timeline, seek the playhead by clicking the target paragraph in the editor, hover the History row, click its "+" (left of "···"). Toast confirms "imported successfully". Clip lands at the playhead on a music/SFX track.
- Clips snap to paragraph starts; a 2 s nudge by dragging snaps back. Working method: delete the clip, click the ruler at the wanted time (playhead), re-import from History with "+". Deleting a clip moves the playhead, so set the playhead after the delete.
- Owner: "music should come on before we hear the title" → four 3 s breaks (editor max 3 s each) inserted before the "Rings of Dust" heading = 12 s music lead-in (owner: "music needs to hit like 10 seconds before the title"). Music clip stays at 0:00. SFX/music clips are anchored to the speech and moved with it, so wind/car/snow stayed aligned.
- Pronunciation alias for Reykjavik revised again: "Rayk-yah-vik", then "Rake-yuh-vik" (owner dictated) (owner: the "ya" was swallowed in "Rake-yavik"). Intro paragraphs 1 and 3 regenerated; Chapter Ten line regenerated earlier with the prior alias, redo if it matters.
- 2026-09-26 late: owner reports music "not coming in until 20 seconds". Cause: the "Iceland 1938 Expedition" take itself has a ~20 s quiet build (waveform), not the clip position (clip is at 0:00). Clip volume raised 35→60, fade-in 0. Left-edge trim by drag is not supported in the editor. Re-generating a take that "starts at full presence from the first second" (3 takes, 1:30) for the owner to choose.
- Reykjavik alias now "Rake ya vik" (owner: "Rake-yuh-vik" read as "rake you vic"; he wants "rake ya vic"). Intro paragraphs 1 and 3 regenerated. Reliable regen method: LEFT-click into the paragraph text (Edit panel switches to "Edit Speech", top button reads "Regenerate"), then click Regenerate.
- Owner ruling 2026-09-26: cut the first 16 s of "Iceland 1938 Expedition" so seconds 16–26 play under the 12 s lead-in before the title; also wind before the title. Done offline: `ffmpeg -ss 16` → Downloads/Iceland_1938_Expedition_from16s.mp3 (74 s, 0.3 s fade-in), uploaded via the Files panel, placed at 0:00 (60%, fade-out 10 s). Original music clip 1 deleted; the 1:28 return clip stays.
- Files-panel placement: hover the tile → "+" (top-right of tile) inserts at the playhead; set the playhead by clicking the ruler first. Dragging tiles/clips does not work. Note: ElevenLabs warns uploaded audio "cannot be published to distribution platforms" (export is fine).
- Wind take 2 also placed at 0:00–0:30 under the lead-in (owner: "I kind of want to hear some wind before the title too"), 180%, 5 s fade-out. The ridge-paragraph wind clip stays.
- Owner pass 2026-09-26 (late): car clip 100→90%; music clips 60→50% (intro cut) and 30→27% (1:28 return); new cue "Three 1930s cars rolling to a stop… doors creak open and slam" (10 s, 4 takes), take 1 placed at the start of "The cars stopped. The doors opened." (~3:20 with the 12 s lead-in); wind replaced: "Strong gusting wind… distinct gusts, not white noise" (30 s loop, 4 takes), take 1 placed at 0:00 and at the Hengill ridge paragraph (~1:14), both to be 200%. Old steady-wind clips deleted.
- Gotcha: the compact SFX History list reorders; the full "History >" list is ordered newest generation first, so read the row label before pressing its "+". Two mis-imports (car-doors at 0:00 and 1:17) were deleted.
- Owner pass 3 (2026-09-26): BOTH car clips removed (approach+screech, and engines-off/doors) as "loud and not matching the story". Single new cue "old 1930s car braking: brakes squeak and squeal as it stops… doors creak open, then slam" (10 s, 3 takes), take 1 placed at the start of "The cars stopped. The doors opened." (3:20), 70%. Music after the first cue halved: 1:28 return clip 27→13%.
- Owner pass 4 (2026-09-26): the 10 s brakes+doors cue replaced by TWO short cues: "Starts instantly… brakes squeak and squeal… to a stop" (5 s) at 3:20, the first word of "The cars stopped."; "Two heavy vintage car doors… creak open… slam shut" (7 s) at 3:22, on "The doors opened." Both at 35% (owner: "fifty percent too loud").

### Sound scan of the Part One intro chapter (text-driven cue list, 2026-09-26)
| Where | Text beat | Cue | Status |
|---|---|---|---|
| 0:00 | title lead-in | gusty wind + music | placed |
| ~1:14 | "The track ran along… Hengill" | gusty ridge wind | placed |
| 3:20 | "The cars stopped." | brake squeal | placed |
| 3:22 | "The doors opened." | doors creak open, slam | placed |
| ~3:46 | Fekete steps out | footsteps on snow | placed |
| ritual | "The chanting was not melodic… tonal, sustained" (paras ~36–44) | low tonal chant drone, sustained, under the Latin | proposed |
| ritual | "Then silence." | hard cut of the chant drone | proposed (comes free with the drone ending) |
| ritual | "The resonance arrived… as though the air itself was listening" (~51–56, six minutes) | very low sub-bass hum, barely audible, no rhythm | proposed |
| mine mouth | "They went in." → "the lamp-light was gone" (~82–96) | cave-mouth ambience: hollow air, distant drips, faint echo | proposed |
| mine mouth | "They went in." | boots on stone receding into echo | proposed |
| end | "Coffee," / thermos | thermos cap, pour | proposed (small) |
Nothing else in the chapter names a sound. The calf and the blood are written without sound and should stay that way.
- Owner pass 5 (2026-09-26): "Starts instantly… brakes" clip removed (owner: "dumbest thing"). Doors cue at 3:22 KEPT (owner liked it). New cue "Only the squeak of car brakes… nothing else" (4 s, 3 takes) generated and left in SFX History for the OWNER to place himself. Ritual chant drone (30 s loop, 3 takes) generated, not yet placed; resonance hum, mine-mouth ambience/boots, coffee still to generate.

## Dialogue tags (owner ruling 2026-09-26, applied 2026-09-27)
"Cut he said, she said" throughout. In the ElevenLabs project the 13 tagged paragraphs of the Part One intro were edited by hand (tag segment deleted, trailing comma → period, speaker re-assigned per segment via the Characters panel). Source of truth for rebuilds: `audiobook/normalize.py` TAG_CUTS / TAG_CUT_PREFIX (audiobook build only; the novel text is untouched).
Editor gotchas learned: triple-click selects one voice segment, not the paragraph; refs go stale after every edit; JS-set DOM selections need a ~1 s settle before clicking a character row or the click lands on the previous selection; read speakers from `data-voicename` on the leaf spans, not from colours.
- 2026-09-27: found and removed duplicated paragraphs in the ElevenLabs editor ("They were not wrong…" ×3 → 1, "Count Istvan Fekete came out…" ×2 → 1); origin unknown (appeared during the tag-cut edits / undo). Removal method: JS range from the end of the previous paragraph to the end of the duplicate, then one Backspace. Re-rendered: the six narrator paragraphs containing Reykjavik / Istvan / Fekete (new aliases), and Fekete's seven lines (new voice).

## Tone / emotion (owner question 2026-09-27)
Multilingual v2 has no emotion tags. Per line: (1) punctuation/phrasing, (2) Edit Speech → "Override voice settings" (Style Exaggeration up, Stability down), (3) switch that paragraph's Model to **Eleven v3** (available in the dropdown) and put inline audio tags in the text, e.g. "[sarcastic] Evidently." — done for Marta's "Evidently." after Fekete's "And you came out." (v3 does not use the pronunciation dictionary; fine for short lines without names).
- Owner edited the line to `She glowered at him [sarcastic] "Evidently."` (2026-09-27). Typing inside a voiced segment keeps that segment's speaker, so the narration went to Marta; fixed by selecting "She glowered at him " and clicking the Narrator row. Rule: after any in-editor text edit, check `data-voicename` per segment.

## 2026-09-27 — ceremony night bed (Part One)
- Scene: "The ceremony was held…" **8:59** → "First light came…" **19:58** (outdoors, full moon, altar 40 m south of the entrance; nobody goes inside until first light).
- Cue: SFX "Very quiet cold night ambience outdoors in Iceland under a full moon: soft steady low wind…, distant owl…, seamless loop", Loop **On**, 30 s, take 2 (owner pick).
- Placement: one audio track, **22 tiles end to end** (8:59, 9:29, … 19:29; last ends 19:59). Volume **15%** on every tile; fade-in 10 s on the first, fade-out 10 s on the last.
- How: SFX History "+" for the first tile, then select tile → Edit Audio "More options" → **Duplicate** appends the next tile on the same track. Right-click on clips gives only the generic timeline menu; Delete/Duplicate/Download live in that "More options" menu.
- ⚠ Stray: a zero-length copy of the same cue sits at 8:59 on the track above (a failed edge-resize collapsed it; it cannot be selected). Inaudible; delete it if a way appears.
- Page state: ElevenLabs telemetry floods the console (~3000 warnings), which makes screenshots/form tools time out; JS + coordinate clicks still work.
- Marta character Voice Volume set to **80%** (owner: too loud).
- Music: project Music panel has no "Saved" section; saved Marketplace tracks (8 at elevenlabs.io/app/music/saved) are reachable by typing the title in the panel's search box.

## 2026-12-14 — Red Squirrel's "Audiobook Studio" (Gemini TTS) received
- Owner handoff via Dark King. Zip unpacked (read only, nothing installed or run) at `C:\Users\hexti\rings-of-dust-tools\audiobook-studio\` — outside this repo; it's a third party's tool, not committed here.
- Code check: only calls Google Gemini; Flask binds 127.0.0.1:5055; no other network/exec. No key inside.
- What it is: **single-narrator** Gemini TTS (`gemini-3.8-flash-tts`), one designed voice for the whole book, ~4,000-char pieces, MP3 per chapter. No multi-cast inside a piece, no SFX/music.
- Our book (audiobook/build, 34 files): **808,429 chars ≈ 227 requests ≈ ~16 h audio**. At Paid Tier 1's 100 requests/day → ~3 days. Red Squirrel's observed cost: ~$8–10 for 515k chars/10 h → ours roughly scales to ~$13–16 (his rate, not a quote).
- Fit: cannot replace the ElevenLabs full-cast production (Part One has ~17 characters, SFX, music). Could produce a cheap **single-narrator edition** of the whole novel from the existing build files (needs a tiny converter: `[[BREAK]]` → `---`).
- Owner decision pending. Rules carried over: owner puts the key in gemini_key.txt himself; ask before any paid request; never edit the manuscript.
- **Decision 2026-12-16 (owner, via Dark King): stay on ElevenLabs, park the Gemini toolkit.** No single-narrator edition. Toolkit stays unpacked at `C:\Users\hexti\rings-of-dust-tools\audiobook-studio\`; nothing installed or run, no Google key.
- **Adopted 2026-12-16 (owner, via Dark King): four working rules carried over from the toolkit's notes, for the ElevenLabs full-cast production.**
  1. Keep voice direction plain: simple, literal wording. Theatrical prompts make voices over-act.
  2. Render voice-critical passages in short pieces (about 1,500 characters). Long takes drift.
  3. Key passages get 3 takes; keep the best.
  4. Watch accents on foreign characters' lines. Use explicit accent wording and re-check those lines after rendering.
  Standing rules still apply: ask the owner before anything that spends credits; listen back before calling a render done.
- **Restart requested 2026-12-16 (owner, via Dark King):** start the production over using Red Squirrel's rules, keeping the full cast (not his single narrator). Plan and costs are in `audiobook/RESTART_PLAN.md`. The current project `eeVIfOiNThtYoqsRgd64` stays untouched as the fallback; the restart will be a new project. **Nothing created or rendered yet: waiting for the owner's go on the engine and plan.**

## 2026-12-16 — Restart Part 1 pilot: progress (paused, usage limit)
- New project created (Multi cast, Multilingual v2) from rebuilt `dist/Rings_of_Dust_First_Spark_Part1.epub` (current manuscript, Friedrich fix in). Bookshelf name "Rings of Dust", newest; URL id 476a058e8a731b39a114c4e27a86aa6f. Old project eeVIfOiNThtYoqsRgd64 untouched.
- Cast set at creation: Narrator=First Spark Narrator, Leora, Marta (German), Anton Weiss, Croft, Fekete, Sorokina, "Lead Sponsor Envoy"=Lead Sponsor, "Armed Sponsor Guard"=Lead Officer. Arya still Lily Wolff (Amara HQ not findable). "Unnamed speaker"=Sully, unchecked. Kessler, Van den Berg, Report Reader not detected: add in editor.
- 24 pronunciation rules filled from PRONUNCIATIONS.md + cyclic. brazier/lux/myrrh left blank.
- Creation auto-rendered only a few paragraphs (~1,100 credits). Credits used this cycle: 1,492 / 281,729.
- Speaker fixes still to do vs old project: Latin (Aperiat→Marta, Quaerimus→Sorokina, Sigilletur→Fekete); "That is what you have been trying to show us." / "And inside the mine—" / "You have been inside." → Fekete (new had Croft); "You already gave it one." → Narrator? (old) vs Anton (new); Ch9 two officer lines → Lead Officer; Ch10 all 12 report blocks → Report Reader; check "Tonight." pair order; Kessler line "What we build."
- Old project has ~10 owner in-editor text edits not in the manuscript (e.g. "We'll send signal every hour, at the top of the hour.", "And you came out?", "She glowered at him"). Owner to decide whether to port.
- Not yet: full render, 3 takes on key passages, Marta playback 80, listening checklist.

## 2026-12-19: Voices sound like different rooms (owner, via Dark King): PLAN ONLY, nothing changed
Owner: "it sounds like it was recorded in a different space… I'm wondering how we can even out the background noise or add some music or sound to the background so that it seems like they're in the same space."

**Recommendation:** clean and match the voices outside ElevenLabs with ffmpeg, then put one quiet continuous background under each scene. Try it on one minute first. 0 credits for the trial.

### Measured so far
Source: the 1 October export of the OLD project's opening chapter (already on the PC), plus the Report Reader's source recording. "Pause level" = how far the 1–6 kHz sound drops below the speech in the gaps. Bigger drop = drier. Samples are short (2–25 s per voice), and I can't hear them.

| Voice | Pause level | Reads as |
|---|---|---|
| First Spark Narrator, Sorokina | about −60 to −75 dB | dry |
| Fekete | about −60 to −80 dB in most pauses | dry, but nothing above 12 kHz, so a little dull |
| Leora | −30 to −36 dB, steady through a 1-second pause | **room sound is in the voice** |
| Report Reader (source clip, before ElevenLabs' noise removal) | −27 to −37 dB | **room or noise in the recording** |
| Croft, Kessler | −25 to −47 dB | unclear: background wind was playing under these lines |
| Mike, Petra, Anton, Arya, Lead Sponsor, Lead Officer | not measured | not in any file on the PC |

### Every voice in Part 1
Lines = separate speaking parts.
| Character | Lines | Characters | Chapters | Where the voice came from | Room risk |
|---|---|---|---|---|---|
| Mike (narrator) | 241 | 39,329 | all | library, "clean and clear" | unknown |
| Anton Weiss | 40 | 1,897 | One–Nine | owner's mic recording, cloned | **high** (same setup as Leora) |
| Arya Calder | 25 | 770 | One–Nine | library (Lily Wolff, stand-in) | unknown |
| Dr. Leora Henning | 18 | 844 | Opening, One–Six, Eight | owner's mic recording, cloned | **high, measured** |
| Marta (Petra) | 15 | 1,012 | Opening | library | unknown |
| Report Reader | 12 | 2,017 | Ten | friend's phone/Telegram clip, cloned | **high**, but alone in his chapter |
| Lead Sponsor | 7 | 325 | Eight | designed | low |
| Croft | 6 | 174 | Opening | designed | unclear |
| Fekete | 4 | 130 | Opening | designed | low, measured |
| Lead Officer (armed guard) | 4 | 89 | Eight, Nine | designed | **worst: owner says he sounds like he's on a radio. Being recast first** |
| Sorokina | 1 | 241 | Opening | designed | low, measured |
| Kessler | 1 | 16 | Opening | designed | unclear |

### What each option can do
- **(a) Cleaning.** Steady noise and echo in the pauses can be mostly removed. Echo underneath the words can only be reduced; pushed hard, the voice turns watery. Adding shared reverb doesn't remove a room that is already there. ElevenLabs' "Remove background audio" is in each line's Edit panel; its Voice Isolator is listed at 1,000 credits a minute and is said to handle reverb. Not tried here.
- **(b) Voice settings.** ElevenLabs says high Similarity can copy background noise from a poor recording, and that clones copy room echo. So lower Similarity, and try Speaker Boost off, on Anton and Leora only. A changed-speed retake was free on 2026-12-19, so this is probably free too.
- **(c) Re-clone or recast.** If Anton and Leora still sound roomy: clean the original recordings with Voice Isolator and clone them again. That fixed Cole ("that isolated voice is perfect"). The owner has to do the cloning and the consent box himself. Rendering all 45 of their paragraphs again: **5,522 credits** (a new voice is charged, as with Marta), plus about 1,000 per minute of recording cleaned. Recasting costs the same 5,522 without the cleaning.
- **(d) Level and tone.** Match loudness and tone per voice with ffmpeg, 0 credits. The project also has a switch, "Normalize volume to meet audiobook standards" (Project settings → Advanced, off now). It evens out volume, not rooms.
- **(e) One background per scene.** The strongest trick for "same place", and it covers leftover room noise. Opening: cold wind, already in the SFX history (3 takes, 30 s loops, 0 credits). Chapters One–Nine: a low cave and equipment hum, to be made. Chapter Ten: nearly silent, a dry office. No music under dialogue, only at openings. A new 30 s sound is about 1,200 credits by ElevenLabs' listed 40 per second; check the quote in the panel first.
- **(f) On exported audio.** The project exports a chapter as one file or as a **Paragraphs ZIP** (one file per paragraph), MP3 or WAV. There is no per-voice export. Paragraphs with two speakers have to be split by timing, which worked on the old export. 0 credits, repeatable, and the ElevenLabs project stays untouched. Downside: the finished mix lives outside ElevenLabs, so any later line change means exporting and mixing that chapter again.

### Export sizes (MP3, 192 kbps; estimates from running time)
| What | Length | Size |
|---|---|---|
| Chapter Two only (the trial) | 3:46 | about 5.5 MB |
| Opening, Two, Eight, Ten (every voice at least once) | 32:49 | about 47 MB |
| All of Part 1 | 54:24 | about 78 MB |

### Trial scene
**Chapter Two, 0:48 to 1:50** (about a minute): Arya, Mike, Anton and Leora together, including both high-risk voices.
1. Export Chapter Two as a Paragraphs ZIP (needs the owner's OK: a download to his PC).
2. Measure the four voices, clean and match them, add a temporary room tone made in ffmpeg. 0 credits.
3. Give him before and after. If Anton or Leora still sound roomy, try the Similarity change, then (c).

### Order, so nothing is paid for twice
- Settle Mike's speed first, then this trial, then render.
- 45 paragraphs contain Anton or Leora. The 40 that also have Mike were left out of his 1.10 pass (done 2026-12-19 for everything else); do them once the voices are settled.

## 2026-12-19: Room sound measured on the new renders, and the Chapter Two trial
**This replaces the measurements in the plan above.** Owner OK'd the download ("OK to download the audiobook files"): Opening, Two, Eight, Ten as Paragraphs ZIPs, 44 MB, 0 credits. A Paragraphs ZIP includes the voices even when the chapter's track is muted.
- Audio is outside the repo, not committed: `H:\AGproject\Rings of Dust\` (scripts in `ElevenLabs version\Scripts (Dec 2026)\`).
- **Correction: Leora is clean.** The room sound reported earlier came from the old project's export, which probably had background sound under her lines. Anton is mostly clean too. Nothing measured here supports re-cloning or recasting either of them.

**What makes it sound like different rooms**
1. Loudness: the other characters play 4 to 9 dB louder than Mike.
2. Tone: each voice has a different balance of low and high.
3. ElevenLabs drops to dead silence between speakers (about -88 dB), so any room tone switches on and off with the voice.

**Voices, worst first** (pause level is relative to speech; lower is cleaner)
| # | Voice | Measured | Meaning |
|---|---|---|---|
| 1 | Lead Officer (guard) | very little low end (120-300 Hz at -19.5 dB, others -3 to -8), nothing above 14 kHz, 9 dB louder than Mike | squeezed into a radio-like band. One 1.4 s line only |
| 2 | Report Reader | steady -42 to -45 dB in pauses, slowest fade after words | real room or hiss, but alone in Chapter Ten |
| 3 | Croft | steady -45 to -48 dB after words | some room or hiss |
| 4 | Anton | short tail, then -58 dB or lower; boomy | mostly tone |
| 5 | Arya | -56 to -66 dB; dull | tone and loudness |
| 6 | Leora | -61 dB or lower; thin and bright | tone only |
| 7 | Lead Sponsor, Sorokina, Petra, Fekete, Mike | about -60 dB or lower | clean |

Kessler not measured (one 16-character line).

**Trial:** Chapter Two, "Because it isn't physics anymore…" to "Yes." (62 s; now about 0:45 to 1:47). Files `ChapterTwo_trial_BEFORE.mp3` and `ChapterTwo_trial_AFTER.mp3`.
- Mike is at 1.10 in only one of the four paragraphs; the other three contain Anton or Leora and use the current takes.
- Loudness: Mike +2.8 dB, Anton +0.2, Arya -3.2, Leora -1.8. Spread between voices 5.1 to 1.8 dB.
- Tone: gentle EQ, 4 dB at most. Anton less boomy, Leora fuller and less sharp, Arya clearer.
- One faint shared stone-room echo on everyone; one continuous quiet air and generator hum, about 28 dB under the voices.
- Both files have the same overall loudness, so the comparison is fair.
- No noise removal: these four didn't need it.
- Not checked by ear.
