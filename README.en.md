Guide　[中文](README.md) · [日本語](README.ja.md) · English

# LLM Study Coach

[![Learn LLMs with me. New to Python? Start here.](https://raw.githubusercontent.com/vanhome95-rgb/llm-study-coach/main/docs/try-en.svg?v=guided-1)](https://llm-study-coach-lab.vanhome95.chatgpt.site/?lang=en)

**[Try a lesson](https://llm-study-coach-lab.vanhome95.chatgpt.site/?lang=en)** · [中文试学](https://llm-study-coach-lab.vanhome95.chatgpt.site/?lang=zh) · [日本語で試す](https://llm-study-coach-lab.vanhome95.chatgpt.site/?lang=ja)

I’m still learning how large language models work. Early on, I had to go back and learn some Python just to follow the code. I turned my study routine into this Codex skill. I’ll keep updating it as I learn what helps me get unstuck.

**Never written Python? You can start here.** Tell the coach what you want to build, how much time you have, and how comfortable you are with code and math. Then try predicting what a line of Python will print. If the code is unfamiliar, just say so in the chat. The coach will start with the basics you need and help you work toward training and testing a small model on your own.

Type your prediction in the chat box. If you see a gray suggestion, press Tab to use it or Esc to dismiss it. It only suggests how to start.

> **This first group has 10 spots, with up to US$5 in OpenAI API usage per person for the entire trial.** My free credits cover the cost. You don’t need to pay or provide an API key.
>
> Sign in with ChatGPT and send your first message to the AI coach to take a spot. Signing in or completing the initial skills check alone won’t take one.
>
> **Trial API access ends at 00:00 on December 29, 2026.** The free credits expire at 16:22 that day. Both times are in Tokyo time (UTC+9). The trial API key also expires on December 29, with no exact time listed. Access ends earlier if the budget runs out. New messages close one minute earlier to allow time for replies.

These limits apply only to the web trial. You can [install the skill in your own Codex workspace](#start-your-first-lesson) and keep going.

## How does this differ from Jane Street’s Socratic Tutor?

[Jane Street’s Socratic Tutor](https://github.com/janestreet/agent_skills/blob/master/socratic-tutor/SKILL.md) teaches a subject of your choice. It uses one question at a time, spaced review and a final assessment to track what you’ve mastered.

**LLM Study Coach follows the language model project you want to finish.** By default, it answers side questions and brings you back to your last unfinished decision before the lesson drifts.

> **You**　Can neural networks memorize things too?
>
> **Coach**　Yes. They can memorize examples they’ve seen. For the test you were designing, which sentences will you keep out of training?

Say “prioritize the project” to keep moving or “let’s go deeper” to explore a detour. The coach keeps your place.

## Start your first lesson

**1. Choose one installation method.** If you already have a skill with this name, check the version before replacing it.

**In Codex**, paste this line into a chat.

```text
$skill-installer Install llm-study-coach from https://github.com/vanhome95-rgb/llm-study-coach/tree/main/llm-study-coach. If a skill with that name already exists, tell me and leave it in place.
```

**With [skills.sh](https://skills.sh/)**, you’ll need Node.js and `npx`. Open a terminal in the root folder of your study project and run this command.

```sh
npx skills add vanhome95-rgb/llm-study-coach --skill llm-study-coach -a codex
```

**2. Start a lesson.** Open your study folder in Codex and start a new chat. The coach defaults to Chinese, so ask for English.

```text
$llm-study-coach Teach me in English. I know a little Python and want to train a small language model. Give me one short task to start with.
```

**3. Come back later.** Open the same folder and say `$llm-study-coach Continue in English where we left off.` If the skill doesn’t appear, restart Codex.

## What a lesson sounds like

> **You**　My function finds the average. It returns 4 for `[2, 4, 6]`. Is that enough to know it works?
>
> **Coach**　That answer is right. But a function that just picks the middle number would also return 4. Can you find three numbers where those two answers differ?
>
> **You**　For `[1, 2, 9]`, the average is 4 and the middle number is 2.
>
> **Coach**　Exactly. Now try that input in your function. What does it return?

You designed the test yourself. You still need to run it to check the code. If you want the answer or a full explanation, just ask.

## Choose how you want to learn

| Try saying | What changes |
| --- | --- |
| “Focus on the project.” | Fix what’s blocking you and save extra details for later. |
| “Keep it balanced.” (default) | Learn the key idea as you go, then try a quick check. |
| “Go deeper.” | Explore how a formula works or where it breaks down, then pick up your project again. |

**Research practice is off by default.** It works with any pace. Say “Turn on research practice for this exercise” to practice predicting a result or designing a fair comparison. Your usual settings return after the exercise. Say “from now on” to keep a preference.

## See your progress

Ask “What can I do on my own?” to see what you did, where you needed hints and what to try next. Progress usually lives in `outputs/LLM-study-record.txt` inside your study folder. Bring the record and your exercises if you change computers. To skip saving, say “Don’t write files this time.”

## Send feedback

[Open an issue](https://github.com/vanhome95-rgb/llm-study-coach/issues/new/choose) in English, Chinese or Japanese. Use a made-up example. Please leave out personal records, actual chats, private code and keys. The maintainer reviews suggestions before changing the skill.

[Teaching scenarios](evals/README.md) · [MIT license](LICENSE)
