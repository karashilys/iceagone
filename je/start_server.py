# /// script
# dependencies = []
# ///
"""動作確認用の Java 版サーバーを je/run/ に用意して起動する。

使い方: python je/start_server.py
データパックは起動のたびに iceagone_je/ からコピーし直す。
"""

from __future__ import annotations

import secrets
import shutil
import subprocess
from pathlib import Path

JE_DIR = Path(__file__).resolve().parent
RUN_DIR = JE_DIR / "run"
PACK_SRC = JE_DIR.parent / "iceagone_je"
PACK_DST = RUN_DIR / "world" / "datapacks" / "iceagone_je"


def write_properties(path: Path) -> None:
    """server.properties がなければ、テスト用の設定で作成する。

    Args:
        path: 作成する server.properties のパス。
    """
    if path.exists():
        return
    props = {
        "server-ip": "127.0.0.1",
        "server-port": "25565",
        "white-list": "false",
        "enable-rcon": "true",
        "rcon.port": "25575",
        "rcon.password": secrets.token_urlsafe(24),
        "level-type": "minecraft\\:flat",
        "gamemode": "creative",
        "difficulty": "peaceful",
        "spawn-protection": "0",
        "pause-when-empty-seconds": "-1",
    }
    path.write_text("".join(f"{k}={v}\n" for k, v in props.items()), encoding="utf-8")


def main() -> int:
    """サーバーの準備をして起動し、終了まで待つ。

    Returns:
        サーバープロセスの終了コード。
    """
    jar = next(JE_DIR.glob("minecraft_server*.jar"))
    RUN_DIR.mkdir(exist_ok=True)
    shutil.copy2(JE_DIR / "eula.txt", RUN_DIR / "eula.txt")
    write_properties(RUN_DIR / "server.properties")
    shutil.copytree(PACK_SRC, PACK_DST, dirs_exist_ok=True)
    return subprocess.run(["java", "-Xmx2G", "-jar", str(jar), "nogui"], cwd=RUN_DIR).returncode


if __name__ == "__main__":
    raise SystemExit(main())
