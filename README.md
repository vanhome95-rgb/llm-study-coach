# LLM Study Coach · 大模型学习教练

**一个好的 AI 教练，应该让你越来越不需要它。**

用 Codex 学大语言模型，从第一个 Python 小项目，到训练、验证和解释自己的模型。你可以直接问答案，也可以让教练逐步收起提示，看看换了数据之后，自己还能完成哪一步。

[安装](#安装) · [选择学习方式](#选择学习方式) · [评测](evals/README.md) · [反馈](https://github.com/vanhome95-rgb/llm-study-coach/issues/new/choose) · [MIT](LICENSE)

## 试试这道题

> **你**　我写了求平均数的函数。`[2, 4, 6]` 算出来是 `4`，可以过了吗？
>
> **教练**　这组算对了。不过，如果函数只是取中间那个数，也会得到 4。你能换一组数，让两种写法给出不同的答案吗？
>
> **你**　`[1, 2, 9]`。中间是 2，平均数是 4。
>
> **教练**　这次你自己找到了能区分两种写法的测试。把这组数交给你的函数，看看它实际返回什么。

这是示例对话。教练会区分谁想出了测试、谁写了实现、谁运行了代码。等你熟悉一个项目后，它会试着只给目标，把拆解步骤也留给你。

## 安装

在 Codex 对话中发送这一行。

```text
$skill-installer 请从 https://github.com/vanhome95-rgb/llm-study-coach/tree/main/llm-study-coach 安装 llm-study-coach。如果已有同名技能，请保留现有版本并告诉我。
```

也可以下载 [仓库 ZIP](https://github.com/vanhome95-rgb/llm-study-coach/archive/refs/heads/main.zip)，解压后将含有 `SKILL.md` 的整个 [llm-study-coach](llm-study-coach/) 子目录复制到学习项目的 `.agents/skills/` 下。两种安装方式选其一。如果已有同名技能，先核对版本和位置。未识别时重启 Codex。参见 [Codex Skills 文档](https://developers.openai.com/codex/skills/)。

在专门的学习目录里打开新对话，告诉教练你的目标。没有基础也可以开始。

```text
$llm-study-coach 我会一点 Python，想自己训练一个小语言模型。先用一个小任务看看我会什么。
```

## 选择学习方式

两项设置可以自由组合。默认采用**平衡**节奏，**科研思维训练关闭**。

| 你可以说 | 教练会怎样做 |
| --- | --- |
| 以后主线优先 | 先解决阻塞和正确性问题，非关键细节用到再查 |
| 以后用平衡节奏 | 结合项目讲清当下原理，再做一个小检查 |
| 以后深入理解 | 顺着你的追问讲推导、边界和反例，记住回到项目的位置 |
| 以后开启科研思维训练 | 在合适的练习里，把预测、对照或解释异常结果交给你 |
| 关闭科研训练，节奏不变 | 停止额外的科研练习，保留必要的代码和数据检查 |
| 只在这道题深入讲一次 | 本题结束后恢复原来的节奏 |

说“以后”可以保留偏好，临时选择只管指定范围。任何节奏都可以直接要求讲解、暂停或看答案。研究项目选修，学到能独立微调或完成某个应用也可以是终点。

## 下一次从哪里继续

在同一学习目录里说 `$llm-study-coach 继续`。教练先找上次留下的问题，再把复习放进相关项目。没有后台提醒，也不用补一串过期作业。

说“看看我的能力表”，你会得到类似下面的记录。

| 能力 | 已独立的部分 | 得到的帮助或待验项 | 证据与下次复用 |
| --- | --- | --- | --- |
| 检查均值函数 | 设计能暴露错误的输入 | 实现还没验证 | 换一批数据再测 |
| 画损失曲线 | 选出要看的区间 | 横轴起点得到提示 | 下次只保留后半程记录，自己标轮次 |

学习进度默认写在学习目录的 `outputs/LLM-study-record.txt`，已有旧版中文档案时沿用。可以说“这次只聊，不写文件”。换设备时自行带上档案和相关作品。请勿把个人档案、私有代码、密钥或真实对话提交到公开仓库。

## 反馈与维护

欢迎通过 [GitHub Issues](https://github.com/vanhome95-rgb/llm-study-coach/issues/new/choose) 描述最小例子，例如“我只要求这道题深入讲，下一次还是改了节奏”。请用虚构数据说明你说了什么、教练做了什么、你希望怎样改。

维护者先阅读反馈，再讨论是否调整教学规则。不会因一条反馈自动修改或发布版本。想验证某次改动，可以用 [10 个行为评测场景](evals/README.md) 复测。模型的实际表现可能有差异，欢迎报告未通过的场景。

## In English

A project-based Codex skill for learning how language models work. It gradually hands planning, implementation and testing back to the learner. Choose a project-first, balanced or in-depth pace. Research practice is opt-in. For English instruction, try `$llm-study-coach Teach me in English. Start with one small Python task.`
