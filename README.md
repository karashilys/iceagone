# アイスアゴーン

![thumbnail](docs/image/thumbnail.png)

[![Release](https://img.shields.io/github/v/release/karashilys/iceagone)](https://github.com/karashilys/iceagone/releases/latest)
![Minecraft](https://img.shields.io/badge/Minecraft%20Java-26.4.1-blue)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

脆い氷の上で、落ちずに最後まで生き残ったら勝ち  
立ち止まってはいけない  

## 導入

**Minecraft Java版 26.4.1**（`pack_format` 129）向けデータパック  

1. [Releases](../../releases) から最新の `iceagone-<タグ>.zip` をダウンロード
2. zipのまま、ワールドの `datapacks` フォルダに置く
3. ワールドを開くか、`/reload` を実行

コマンドの実行にはOP権限（シングルプレイならチートの許可）が必要です

## 遊び方

1. 開けた場所に立って `/function iceagone:build`（15ブロック上にステージができます）
2. `/function iceagone:start`
3. 5秒のカウントダウンのあと、氷の上からスタート
4. 最後まで残った人が優勝

| コマンド | 内容 |
|---|---|
| `/function iceagone:build` | ステージを建てる |
| `/function iceagone:start` | ゲームを始める。割れた氷は元に戻る |
| `/function iceagone:stop` | ゲームを中止して、全員を待機場所へ戻す |

### 細かい決まり

- 落下ダメージとPvPはありません。
- 脱落した人は観戦者になります。終了の3秒後に、全員が待機場所へ戻ります。
- 1人でも遊べます（落ちるまで）。
- 開始位置は17か所です。18人以上では同じ位置に複数人が入ります。対応は40人までです。

### 注意

- `start` はゲームルール（落下ダメージ、PvP、mobGriefing、持ち物保持、即時リスポーン）を変更し、終了後も戻りません。

詳しい仕様は [docs/仕様書.md](docs/仕様書.md) を参照してください。

## 開発

テストサーバーの起動と自動テストには、Java 25 と Python 3.9 以上が必要です。

### 準備

1. [minecraft.net](https://www.minecraft.net/ja-jp/download/server) からサーバーのjar（26.4.1）をダウンロードし、`je/minecraft_server.26.4.1.jar` として置く
2. [Minecraft EULA](https://aka.ms/MinecraftEULA) に同意する場合は、`eula=true` と書いた `je/eula.txt` を作る

### テストサーバー

```
python je/start_server.py
```

`je/run/` でサーバーが起動します（接続先は `localhost`、このPCからのみ）。起動のたびに `iceagone_je` がコピーされます。

```
python je/rcon.py "list"   # コマンドを送る
python je/rcon.py stop     # サーバーを止める
```

### テスト

サーバーを起動した状態で実行します。

```
python je/test_no_player.py
```

ステージの形、開始時の設定、建て直しなど、プレイヤーなしで確認できる項目を検証します。ステージを作り直すので、接続者がいないときに実行してください。

### リリース

`v` で始まるタグ（例: `v1.0.0`）を push すると、GitHub Actions が `iceagone_je` の中身を `iceagone-v1.0.0.zip` にまとめ、Release に添付します。

## ライセンス

[MIT License](LICENSE)
