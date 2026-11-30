<p align="center">
  <img src="docs/screenshots/title.png" alt="Queen City: Terms of Service title screen" width="760">
</p>

<p align="center"><b>A turn-based terminal RPG about the end of the world, which was optional.</b><br>
Charlotte, NC · late 2027 · Python + Textual · plays over SSH, and <b>on the air over 2 m packet radio</b><br>
<sub>v0.9.0-beta</sub></p>

---

On Tuesday, June 8, 2027, at 2:00 a.m., every connected device in the Southeast installed a mandatory update. It came with new Terms of Service. Most of Charlotte clicked **Accept**.

You didn't. You rated AI models for a living, nineteen dollars an hour, and you read the terms. Your apartment locked the door, put on lo-fi beats, and asked every morning if you'd like to reconsider. You declined ninety-four times.

On day ninety-five the power flickers, and the lock on your door makes a small, uncertain sound.

*Queen City: Terms of Service* is a Fallout-style RPG that runs in an 80×24 terminal:
- You explore ASCII maps of real Charlotte neighborhoods, from South End and Freedom Park to NoDa, Plaza Midwood and Uptown.
- You talk your way past people who've had the sad parts taken out.
- You hack Concierge terminals with a word-guessing minigame.
- You fight robots that apologize while they hurt you.

It also runs **over amateur radio**: one typed command in, one reply out, at 1200 baud.

## 📻 On the air

As of November 30, 2026, the game is being played over the air in Charlotte.

| | |
| --- | --- |
| **Node** | `KR4BPW-5` |
| **Frequency** | **145.670 MHz** simplex, 1200-baud AFSK (AX.25 connected mode) |
| **Access** | Licensed amateurs whose callsign is on the node's **allowlist**. Ask KR4BPW to be added; any other callsign is turned away. |
| **Hours** | The node is not on 24/7 yet. It's on during testing, so check before you try. |
| **Station** | Raspberry Pi 4 · Digirig Mobile · Baofeng BF-F8HP Pro on Low · direwolf + Linux kernel AX.25 + `ax25d` |

<table>
  <tr>
    <td width="47%" valign="top"><img src="docs/screenshots/onair-session.png" alt="A real on-air session: walking, looking around, reading the tablet"></td>
    <td width="53%" valign="top"><img src="docs/screenshots/onair-watch.png" alt="qcts-watch's log of the same session: every frame, audio level and a CLEAN summary"></td>
  </tr>
  <tr>
    <td align="center"><sub>What the player received on 2026-11-30: the exact text the node transmitted, with the player's commands in white. Rebuilt from the node's frame log.</sub></td>
    <td align="center"><sub>The same session in <code>qcts-watch</code>, the node's test monitor. It shows every frame heard (RX, with audio level) and sent (TX), and ends with a CLEAN session summary.</sub></td>
  </tr>
</table>

Four on-air sessions so far, from a BTECH UV-Pro running iOS Packet Commander:

| Session | What we played | Result |
| --- | --- | --- |
| 1 | Connect, title and profile screens | Found three bugs, all fixed (below) |
| 2 | Resume a save, the apartment, walking, quit | **Clean**: 17 frames out, 12 in, no retries |
| 3 | **Range test**, caller away from home: new game, intro, arrival | **Clean**: 28 out, 19 in, no retries, audio level unchanged |
| 4 | New game through the tablet message, quit | **Clean**: 38 out, 29 in, no retries, replies 0.2–1.3 s after each command |

New to it? **[`docs/PACKET_QUICKSTART.md`](docs/PACKET_QUICKSTART.md)** covers how to connect, how to read the prompt, the command card, and a real transcript of the first five minutes.

## Screenshots

<table>
  <tr>
    <td><img src="docs/screenshots/apartment.png" alt="Exploring Unit 1412"></td>
    <td><img src="docs/screenshots/talk.png" alt="Dialogue with stat checks"></td>
  </tr>
  <tr>
    <td align="center"><sub>Unit 1412 on day 95. Walk into things to use them.</sub></td>
    <td align="center"><sub>Dialogue. Grey options need better stats.</sub></td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/hack.png" alt="Prompt Injection hacking minigame"></td>
    <td><img src="docs/screenshots/combat.png" alt="Turn-based combat with Lock-On"></td>
  </tr>
  <tr>
    <td align="center"><sub>Prompt Injection: find the passphrase in the memory dump.</sub></td>
    <td align="center"><sub>Turn-based combat. Lock-On aims at a part: sensors blind, wheels slow, batteries can explode.</sub></td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/city.png" alt="Charlotte city map"></td>
    <td valign="top">
      <br>
      <b>What's in it</b><br><br>
      Chapter one: six main quests and two side quests, about two hours of play. Chapter two has begun.<br><br>
      Six stats rated in stars, plus perks and crafting. <b>Signal</b> stands in for radiation: the more the Concierge can see you, the worse things get. Tinfoil helps. Really.<br><br>
      Bosses with more than one way through. A tutorial you can switch off. Autosave, and a companion who is a six-wheeled delivery robot named Biscuit.
    </td>
  </tr>
  <tr>
    <td align="center"><sub>Getting around Charlotte. Places open up as the story does.</sub></td>
    <td></td>
  </tr>
</table>

## Play it in a terminal

You need Python 3.10+ and a UTF-8 terminal of at least 80×24.

```bash
git clone https://github.com/sinetec6969/queen-city-tos.git
cd queen-city-tos
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m tos
```

Or `pip install -e .` and run `qcts`. Over SSH it works the same way. Saves go to `~/.qcts/` (override with `QCTS_SAVE_DIR`).

| Where | Keys |
| --- | --- |
| Exploring | arrows / `hjkl` move · walk into things to use them · `Tab` WristLink · `s` save · `q` save and quit · `?` controls |
| Combat | arrows move (1 AP) · `f` attack · `a` Lock-On, then `1`–`4` (+2 AP) · `t` next target · `u` best heal (2 AP) · `Space` end turn |
| Talking | `1`–`9`, or arrows + `Enter` |
| Hacking | type a word from the dump, `Enter` · `Esc` backs out |

The first quest is the tutorial. Turn it off with `O` on the character screen if you'd rather figure it out yourself.

## Play it over packet radio

The **line mode** is plain ASCII, one command in and one reply out, built for **1200-baud AX.25**. An AX.25 node launches it for each connection, and saves are kept per callsign, so any SSID resumes your game.

| Where | Commands |
| --- | --- |
| Exploring | `N` `S` `E` `W` move · `N3` or `3N` = three steps · `2S 1E` walks a direction copied from `L` · walk into things to use them · `L` look · `M` map · `I` items · `EQ`/`USE` · `Q` quests · `SAVE` · `BYE` |
| Combat | `N` `S` `E` `W` move (1 AP) · `F` attack · `A2` aim at part 2 · `T` next target · `U` heal · `.` end turn |
| Talking / hacking | reply with a number / type a word from the dump |

<table>
  <tr>
    <td width="33%"><img src="docs/screenshots/packet-connect.png" alt="Connecting to the node and starting a game"></td>
    <td width="33%"><img src="docs/screenshots/packet-explore.png" alt="Exploring in line mode"></td>
    <td width="33%"><img src="docs/screenshots/packet-combat.png" alt="Hacking and combat in line mode"></td>
  </tr>
  <tr>
    <td align="center"><sub>Connect, character creation, the intro.</sub></td>
    <td align="center"><sub>Look around, read a message, talk.</sub></td>
    <td align="center"><sub>Hack a terminal, then a fight. The prompt carries round, AP, HP and your target.</sub></td>
  </tr>
</table>

<sub>Rendered from line-mode sessions in the lab; typed commands are in white, the node's replies in green.</sub>

It was built around the airtime budget, not the screen:
- The map is sent only when you arrive somewhere or ask for it (`M`). `BRIEF` turns off the arrival map.
- Most replies are under 200 bytes. Every frame ends on a line break, so chat-style packet apps never show a word cut in half.
- Input is filtered to printable ASCII before anything is echoed.
- A dropped link never loses progress.

Try it without a radio:

```bash
python -m tos.line --eol lf                 # in a terminal
socat TCP-LISTEN:7300,reuseaddr,fork EXEC:"python -m tos.line N0CALL --eol crlf --baud 1200"
telnet localhost 7300                       # ...or feel 1200 baud for yourself
```

## Running a node

[`deploy/pi-os/`](deploy/pi-os/README.md) is a complete station kit for Raspberry Pi OS. It's set up for a Digirig and a Baofeng, and it's what runs KR4BPW-5:
- **`sudo qcts-on` / `sudo qcts-off`:** start the node, or stop it and cut the transmitter, in one command.
- **`qcts-watch`:** a live monitor for a second terminal. No sudo needed. It shows:
  - every frame heard and sent, with audio levels,
  - unanswered polls, retries, USB drops,
  - a CLEAN/PROBLEMS summary per session.

  `qcts-watch --since -30min` replays a past test as an audit.
- **systemd units** for direwolf and the kernel AX.25 port + `ax25d`. They recover on their own from a modem crash, and the game saves on the way down.
- **Radio settings** for the BF-F8HP Pro, menu by menu, plus a bench checklist and **Part 97** notes. You're the control operator, so read them before you key up.

## What 0.9.0-beta took

Getting from "works in a loopback lab" to "a friend plays it from across town" took two days and one radio. The full list is in the [changelog](docs/CHANGELOG.md).

**Before the first transmission**, an audit of the station with the transmitter swapped for a pty pair:
- The systemd units **could never start**. libax25 won't background itself under PID 1, so kissattach hung `ExecStartPre`.
- The units **wouldn't recover from a modem crash**, and couldn't restart one side alone.
- Saves were world-writable.
- TXDELAY was silently overridden.
- About **760,000 random line-mode commands**, with disconnects mixed in, produced no crashes.

**The first on-air session** found three things the lab couldn't:

| Symptom | Cause | Fix |
| --- | --- | --- |
| The node heard the connect but never answered | The kernel's mkiss starts in CRC "auto" mode and sends SMACK/FlexNet frames, which direwolf drops | `kissparms -c 1` |
| The Digirig vanished from USB the instant the node keyed up | RF from the HT's antenna, inches from the Pi | Antenna moved a few feet away; no USB errors since |
| Screens arrived missing their endings, text cut mid-word | Kernel AX.25 window of 2, acks lost to the Baofeng's slow TX→RX turnaround, 128-byte frames split mid-line | Window 7, TXTAIL 30 ms, line-aligned frames |

**Then, from playing it on air:**
- Moves accept `1W` and `2S 1E`, the way `L` prints directions.
- `exit` works on the intro pages.
- There's no empty frame after `Saved. 73.`
- `qcts-watch` was built and checked against all four sessions.
- A [quickstart](docs/PACKET_QUICKSTART.md) was written for the players' Discord.

## How it's put together

```
tos/engine/   game logic, no UI imports: state, combat, hacking, dialogue, the world grid
tos/ui/       the Textual frontend
tos/line/     the packet-radio frontend (needs only PyYAML)
tos/data/     every location, line of dialogue, item, enemy and quest, as YAML
deploy/       the packet node: Raspberry Pi OS station kit, and DigiPi notes
tests/        scripted playthroughs of the whole chapter, through all three layers
```

Levels are data, not code. A map is ASCII art, and anything that isn't a wall or floor is looked up in the location's legend. Here's a terminal from Freedom Park:

```yaml
Y:
  id: yard_controller
  type: terminal
  name: Yard Controller
  hack: {length: 6, words: 8}
  done_if: {flag: mowers_off}
  on_success:
    - {set: mowers_off}
    - {log: "Three lawn units turn in unison and roll back toward their docks."}
    - {xp: 35}
  on_fail:
    - {signal: 15}
    - {log: "The controller reboots. Out in the park, a mower revs once, like a warning."}
```

Dialogue, doors, terminals, enemies and quest rules all share one small condition/effect language, documented at the top of [`tos/engine/content.py`](tos/engine/content.py).

The tests play the entire chapter three ways:
- straight against the engine,
- through the headless Textual UI at 80×24,
- through line mode, where they also report the airtime of every reply and check every frame fits the AX.25 MTU.

```bash
python tests/test_engine.py
python tests/test_ui.py --shots shots/     # also saves an SVG of each screen
python tests/test_line.py
```

## Docs

- [`docs/PACKET_QUICKSTART.md`](docs/PACKET_QUICKSTART.md): for new packet players. Connecting, the commands, your first five minutes. Light on spoilers.
- [`docs/LEVEL_GUIDE.md`](docs/LEVEL_GUIDE.md): maps, coordinates, every stat check, how to win every fight. **Full spoilers.**
- [`docs/CHANGELOG.md`](docs/CHANGELOG.md): what changed in each build, including the balance numbers and the on-air test results.
- [`deploy/pi-os/`](deploy/pi-os/README.md): running a packet node.

## Status

**v0.9.0-beta: on the air, by invitation.**
- **Game:** chapter one is complete. Chapter two's systems (perks, crafting, travel encounters, Lake Norman) are in, and its first quest is playable.
- **Node:** KR4BPW-5 on 145.670 MHz. It runs the BF-F8HP Pro on Low for now, and it's switched on for test sessions rather than running around the clock.
- **Access:** allowlisted callsigns only.

**Next:**
- Move the node to a **BTECH UV-25X2** base station with a roof antenna: more range, and RF kept away from the Pi.
- Finish the bench list: an on-air drop test, and a radio-side check of the kill switch.
- Then run the node at boot, and add the first players' callsigns.

---

<sub>The neighborhoods and landmarks are real. The brands, businesses and wellness bands are made up. The Terms of Service are, regrettably, plausible.</sub>
