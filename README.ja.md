使い方　[中文](README.md) · 日本語 · [English](README.en.md)

# LLM Study Coach

[![どうしてイヌまで「ニャー」？ 1分で試してみる](docs/try-ja.svg)](https://llm-study-coach-lab.vanhome95.chatgpt.site/?lang=ja)

**[▶ 1分で試す（日本語）](https://llm-study-coach-lab.vanhome95.chatgpt.site/?lang=ja)** · [中文试学](https://llm-study-coach-lab.vanhome95.chatgpt.site/?lang=zh) · [Try in English](https://llm-study-coach-lab.vanhome95.chatgpt.site/?lang=en)

小さな言語モデルをブラウザで動かしてみましょう。イヌの文を多く学習させると、なぜネコの鳴き声まで変わるのでしょうか。ChatGPT でログインすると、AIコーチに1日3回まで質問できます。1日の利用人数には上限があります。

Codex で大規模言語モデル（LLM）の仕組みを学ぶスキルです。Python の小さな課題から始め、慣れてきたら自分で手順を考え、コードを書いて結果を確かめます。コーチは少しずつヒントを減らしますが、答えはいつでも聞けます。

## インストール

どちらか一つの方法を選んでください。同名のスキルがある場合は、上書きする前にバージョンを確認してください。

**Codex を使う場合**　次の一行をコピーして Codex のチャットに送ってください。

```text
$skill-installer https://github.com/vanhome95-rgb/llm-study-coach/tree/main/llm-study-coach から llm-study-coach をインストールしてください。同名のスキルがあれば上書きせずに教えてください。
```

**[skills.sh](https://skills.sh/) を使う場合**　Node.js と `npx` が必要です。ターミナルで学習プロジェクトのルートフォルダに移動し、次のコマンドを実行してください。

```sh
npx skills add vanhome95-rgb/llm-study-coach --skill llm-study-coach -a codex
```

## 最初のレッスン

Codex で学習用のフォルダを開き、新しいチャットを始めます。初期設定は中国語なので、最初に日本語での説明を頼みます。

```text
$llm-study-coach 日本語で教えてください。Python は初めてです。小さな課題を一つ出してください。
```

スキルが見つからないときは Codex を再起動してください。

## 会話の例

> あなた「平均を求める関数に `[2, 4, 6]` を入れたら 4 になりました。これで合っていますか？」
>
> コーチ「真ん中の数を返すだけでも 4 になりますね。平均と真ん中の数が違う例を作れますか？」
>
> あなた「`[1, 2, 9]` なら平均は 4 で、真ん中は 2 です」
>
> コーチ「では、その例で関数を試してみましょう」

## 学び方を選ぶ

学習のペースと研究の練習は別々に設定できます。

- 学習のペースは「バランス重視」が標準です。仕組みを学んだら、短い問題で理解を確かめます。「今後はプロジェクトを優先して」「この問題だけ式の導き方まで教えて」と頼むこともできます。
- 研究の練習は標準でオフです。「研究の進め方も練習したい」と伝えると、課題に応じて結果を予想したり、何と比べるかを自分で決めたりします。

「今後は」と言えば次回も同じ設定で進みます。「この問題だけ」なら、問題が終わると元の設定に戻ります。

## 続きから始める

同じフォルダで `$llm-study-coach 日本語で前回の続きをお願いします` と送ってください。

学習記録の保存先は通常 `outputs/LLM-study-record.txt` です。「今回はファイルに保存しないで」とも頼めます。

## 不具合や要望を伝える

[GitHub Issues](https://github.com/vanhome95-rgb/llm-study-coach/issues/new/choose) に架空の例を使って、何を頼んだか、コーチがどう答えたか、どう答えてほしかったかを書いてください。学習記録や実際の会話、非公開のコード、秘密鍵は載せないでください。
