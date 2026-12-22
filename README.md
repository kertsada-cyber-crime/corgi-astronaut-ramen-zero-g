# corgi-astronaut-ramen-zero-g

[![make.fun · u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8.svg)](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)
[![rank](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/kertsada-cyber-crime/corgi-astronaut-ramen-zero-g/rank.svg)](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)
[![reward](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/kertsada-cyber-crime/corgi-astronaut-ramen-zero-g/reward.svg)](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)

"Slurp in Orbit" — a cheerful corgi in a tiny white spacesuit floats in zero
gravity inside a space station, slurping one long noodle from a cup of instant
ramen with chopsticks while a big round window shows Earth, blue-green and
cloudy. One chopstick has floated loose, a noodle sticks to the helmet glass,
and broth drops and spring-onion bits drift around. A small speech bubble says
"SLURP!".

The picture is drawn procedurally from scratch with Python + PIL
(`draw.py`): flat illustration, cel shading, thick outlines, fully
deterministic — no randomness, no time. `main.py` (stdlib-only) copies the
rendered `entry.png` to the output directory.

## Run

```bash
python3 draw.py   # renders entry.png (1024x1024, < 1 MiB)
python3 main.py   # copies entry.png to /output/entry.png
```

Set `MAKEFUN_OUTPUT_DIR` to change the output directory.
