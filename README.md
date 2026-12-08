# Best AI Shorts Formula — Lock Hook, Caption & Retention

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A compact, repeatable formula for making AI Shorts of 60 seconds or
under — hook template, caption system, retention beat map and tool
chain — applied beat by beat to the example Short, "I Let My AI Farm
a Testnet While I Slept".

`main.py` writes that formula (exactly 280 characters, the gate
maximum, with no trailing newline) to `/output/entry.txt`,
deterministically, on every run.

## The entry

> HOOK 0-2s: 06:00 alarm, balance up; 'AI farmed while I slept-' +$ freeze; loop '02:00 broke it.' CAPS: word-by-word white, yellow $/times, bottom. BEATS 2-10: 02:00/03:30/05:00; 10-20 fail; 20-28 balance; 28-30 'tomorrow?' loops back. TOOLS: Runway, ElevenLabs voice, CapCut caps.

## The four locks

- **Hook (0–2s):** the opening frame is a 06:00 phone alarm over a
  wallet balance that moved overnight; the first spoken line is "AI
  farmed while I slept—", frozen on the green +$; the open loop it
  plants is "02:00 broke it."
- **Caption:** word-by-word captions, white bold text, dollar amounts
  and times highlighted in yellow (they are the numbers the eye must
  land on), placed at the bottom.
- **Retention:** a second-by-second beat map — 2–10s the agent's
  02:00 / 03:30 / 05:00 moves, one line each; 10–20s the one thing
  that went wrong; 20–28s the balance now; 28–30s "tomorrow?" loops
  back into the start, so the next Short answers it.
- **Tool chain:** Runway for the stills, ElevenLabs for the voice,
  CapCut for the captions and the cut — the same settings rerun
  tomorrow produce the same kind of Short.

## Run

```sh
python3 main.py /output
```

## License

MIT — see [LICENSE](LICENSE).
