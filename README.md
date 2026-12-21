# YQI AI Examples

**One API key, 62 models, copy-paste examples** — Claude Code, Cursor, Cline and SDK setups for [YQI AI](https://api.yqiai.ai?utm_source=github&utm_medium=readme&utm_campaign=examples), pay per token from ×0.67 of official list prices.

![YQI AI Examples](assets/hero.png)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/XiangfanXu/yqiai-examples?style=social)](https://github.com/XiangfanXu/yqiai-examples/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/XiangfanXu/yqiai-examples)](https://github.com/XiangfanXu/yqiai-examples/commits)

> Maintained by the YQI AI team (Lionlink Technology Limited). Official examples repo.
> **Overseas users only** — service is offered to users outside mainland China.

## ⚡ Quick Start (60 seconds)

```bash
export YQIAI_API_KEY=your-key-here   # from https://api.yqiai.ai
curl https://api.yqiai.ai/v1/chat/completions \
  -H "Authorization: Bearer $YQIAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"<model-id-from-console>","messages":[{"role":"user","content":"Say hi in one word."}]}'
```

Use the exact model IDs shown in the console after sign-up. Top up from ¥10, unused balance refundable. Join QQ group **1036990067** for $10 trial credit.

## Examples

| Folder | What |
|---|---|
| [`claude-code/`](claude-code/) | Claude Code via Anthropic-compatible endpoint (env vars + settings) |
| [`cursor/`](cursor/) | Cursor BYOK (custom OpenAI base URL) |
| [`cline/`](cline/) | Cline (VS Code) OpenAI-compatible provider setup |
| [`openai-sdk/`](openai-sdk/) | OpenAI SDK — Python & Node.js |
| [`anthropic-sdk/`](anthropic-sdk/) | Anthropic SDK — Python |

All examples read the key from the `YQIAI_API_KEY` environment variable. Never commit a real key.

## Why YQI AI

- **62 models, one key** — Claude, GPT, Gemini, DeepSeek and more; switch by changing the `model` string
- **One Base URL** — `https://api.yqiai.ai/v1` (OpenAI-compatible) + Anthropic-compatible endpoint for Claude Code
- **Pay per token from ×0.67** of official list prices — compare first: [AI API Cost Calculator](https://ai-api-cost-calc.pages.dev/)
- **Start small** — ¥10 minimum top-up, unused balance refundable, packages from ¥99, no auto-renewal
- **$10 trial credit** via QQ group **1036990067**

Sign up: https://api.yqiai.ai?utm_source=github&utm_medium=readme&utm_campaign=examples

## FAQ

**Is this official?** Yes — maintained by the YQI AI team (Lionlink Technology Limited, Hong Kong).
**Which endpoint for Claude Code?** Anthropic-compatible endpoint, see [`claude-code/`](claude-code/). Note: Anthropic Base URL without `/v1`, OpenAI-compatible with `/v1`.
**How is pricing calculated?** Official list price × multiplier (from ×0.67), per token. Estimate your bill with the [calculator](https://ai-api-cost-calc.pages.dev/) before topping up.
**Can I get a refund?** Unused balance is refundable.
**Who can use it?** Users outside mainland China only.

## 繁體中文

YQI AI 官方範例庫：一個 Key 用 62 個模型（Claude / GPT / Gemini / DeepSeek 等），Base URL `https://api.yqiai.ai/v1`，同時支援 OpenAI 與 Anthropic 相容格式。按 token 計費、×0.67 起，¥10 起儲值、未用餘額可退，套餐 ¥99 起不自動續費。加入 QQ 群 **1036990067** 領 $10 試用額度。服務僅限中國大陸以外地區用戶。先算成本再決定：[AI API 成本計算器](https://ai-api-cost-calc.pages.dev/)。註冊：https://api.yqiai.ai?utm_source=github&utm_medium=readme&utm_campaign=examples

## Related

- [mcp-model-prices](https://github.com/XiangfanXu/mcp-model-prices) — official model prices inside Claude Code / Cursor
- [yqiai-skills](https://github.com/XiangfanXu/yqiai-skills) — self-media skills for AI agents

## License

MIT — examples only. YQI AI is not affiliated with Anthropic, OpenAI, or Google.
