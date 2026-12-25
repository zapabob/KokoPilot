<div align="center">

<img src="assets/kokopilot-banner.svg" alt="KokoPilot — Gaze, Voice, Recursive VLM & Memory Desktop Pilot" width="920">

<br>

<a href="../../releases"><img alt="release: v0.2.0" src="https://img.shields.io/badge/release-v0.2.0-f5d758?style=for-the-badge&labelColor=131629"></a>
<a href="licenses/THIRD_PARTY_NOTICES.md"><img alt="license: non-commercial" src="https://img.shields.io/badge/license-non--commercial-f472b6?style=for-the-badge&labelColor=131629"></a>
<img alt="Windows: 10 / 11" src="https://img.shields.io/badge/Windows-10_%2F_11-38bdf8?style=for-the-badge&labelColor=131629">
<img alt="Python: 3.11" src="https://img.shields.io/badge/Python-3.11-c084fc?style=for-the-badge&labelColor=131629&logo=python&logoColor=e9d5ff">
<img alt="100% Local" src="https://img.shields.io/badge/100%25_Local-No_Cloud-34d399?style=for-the-badge&labelColor=131629">

<br><br>

[**Releases**](../../releases) · [**Meet KokoPilot**](#-meet-kokopilot--猫耳はくあ) · [**Architecture**](#-local-architecture) · [**Voice / Mouse / Keyboard**](#-voice-mouse--keyboard) · [**Julietta VLM & hakua-memory**](#-julietta-recursive-vlm--hakua-memory) · [**Get Started**](#-get-started) · [**License**](#-license--attributions)

</div>

<p align="center"><img src="assets/kokopilot-divider.svg" alt="" width="880"></p>

## ✨ Meet KokoPilot & 猫耳はくあ

<div align="center">
  <img src="assets/hakua-cat-ears.jpg" alt="猫耳はくあ — KokoPilot Desktop Mascot Showcase" width="820">
  <br>
  <sub><b>猫耳はくあ (Cat-ear Hakua)</b> — 「見て、声かけて、ひと押し。ぜんぶローカルで覚えて賢くなるデスクトップ・コパイロットだよ！」</sub>
</div>

<br>

**KokoPilot** は [raspy135/TabunKoko](https://github.com/raspy135/TabunKoko) の視線クリックヒントを基盤に、**ボタン＆トグルスイッチ優先検出**・**ローカル CPU 音声合成 (`irodori-CPU-windows`)**・**Haas-ja ライブ音声ボタン操作**・**Julietta 再帰学習型小型 VLM**・**`hakua-memory` エビングハウス記憶定着＆矛盾検出** をひとつに統合した、完全ローカル動作の Windows 10 / 11 デスクトップ・コパイロットです。

| 👁 1. 見る (Look) | 🎙 2. 押す or 話す (Trigger) | ⚡ 3. クリック・入力・学習 (Act & Learn) |
|:---:|:---:|:---:|
| 押したいボタンやトグルスイッチを<br>普通の Web カメラで見るだけ | <kbd>Right Alt</kbd> でヒント表示<br>または **ボタン名・コマンドを話す** | 1 キーまたは声で即クリック＆入力<br>**Julietta VLM + hakua-memory** が記憶を定着 |

<p align="center"><img src="assets/kokopilot-divider.svg" alt="" width="880"></p>

## 🏛 Local Architecture

<div align="center">
  <img src="assets/kokopilot-arch.svg" alt="KokoPilot 4-Stage Local Pipeline" width="920">
</div>

- **完全オンデバイス**: カメラ映像・マイク音声・画面クロップ・記憶データベースはすべて PC 内で完結し、クラウドへ送信しません。
- **オプショナル設計**: `irodori-cpu`・外部 `speech.cpp`・`Julietta`・`hakua-memory` はすべて任意コンポーネントです。未導入環境でも視線クリックヒント本体はそのまま動作します。

<p align="center"><img src="assets/kokopilot-divider.svg" alt="" width="880"></p>

## 🎙 Voice, Mouse & Keyboard

[`voice_bridge.py`](voice_bridge.py) と [`gaze_click.py`](gaze_click.py) により、視線ヒント・音声・マウス・キーボードをシームレスに組み合わせられます。

- **ボタン＆トグルスイッチ優先**: UI Automation の `Button` / `CheckBox` / `ToggleSwitch` (`IsTogglePatternAvailable`) / `RadioButton` / `SplitButton` / `ComboBox` / `TabItem` / `MenuItem` を最優先し、テキスト行や OpenCV ノイズ枠への散らばりを抑えます。
- **CPU TTS 音声フィードバック**: [`zapabob/irodori-CPU-windows`](https://github.com/zapabob/irodori-CPU-windows) (`irodori-cpu-worker.exe --low-memory --precision int8`) を常駐ワーカー＋WAV メモリキャッシュ＋非同期 `winsound` で高速再生。
- **Haas-ja ライブ STT ボタン操作**: Win32 `winmm.dll` の適応ノイズ床 VAD で発話を切り出し、**`irodori-cpu-say.exe listen`**（Haas-ja v1.5）で文字起こし。`nyosegawa/speech.cpp` は外部オラクル（`$IRODORI_SPEECH_EXE`）として参照するのみでリポジトリには同梱しません。

### 音声コマンド一覧（日本語 / English）

| 操作カテゴリ | 発話例 |
|---|---|
| **表示ボタンを直接クリック** | `保存を押して` / `設定` / `キャリブレーション` / `Click Settings` |
| **視線クリックヒント表示・再スキャン** | `ここ` / `多分ここ` / `ヒント` / `click` |
| **ヒント選択** | `A` / `エー` / `1番` / `決定` / 表示されたボタン名 |
| **マウス操作（視線／カーソル位置）** | `右クリック` / `ダブルクリック` / `下にスクロール` / `上にスクロール` |
| **キーボード・ショートカット** | `コピー` / `貼り付け` / `元に戻す` / `全選択` / `エンター` / `タブ` / `バックスペース` / `次のタブ` / `前のタブ` / `タブを閉じる` |
| **日本語／Unicode テキスト入力** | `こんにちはと入力` / `テストって打って` |
| **ウィンドウ・入力欄・ジェスチャー** | `次のウィンドウ` / `前` / `入力欄` / `ジェスチャー` / `キャンセル` |
| **VLM 実行・記憶定着** | `おまかせ`（Julietta VLM 推論実行） / `記憶定着`（`hakua-memory` 睡眠サイクル） |

### オラクル検証 CLI

`irodori-cpu` の CPU TTS 出力を外部 `speech.cpp` オラクルと比較し、`irodori-cpu-say listen` (`Haas-ja v1.5`) でラウンドトリップ一致を検証できます：

```powershell
python voice_bridge.py --oracle-check "保存を押しました"
```

<p align="center"><img src="assets/kokopilot-divider.svg" alt="" width="880"></p>

## 🧠 Julietta Recursive VLM & `hakua-memory`

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🔁 Julietta 再帰学習型小型 VLM</h3>
      <p><a href="https://github.com/zapabob/Julietta"><code>zapabob/Julietta</code></a> (<code>pip install julietta</code>) 上に実装した <b>295K パラメータ</b>の超軽量 VLA モデル (<a href="julietta_vlm.py"><code>julietta_vlm.py</code></a>)。</p>
      <ul>
        <li>視線周辺の <code>48×48</code> パッチ＋UTF-8 意図バイト列を <b>3 ステップ重み共有再帰 Transformer</b> で推論（RTX 3080 CUDA で <b>7.5 ms</b>）</li>
        <li>アクション種別・正規化座標 <code>(dx, dy)</code>・キー／ショートカットを同時出力</li>
        <li><code>DesktopInputExecutor</code> (Win32 <code>SendInput</code>) でマウス＆Unicode キーボード操作を実行</li>
        <li>日々の操作からオンライン再帰学習し <code>julietta_vlm.npz</code> へ自動保存</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>🌙 hakua-memory 記憶定着＆矛盾検出</h3>
      <p><a href="https://github.com/zapabob/hakua-memory"><code>zapabob/hakua-memory</code></a> (<code>pip install hakua-memory</code>) によるエビングハウス記憶層 (<a href="vlm_memory.py"><code>vlm_memory.py</code></a>)。</p>
      <ul>
        <li>SQLite エビングハウス記憶＋セマンティックグラフ (<code>CompositeMemory</code>) に操作履歴を永続化</li>
        <li>20 操作ごと・終了時・<code>記憶定着</code> 発話時に <code>sleep()</code> で忘却曲線リハーサル＆定着</li>
        <li><b>3 種の矛盾検出</b>：<code>action_conflict</code> / <code>key_conflict</code> / <code>spatial_conflict</code></li>
        <li>単発の誤操作は学習重みを抑制 (<code>downweight</code>)、反復された新しい習慣は上書き更新 (<code>supersede</code>)</li>
      </ul>
    </td>
  </tr>
</table>

<p align="center"><img src="assets/kokopilot-divider.svg" alt="" width="880"></p>

## 🚀 Get Started

64-bit Windows 10 / 11・Python 3.11・Web カメラがあればすぐ始められます。

1. ベースモデル（`unigaze_b16_joint_fp16.onnx`, `aether-v6-nano.onnx`）を `models/` に配置します。
2. **`Start.cmd`**（または **`TabunKoko.vbs`**）を実行します（初回起動時に `.venv` と依存パッケージを自動セットアップ）。
3. メインウィンドウの **Calibrate** を押し、画面の点を約 55 秒追ってキャリブレーションします。
4. 任意の音声・VLM・記憶機能を有効にする場合：
   ```powershell
   pip install julietta hakua-memory
   ```
   - `irodori-cpu-worker.exe` / `irodori-cpu-say.exe` を `bin/irodori/` に配置
   - 外部 `speech.exe` のパスを環境変数 `IRODORI_SPEECH_EXE` に設定
   - `Irodori-TTS-1.3B-PDD-4step-v5-Q8_0.gguf` と `Haas-629M-ja-v1.5-Q4_K.gguf` を各自取得

### テスト＆ポータブルビルド

```powershell
.venv\Scripts\python.exe -m unittest discover -v
.venv\Scripts\python.exe build_portable.py --zip
```

<details>
<summary><b>✋ ボーナス：ハンドジェスチャー機能</b></summary>

<br>

メインウィンドウ右上のボタンまたは <kbd>F8</kbd> でハンドジェスチャーを ON/OFF できます（<kbd>F9</kbd> で一時停止）。
- **ウィンドウ切替**: 手を開いて左右スワイプ（Alt+Tab 順／空間配置順）
- **テキスト欄ジャンプ**: 人差し指＋中指の 2 本立て（0.36 秒）で編集欄にフォーカス
- **視線ポインター**: 反対の手を開いて 0.3 秒静止 → 視線先へカーソル移動、親指＋人差し指ピンチでクリック

</details>

<p align="center"><img src="assets/kokopilot-divider.svg" alt="" width="880"></p>

## 📜 License & Attributions

KokoPilot is built on [raspy135/TabunKoko](https://github.com/raspy135/TabunKoko) and is free for **non-commercial use only** due to the [UniGaze](https://github.com/ut-vision/UniGaze) gaze model licence (MG-NC-RAI-2.0). Button detection uses [AetherUI](https://github.com/minpeter/aether) (Apache-2.0).

Optional external tools, packages, and models (`irodori-cpu` Apache-2.0, `Irodori-TTS` MIT + ethical restrictions, `speech.cpp` & `ggml` MIT, `Haas-ja` Apache-2.0, `Silero VAD` MIT, `Julietta` MIT, `hakua-memory` MIT) are **not bundled** in this repository or its releases. Full licence texts, copyrights, and model ethical notices are listed in [licenses/THIRD_PARTY_NOTICES.md](licenses/THIRD_PARTY_NOTICES.md).
