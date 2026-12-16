使用说明　中文 · [日本語](README.ja.md) · [English](README.en.md)

# LLM Study Coach · 大模型学习教练

[![能让满分小狐狸答错一题吗？ 一分钟挑战](docs/try-zh.svg)](https://llm-study-coach-lab.vanhome95.chatgpt.site/?lang=zh)

**[▶ 一分钟试学](https://llm-study-coach-lab.vanhome95.chatgpt.site/?lang=zh)** · [日本語で試す](https://llm-study-coach-lab.vanhome95.chatgpt.site/?lang=ja) · [Try in English](https://llm-study-coach-lab.vanhome95.chatgpt.site/?lang=en)

“谁在追谁？”小狐狸连对三题。它真的读懂了吗？选一句改一改，或自己出题，找出它走的捷径。接下来，试着用不超过三个例子教它，看它能不能答对新题。

不用登录就能玩。用 ChatGPT 登录后，AI 教练会根据你的尝试主动给出提示，每天最多 3 次，名额有限。

**一个好的 AI 教练，应该让你越来越不需要它。**

这是一个给 Codex 用的学习助手。你可以从几行 Python 开始，一步步学会训练和测试自己的语言模型。刚开始，教练会用小例子带你做。等你熟悉了，它会减少提示，让你自己想办法、写代码、找错误。

## 和 Jane Street 的 Socratic Tutor 有什么不同？

[Jane Street 的 Socratic Tutor](https://github.com/janestreet/agent_skills/blob/master/socratic-tutor/SKILL.md) 可以教不同主题，靠逐题追问、复习和考核检查你掌握了哪些技能。

**LLM Study Coach 围绕你想做成的大模型项目来教。** 为了避免越聊越远，默认会先答你的插问，再主动带你回到刚才没做完的那一步。你不用提醒它“回到主线”。

> **你**　神经网络也会死记硬背吗？
>
> **教练**　会，它也可能只记住见过的例子。回到你刚才的测试，你会留哪几句话不让模型提前看？

想先做完项目，可以说“主线优先”。想顺着一个问题钻下去，就说“深入理解”，教练会记住你停在哪儿。

## 怎么开始？

**1. 选一种方式安装。** 已有同名技能时，请先核对版本，避免覆盖。

**用 Codex 安装**　复制下面这行，发到 Codex 对话里。

```text
$skill-installer 请从 https://github.com/vanhome95-rgb/llm-study-coach/tree/main/llm-study-coach 安装 llm-study-coach。如果已有同名技能，请保留原版并告诉我。
```

**用 [skills.sh](https://skills.sh/) 安装**　需要 Node.js 和 `npx`。在终端进入学习项目的根目录，运行下面的命令。

```sh
npx skills add vanhome95-rgb/llm-study-coach --skill llm-study-coach -a codex
```

<details>
<summary>想手动安装？</summary>

下载 [ZIP 文件](https://github.com/vanhome95-rgb/llm-study-coach/archive/refs/heads/main.zip) 并解压。找到里面含有 `SKILL.md` 的 [llm-study-coach 文件夹](llm-study-coach/)，把整个文件夹放到学习项目的 `.agents/skills/` 下。[查看 Codex 的说明](https://developers.openai.com/codex/skills/)

</details>

**2. 上第一课。** 用 Codex 打开学习项目的文件夹，新建对话，试着这样说。

```text
$llm-study-coach 我会一点 Python，想自己训练一个小语言模型。先给我一个小任务，看看我能做到哪一步。
```

**3. 下次接着学。** 打开同一个文件夹，发送 `$llm-study-coach 继续`。如果找不到技能，试着重启 Codex。

## 上课时是什么样？

> **你**　我写了个算平均数的函数。输入 `[2, 4, 6]`，算出来是 4。这样就对了吗？
>
> **教练**　这组算对了。可要是程序只取中间那个数，也会得到 4。你能想一组数，让两种算法得出不同的结果吗？
>
> **你**　`[1, 2, 9]`。平均数是 4，中间那个数是 2。
>
> **教练**　对。现在用这组数试试你的函数，看看它返回什么。

在这个例子里，你已经会自己设计测试了。函数写得对不对，还得看它跑出来的结果。想直接看答案，随时可以问。

## 想快一点，还是想讲透？

| 你可以这样说 | 教练会怎么做 |
| --- | --- |
| 以后主线优先 | 先解决卡住你的问题，其他细节用到再查 |
| 以后用平衡节奏（默认） | 边做边讲，再用一个小问题看看你理解了多少 |
| 以后深入理解 | 顺着你感兴趣的地方讲下去，比如公式是怎么来的，什么时候会失效 |

**科研训练默认关闭**，和学习节奏分开设置。比如你想试试不同的学习率，可以说“这次开启科研训练”。教练会先让你猜猜结果，想想怎么比才公平。练习结束后，设置自动恢复。说“以后都开”就能保留这个选择，也可以随时说“关掉科研训练”。

## 怎么看进度？

问一句“我现在能独立做什么？”，教练会用一张表告诉你，哪些是你自己做的，哪一步用过提示，下次可以怎么练。

进度通常保存在学习文件夹的 `outputs/LLM-study-record.txt` 里。已有旧版中文记录时会沿用。换电脑时记得带上记录和练习文件。只想聊聊，可以说“这次别写文件”。

## 遇到问题？

欢迎到 [GitHub Issues](https://github.com/vanhome95-rgb/llm-study-coach/issues/new/choose) 说说你问了什么、教练怎么答、你希望它怎么改。请用编的例子，别贴个人档案、真实对话、私有代码或密钥。维护者会先看反馈，再决定怎么改。

[查看 10 个教学测试](evals/README.md) · [MIT 许可证](LICENSE)
