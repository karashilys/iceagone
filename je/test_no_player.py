# /// script
# dependencies = []
# ///
"""プレイヤーなしで確認できる項目を RCON で検証する。

使い方: サーバー起動後に python je/test_no_player.py
実行すると x=0 と x=100 付近のステージを作り直す。
"""

from __future__ import annotations

import math
import time

from rcon import run_command

GROUND = -60
Y = GROUND + 15  # 基準点の高さ
failures: list[str] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    """結果を表示し、失敗を記録する。

    Args:
        name: 確認項目名。
        ok: 成功したかどうか。
        detail: 失敗時に表示する補足。
    """
    print("OK  " if ok else "NG  ", name, "" if ok else detail)
    if not ok:
        failures.append(name)


def is_block(x: int, y: int, z: int, block: str) -> bool:
    """指定座標のブロックが一致するかを返す。

    Args:
        x: X座標。
        y: Y座標。
        z: Z座標。
        block: ブロックID。

    Returns:
        一致すれば True。
    """
    return "passed" in run_command(f"execute if block {x} {y} {z} minecraft:{block}")


def state() -> str:
    """ゲーム状態のスコアの応答文字列を返す。

    Returns:
        `#state iceagone` の取得結果。
    """
    return run_command("scoreboard players get #state iceagone")


def origin() -> str:
    """基準点マーカーの座標の応答文字列を返す。

    Returns:
        座標の取得結果。
    """
    return run_command("data get entity @e[type=minecraft:marker,tag=iceagone_origin,limit=1] Pos")


def build_at(x: int) -> None:
    """地面の (x, 0) で build を実行する。

    Args:
        x: 実行位置のX座標。
    """
    run_command(f"execute positioned {x} {GROUND} 0 run function iceagone:build")
    time.sleep(1)


def reset() -> None:
    """前回のステージとマーカーを消し、テスト範囲を読み込む。"""
    run_command("function iceagone:stop")
    run_command("kill @e[type=minecraft:marker]")
    for x in (0, 100):
        run_command(f"forceload add {x - 16} -16 {x + 16} 16")
    time.sleep(3)
    for x in (0, 100):
        for low in range(Y - 1, Y + 26, 9):
            run_command(f"fill {x - 15} {low} -15 {x + 15} {min(low + 8, Y + 25)} 15 minecraft:air")


def wall_block(dx: int, dz: int, dy: int) -> str:
    """高さ 0 と 2 で期待するブロックIDを返す。

    Args:
        dx: 基準点からのX方向の距離。
        dz: 基準点からのZ方向の距離。
        dy: 基準点からの高さ（0 または 2）。

    Returns:
        ブロックID。
    """
    d = math.hypot(dx, dz)
    if d > 14.5:
        return "air"
    if d > 13:
        return "glass" if dy == 0 else "barrier"
    return "lava" if dy == 0 else "air"


def is_ice(i: int, k: int) -> bool:
    """氷のマス (i, k) かどうかを返す。

    Args:
        i: X方向のマス番号（0〜19）。
        k: Z方向のマス番号（0〜19）。

    Returns:
        氷を置くマスなら True。
    """
    return math.hypot(i - 9.5, k - 9.5) <= 10 and i % 4 >= 2 and k % 4 >= 2


def main() -> int:
    """全項目を確認する。

    Returns:
        失敗があれば 1、なければ 0。
    """
    reset()
    build_at(0)
    check("build: 基準点ができる", f"{float(Y)}d" in origin(), origin())
    spots = run_command("execute if entity @e[type=minecraft:marker,tag=iceagone_spot]")
    check("build: 開始位置が17か所", spots.endswith("17"), spots)

    for dy in (0, 2):
        bad = [(dx, dz) for dx in range(-15, 16) for dz in range(-15, 16)
               if not is_block(dx, Y + dy, dz, wall_block(dx, dz, dy))]
        check(f"build: 高さ+{dy}の全ブロック", not bad, f"{len(bad)}個不一致 {bad[:5]}")
    for h in (6, 11, 16):
        bad = [(i, k) for i in range(20) for k in range(20)
               if not is_block(i - 10, Y + h, k - 10,
                               "brittle_ice" if is_ice(i, k) else wall_block(i - 10, k - 10, 2))]
        check(f"build: 高さ+{h}の氷の配置", not bad, f"{len(bad)}個不一致 {bad[:5]}")
    check("build: バリアは+21まで", is_block(14, Y + 21, 0, "barrier") and is_block(14, Y + 22, 0, "air"))
    check("build: 待機場所の床", is_block(0, Y + 22, 0, "glass"))

    run_command(f"setblock 0 {Y + 16} 0 minecraft:air")
    run_command("function iceagone:start")
    check("start: カウントダウン状態になる", "has 1 " in state(), state())
    check("start: 氷が置き直される", is_block(0, Y + 16, 0, "brittle_ice"))
    for rule, value in (("fall_damage", "false"), ("pvp", "false"), ("keep_inventory", "true"),
                        ("immediate_respawn", "true"), ("mob_griefing", "true")):
        reply = run_command(f"gamerule minecraft:{rule}")
        check(f"start: gamerule {rule}={value}", reply.endswith(value), reply)
    before = origin()
    build_at(100)
    check("build: カウントダウン中は拒否", origin() == before, origin())
    time.sleep(6)
    check("start: 参加者0人なら終了する", "has 0 " in state(), state())

    run_command("function iceagone:start")
    run_command("function iceagone:stop")
    time.sleep(6)
    check("stop: カウントダウンが止まる", "has 0 " in state(), state())

    build_at(0)
    check("build: 空きがないと拒否し基準点を保つ", origin() == before, origin())

    build_at(100)
    check("建て直し: 基準点が移る", "[100.5d" in origin(), origin())
    count = run_command("execute if entity @e[type=minecraft:marker,tag=iceagone_origin]")
    check("建て直し: 基準点は1つ", count.endswith("1"), count)
    spots = run_command("execute if entity @e[type=minecraft:marker,tag=iceagone_spot]")
    check("建て直し: 開始位置は17か所のまま", spots.endswith("17"), spots)
    old = run_command("forceload query 0 0")
    check("建て直し: 古いforceloadを解除", "not marked" in old, old)
    run_command("forceload add -16 -16 16 16")
    time.sleep(3)
    check("建て直し: 古いステージは残る", is_block(14, Y, 0, "glass"))

    print(f"失敗 {len(failures)} 件")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
