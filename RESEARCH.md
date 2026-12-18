# Design decisions and sources

Intent Forge is an original instruction set. These are design influences, not imported dependencies or claims of measured superiority.

## What transferred, and what did not

| Reference | Applied | Deliberately left out |
|---|---|---|
| Cursor [Reframe](https://github.com/cursor/plugins/blob/main/pstack/skills/reframe/SKILL.md) | Consider competing interpretations. Replace an informal description with a term that predicts the same behavior. | Required terminology lists, citations and neighboring-field surveys would change a simple rewrite into a lesson. |
| Cursor [Sharpen](https://github.com/cursor/plugins/blob/main/pstack/skills/sharpen/SKILL.md) | Ask what observation distinguishes success from failure, using the user's actual materials. | Mandatory prototyping or a new proof deliverable without authorization. |
| Cursor [In Your Own Words](https://github.com/cursor/plugins/blob/main/pstack/skills/in-your-own-words/SKILL.md) | Restate the underlying goal as an internal consistency check. | A preamble before every answer. |
| [Prompt Fusion](https://github.com/Merziller/prompt-fusion/blob/main/skills/prompt-fusion/SKILL.md) | Distinguish editing from execution; check literals and language. | A second endpoint or external runtime. A self-check is weaker than independent evaluation. |
| [OpenAI prompt generation](https://developers.openai.com/api/docs/guides/prompt-generation) and [reasoning guidance](https://developers.openai.com/api/docs/guides/reasoning-best-practices) | Preserve user detail, keep straightforward tasks direct, delimit data. | Forcing a fixed section template or asking for private reasoning. |
| [Gemini prompting strategies](https://ai.google.dev/gemini-api/docs/prompting-strategies) and [Anthropic prompting overview](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview) | Clear instructions, examples and explicit success criteria where supported. | Requiring a role, stack or output schema the user did not choose. |
| [Automatic Prompt Engineer](https://arxiv.org/abs/2211.01910) and [Promptfoo](https://github.com/promptfoo/promptfoo) | Evaluate candidate wording against concrete cases rather than perceived sophistication. | No optimizer or test framework is bundled. Published benchmark results do not establish performance on these Hebrew examples. |

## Social discovery

TikTok and Instagram searches surfaced leads such as [Justin Fineberg on TikTok](https://www.tiktok.com/@justinfineberg/video/7184963939644771630) and [an Instagram reel indexed under context engineering](https://www.instagram.com/reel/DYt7zX3q1zp/). Full videos and transcripts were not independently verified. Treat these as discovery links, not evidence or endorsements.

Three patterns were worth examining: interactive clarification, a context/task/format formula, and a harsh critic persona. We use a question only when it prevents a materially different result. We organize supplied context without inventing missing fields. We replaced performative criticism with a two-way comparison: what disappeared and what got added? This is an editorial choice, not a claim that a particular creator or platform proved it.

## Failure-driven changes

An early draft illustrated an extraction request by specifying JSON and turned a request to pay attention to errors into mandatory logging. Both were scope changes. The final examples avoid format invention and implementation choices. A Hebrew prompt requesting an English deliverable remains a Hebrew instruction unless the user explicitly requests translation of the prompt itself.
