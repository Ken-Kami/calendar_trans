# 📅 西暦・和暦変換

Streamlitで作った、西暦と和暦を相互変換するWebアプリです。明治から令和までの改元日に対応しています。

## 機能

- 西暦から和暦へ変換
- 和暦から西暦へ変換
- 明治・大正・昭和・平成・令和に対応
- 改元日と存在しない日付を検証

## 起動方法

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Streamlit Community Cloudへの公開

1. [Streamlit Community Cloud](https://share.streamlit.io/) にGitHubアカウントでログインします。
2. **Create app** を選択します。
3. Repository、Branch、Main file pathを次のように設定します。

| 項目 | 設定値 |
| --- | --- |
| Repository | `Ken-Kami/calendar_trans` |
| Branch | `main` |
| Main file path | `app.py` |

4. **Deploy** を押します。

このアプリは外部APIやシークレットを使用しないため、Secretsの設定は不要です。
