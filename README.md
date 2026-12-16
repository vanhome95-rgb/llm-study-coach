使用说明　中文 · [日本語](README.ja.md) · [English](README.en.md)

# LLM Study Coach · 大模型学习教练

[![跟我一起学大模型。没写过 Python 也可以开始。](https://raw.githubusercontent.com/vanhome95-rgb/llm-study-coach/main/docs/try-zh.svg?v=guided-1)](https://llm-study-coach-lab.vanhome95.chatgpt.site/?lang=zh)

**[在线试一试](https://llm-study-coach-lab.vanhome95.chatgpt.site/?lang=zh)** · [日本語で試す](https://llm-study-coach-lab.vanhome95.chatgpt.site/?lang=ja) · [Try it in English](https://llm-study-coach-lab.vanhome95.chatgpt.site/?lang=en)

我是个还在学大模型的普通人。刚开始，光是看懂代码就得先补点 Python。我把自己一路上用的学习方法做成了这个 Codex Skill。以后学到新东西，或是发现哪一步容易卡住，我都会接着改。

**没写过 Python 也能开始。** 先说说你想做什么、能花多少时间，编程和数学学到了哪儿。再看一小段代码，在对话框里说说你猜的结果。答一句“我还看不懂”也可以，教练会从这里带你起步，一步步学到自己训练和测试小模型。

试着在聊天框里输入「我猜」。如果出现灰色提示，按 Tab 就能接着写，按 Esc 可以忽略。提示只帮你起个头，答案留给你想。

> **首批共 10 人，每人累计最多使用 5 美元的 OpenAI API 额度。** 费用由我的免费赠额承担，你不用付款，也不用提供 API 密钥。
>
> 先做基础诊断。用 ChatGPT 登录后，第一次向 AI 教练发送消息才占名额。只登录或做诊断不占名额。
>
> **网页试学于 2026 年 12 月 29 日 00:00 停止调用 API。** 本期赠额在当天 16:22 到期，均为东京时间（UTC+9）。试学专用 API 密钥的到期日也是 12 月 29 日，平台未显示具体时刻。额度用完会提前停止。为留出回复时间，提前 1 分钟停止接收新消息。

名额和时限只适用于网页试学。你也可以[安装到自己的 Codex](#怎么开始)，按自己的节奏学下去。

**一个好的 AI 教练，应该让你越来越不需要它。**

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
