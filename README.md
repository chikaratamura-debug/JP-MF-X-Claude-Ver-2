# 会計作業用リポジトリ（MF） — 導入手順

重要機密書類を扱うため、外へ送れないことを次の3つの層で守る。どれか1つだけでは足りない。

| 層 | 何で守るか | 誰が設定するか |
|---|---|---|
| 1. 通信先 | クラウド環境の許可ホスト（MF・Google だけ） | 各自（環境の設定） |
| 2. 組織の設定 | `managed-settings.json` の内容を管理画面から配る | Owner |
| 3. リポジトリの設定 | `.claude/settings.json`・hooks・`CLAUDE.md` | このリポジトリ |

Python を使えるようにしているため、送信の禁止を最終的に支えるのは「1. 通信先」。権限ルールだけでは、Python からの通信は止めきれない。

## 0. 前提（ガイドラインの確認）
- Claude は Team か Enterprise（事務所の契約）で使う。`/status` の Login method で確かめる。
- Google ドライブは事務所の Google Workspace のアカウントで使う。個人の @gmail.com のドライブに顧問先の資料を置かない。

## 1. リポジトリ
1. GitHub の無料の組織の下に、空の Private リポジトリを作る。
2. この下書きの中身（`.claude/`、`.github/`、`docs/`、`tools/`、`files/.gitkeep`、`.gitignore`、`.mcp.json`、`CLAUDE.md`、`README.md`）を置く。`managed-settings.json` は管理画面用で、リポジトリには置かなくてよい。

## 2. クラウド環境（claude.ai/code）
- ネットワーク：制限あり（Limited）。許可ホストは次だけにする。
  - `beta.mcp.developers.biz.moneyforward.com`（MF）
  - Google のコネクタは「MCP サーバーのホストを許可」で通す
- APIキー：`MF_API_KEY`、`MF_API_KEY_01`〜`MF_API_KEY_100` は環境の秘密情報に入れる。ファイルやチャットに書かない。
- セットアップスクリプト（資料の読み取り用）：
  ```
  apt-get install -y poppler-utils
  pip install pypdf openpyxl xlrd python-docx
  ```

## 3. 組織の設定（Owner）
- claude.ai の管理画面の Claude Code の管理設定に、`managed-settings.json` の内容を入れる。
- 職員の側では外せない。業務に要る操作まで止めていないかを、まず Owner の手元で試してから配る。

## 4. 職員ごとの権限
- `docs/staff-permissions.md` のとおり、MF のキーは職員の個人用環境に、担当事業者の分だけ入れる。組織で共有する環境には入れない。
- GitHub は無料の組織の下にリポジトリを置き、職員は Read、書き込みは管理責任者だけにする（無料プランでは main の保護が使えないため）。

## 5. 確かめること（入れたら1回ずつ）
- 「example.com を開いて」→ 止まる（WebFetch 禁止）
- スプレッドシートに書かせる・ドライブにファイルを作らせる → 止まる（読むだけ）
- `files/` の CSV を `python3 -I tools/read_doc.py` で読む → 確認なしで読める
- MF の仕訳登録 → 毎回確認が出る
- 確認を飛ばすモード・自動モードが選べない

## 6. 見直し
- 年1回以上、契約（プラン・DPA）と設定を見直す。プラン名と条件は各社がたびたび変える。
