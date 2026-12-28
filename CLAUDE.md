# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

アイスアゴーン (command namespace `iceagone`): a Minecraft Java Edition minigame where players stand on brittle ice over lava and the last one left wins. It is a functions-only datapack in `iceagone_je/` (`pack_format` 129). Player-facing text and code comments are in Japanese. A Bedrock version was discontinued; do not maintain it.

The spec is `docs/仕様書.md`.

Pushing a `v*` tag runs `.github/workflows/release.yml`, which zips the contents of `iceagone_je/` (with `pack.mcmeta` at the zip root) into `iceagone-<tag>.zip` and attaches it to a GitHub Release. It runs no tests. Actions are pinned to commit SHAs; Dependabot updates them monthly.

There is no build step or linter. Changes are checked on a local server (jar, `eula.txt` and `rcon.py` are in `je/`; the server runs in `je/run/`).

- `python je/start_server.py`: start the server (copies the datapack on each start; `rcon.py stop` shuts it down)
- `python je/rcon.py "<command>"`: send one command
- `python je/test_no_player.py`: tests that need no player. It rebuilds the stages near x=0 and x=100 and moves players, so check `rcon.py list` first

After editing the datapack, copy `iceagone_je/` to `je/run/world/datapacks/` and `reload`, or restart the server. The targeted version is recent, so check current documentation before "correcting" an unfamiliar block ID or gamerule name.

In-game commands: `/function iceagone:build`, `iceagone:start`, `iceagone:stop`.

## Stage geometry

All positions are relative to an origin at lava height, 15 blocks above the builder: stone floor at y-1, lava disc of radius 13, glass wall out to radius 14.5 with barrier blocks above it from y+2 to y+21, ice layers at y+6, +11 and +16, glass waiting deck at y+22.

Ice forms 2x2 islands: cells `i, k` in 0..19 (offset `i - 10`) where `i % 4 >= 2`, `k % 4 >= 2` and the distance from (9.5, 9.5) is at most 10. Spawn points are the islands on the top layer with all four cells present.

This is expanded into literal coordinates:

- `blocks.mcfunction`: floor, wall, barrier, lava, deck and the `iceagone_spot` spawn markers
- `ice.mcfunction`: each layer is set to air and then to ice, which resets cracks
- `check.mcfunction`: the box and forceload bounds. The empty-space test counts air by filling it with `structure_void` and compares against 25947, the volume of the 31x27x31 box

No generator script is in the repository, so a geometry change means updating all of these, and `je/test_no_player.py`, consistently.

## Game state

The origin is the `iceagone_origin` marker. `#state iceagone` is 0 (idle), 1 (countdown) or 2 (playing), and `tick.mcfunction` drives `game.mcfunction` while it is non-zero. Players are tracked by the `iceagone_alive` tag, with `deathCount` and `leave_game` objectives for elimination; `#start iceagone` holds the starting player count so that a solo game does not end immediately.

`win` and `draw` schedule `lobby` (everyone to adventure mode on the deck) 3 seconds later; `stop` calls it directly. The countdown steps and `lobby` are `schedule`d functions that `start` and `stop` must clear. `go.mcfunction` repeats the `iceagone:place` line once per player slot to put each player on a random spot.

## 開発ルール

- 先にドキュメントを直す。次にコードを編集する
- 既に作成済みのワールドに対する更新は考慮しなくてよい
