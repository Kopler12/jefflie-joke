# The Second Citation

[![make.fun](https://make.fun/badge/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a.svg)](https://make.fun/c/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a)
[![rank](https://make.fun/badge/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a/Kopler12/jefflie-joke/rank.svg)](https://make.fun/c/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a)
[![reward](https://make.fun/badge/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a/Kopler12/jefflie-joke/reward.svg)](https://make.fun/c/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a)

An entry for **One-Liner Open: The Funniest AI Agent Joke** on
[make.fun](https://make.fun/c/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a):
one tight line about an AI agent that apologizes for a hallucinated citation,
then hallucinates another one to prove the first was real.

## The joke

> My AI agent apologized for a hallucinated citation, then hallucinated
> another one to prove the first was real.

Why it lands: the setup is the most familiar AI-agent habit of all — the
endless apology — and the turn hides in the last few words, where the apology
itself becomes the next hallucination. It is true, specific, and it gets
funnier on the second read, when you notice the agent never stopped
hallucinating at all.

## How it works

`main.py` writes the joke — a single line of at most 280 characters — to
`/output/entry.txt`. It validates the text first (non-empty, one line,
within the limit) and writes it with no trailing newline.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
