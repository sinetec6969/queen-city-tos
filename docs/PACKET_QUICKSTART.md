# Packet Quickstart: your first five minutes

**Queen City: Terms of Service** is a turn-based text RPG set in Charlotte, 2027. Every device in the Southeast made you accept new Terms of Service, and you didn't. You play it over **2 m packet radio**: type one command, get one reply. A command takes about 3 seconds there and back at 1200 baud, so it feels like an old BBS. This page shows you the controls before you key up.

## Before you connect

- **You need your own amateur license.** Your callsign also has to be on the node's **allow list**. Ask the sysop (KR4BPW) to add it; any other callsign is turned away.
- **Node:** `KR4BPW-5`, 1200-baud AFSK, on **145.670 MHz** (simplex). The node isn't on 24/7 yet, so check with the sysop before you try.
- Connect from any packet terminal or TNC app, for example `C KR4BPW-5`. It's been tested with a BTECH UV-Pro running iOS Packet Commander.
- If your app has a TX delay or response delay setting, about 300–500 ms works well.
- Your save belongs to your callsign, so any SSID picks up where you left off.
- `BYE` (or `EXIT`) saves and disconnects. Ten minutes without input also saves and drops you.
- At most 3 players can be on at once.

## Reading the screen

The line ending in `>` is the **prompt**. It tells you what the game is waiting for:

| Prompt | Meaning |
| --- | --- |
| `HP32/32 SIG0>` | Exploring. Your health, then **Signal**: how visible you are to the Concierge. Keep it low. |
| `1-3>` | Someone is talking to you. Reply with a number. |
| `word (3 left)>` | Hacking. Type a word from the memory dump. |
| `R1 AP6/6 HP32/32 \| ...>` | Combat. Round, action points and HP, then your target's HP, direction, hit chance and the AP cost of an attack. |

**Map symbols:** `@` you · `#` wall · `$` something to search · `o` object to look at · `N` person · `T` terminal · `+` locked door · `/` `>` exits · letters like `c` are robots. `L` lists everything near you and which way it is, e.g. `Closet $ 1N 4E`.

## Cheat sheet (the game's `?` card)

```
EXPLORING
  N S E W  move (N3 = 3 steps)   walk into things to use them
  L look around   M map   I items   USE n / EQ n   ST status
  Q quests   NOTES data   PERKS / PERK n   SAVE   BYE   BRIEF
  CRAFT / CRAFT n at a workbench
COMBAT
  N S E W move (1 AP)   F attack   A aim (A2 = part 2)
  T next target   U heal (2 AP)   . end turn
TALKING  reply with a number
HACKING  type a word from the dump   D dump   X back out
CITY     number = travel   X n = about it
```

Commands aren't case-sensitive. The tutorial ("New Resident Orientation") walks you through 13 short steps, one at a time.

## Your first five minutes

This is real output from the game. You type the text after each `>`.

**1. Start a game.** `N` starts a new game. You get 15 stars to spread over six stats; type `OK` to keep the defaults. `X` skips the intro.

```
QUEEN CITY: TERMS OF SERVICE
A turn-based RPG about the end of the world, which was optional.
Charlotte, NC - late 2027

N new game   Q quit
>N
RATING PROFILE - DEZ HARLAN (15 stars, 1-5 each)
 Brawn 3  Melee damage.
 Grit  3  Max HP. Shrugging things off.
 Aim   3  Ranged hit chance.
 Wits  2  Hacking attempts and XP gain.
 Charm 2  Dialogue options and prices.
 Luck  2  Crits, and which way surprises break.
Tutorial: ON. Type 6 numbers in that order (e.g. 3 3 3 2 2 2), O = tutorial on/off, OK = start.
>OK
[...intro, 4 pages...]
Enter=next X=skip>X
```

**2. You wake up in your apartment.** The map appears when you arrive somewhere. You're the `@`.

```
== SOUTH END - The Lumen, Unit 1412 ==
########################
#o....$#$....$#o.......#
#.@....#......#........#
#..o...#......#........#
#o.....#......#........#
###.#######.#######.####
#......................#
#.o..................c.#
#......................#
#o.........N........T..#
###################+####
NEW QUEST: Terms and Conditions
Day 95. The brownout knocked out the door console. Find a way out of Unit
1412.
[...]
ORIENTATION 1: Type N, S, E or W to walk one tile (N3 walks three). Take a few
steps. M shows the map.
```

**3. Look around with `L`.** It's cheaper on airtime than the map.

```
HP32/32 SIG0>L
Bed o 1N 1W
Tablet o 1S 1E
Rating Rig o 2S 1W
Closet $ 1N 4E
Couch o 5S
Fridge $ 1N 6E
Window o 7S 1W
LUMEN HOME panel N 7S 9E
(+5 more; M for map)
```

**4. Walk, and use things by walking into them.** The game tells you what's next to you.

```
HP32/32 SIG0>E
Beside you: Tablet 1S
HP32/32 SIG0>W
HP32/32 SIG0>W
+ ORIENTATION: Walking
ORIENTATION 2: You use things by walking into them. L lists what's around you
and which way. Bump into your bed or your rating rig.
HP32/32 SIG0>N
Your bed. Ninety-four nights of lo-fi beats from a ceiling speaker you
couldn't turn off. You know every track. You hate every track.
+ ORIENTATION: Using things
```

**5. Search things marked `$`.** `N2` walks two tiles and `E3` walks three. You can also copy a direction straight from `L`: `1N 4E` walks both legs. Walking into the closet searches it.

```
HP32/32 SIG1>N2
Beside you: Bed 1W
HP32/32 SIG1>E3
Beside you: Closet 1E
HP32/32 SIG2>E
Behind ninety-four days of laundry: Teo's tire iron. He bought it to learn to
change a flat. He never learned.
Received: Tire Iron
```

**6. Check your items and equip a weapon.** You can use an item's name or its number from `I`.

```
HP32/32 SIG2>I
1 Tire Iron x1
Wielding Fists. USE n, EQ n, I n = details.
HP32/32 SIG2>EQ TIRE
Equipped Tire Iron.
+ ORIENTATION: Equipping
```

**7. `Q` shows your objectives and the current tutorial step.**

```
HP32/32 SIG2>Q
ORIENTATION 7/13: Stock up for later. Search the kitchen fridge and the junk
drawer ($ on the map).
* Pending Onboarding: Teo's last message says they moved him Uptown for
"onboarding." Find him.
* Terms and Conditions: Day 95. The brownout knocked out the door console.
Find a way out of Unit 1412.
```

From here, the LUMEN HOME panel, a locked front door and a cleaning robot are waiting for you. Type `?` any time to see the commands.

## Airtime manners

Everyone on the channel shares the same 1200 baud.

- Use `L` instead of `M`. The map is about 300 bytes and `L` is a fraction of that.
- `BRIEF` stops the map from printing every time you enter a new area. `VERBOSE` turns it back on.
- Use `N3`-style moves instead of three separate `N` commands. A multi-tile move stops early if something happens.
- First-time tips and hack dumps are the longest replies (up to about 8 seconds), so give them time to finish.
