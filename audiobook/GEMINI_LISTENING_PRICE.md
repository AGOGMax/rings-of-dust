# Gemini listening check: price only (2026-12-19)
Owner, via Dark King: "have Rings of Dust price the Gemini listening check". **Nothing was run, sent or bought.**

**Total: about $0.60 for one full pass of Part 1, under $2 if the model writes a lot. The real outlay is Google's minimum prepayment, usually $5.** Prices double on 1 January 2027.

## Sums
Model `gemini-3.8-flash`: still available, stable, no shutdown date, now "previous-generation". Audio is 32 tokens a second.
Standard price per million tokens: $0.75 in, $3.75 out (including thinking) until 31 Dec 2026; $1.50 and $7.50 from 1 Jan 2027.

| | Scene check | Voice check | Both |
|---|---|---|---|
| Requests | 40 clips, up to about 90 s | 12 reels, one per character | 52 |
| Audio in (3,080 s x 32) | 98,560 | 98,560 at most | 197,120 |
| Instructions and script in | 51,882 | 12,000 | 63,882 |
| Output, expected (2,000 each) | 80,000 | 24,000 | 104,000 |
| **Cost, expected** | $0.41 | $0.17 | **$0.59** |
| Cost, high (8,000 output each) | $1.31 | $0.44 | **$1.76** |
| From 1 Jan 2027 | | | $1.17 / $3.51 |

- From Google: prices and 32 tokens a second. **My estimates:** clip counts, instruction length, output length. Script is 47,529 characters at about 4 per token.
- Repeat pass: the same for everything, or a few cents for only the fixed clips.
- Batch mode is half price. Newer Gemini Helium and Hydrogen already cost the 2027 prices.
- Other splits: one per paragraph (269 requests) $1.01 to $3.23; one per chapter (11) about $0.26, but vaguer.

## Data and terms
- Free tier: Google uses the content to improve its products, and people may review it. Paid: not used to improve products, logged for a limited time for abuse checks. In the EEA, UK and Switzerland the paid data terms apply to the free tier too.
- ElevenLabs' Prohibited Use Policy (9 Oct 2026) bans using its output to train or improve any AI model. Free tier therefore looks like a conflict outside those regions. I found no rule against paid checking. My reading, not legal advice.
- The same policy bans "bots, scraping, or automated tools to extract data". Exports here were clicked by a scripted browser. Probably not the target, but the owner pressing Export himself avoids the question.

## Sources (read 2026-12-19)
ai.google.dev/gemini-api/docs: pricing, tokens, audio, rate-limits, billing, deprecations; ai.google.dev/gemini-api/terms; elevenlabs.io: terms-of-use, use-policy, creative-terms, vla.
