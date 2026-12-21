# YQI AI Examples

Official integration examples for [YQI AI](https://api.yqiai.ai?utm_source=github) — one API key, 64 models (Claude, GPT, Gemini, DeepSeek and more), OpenAI- and Anthropic-compatible endpoints.

> Maintained by the YQI AI team (Lionlink Technology Limited). This is the official examples repo, not a third-party listing.

## Why

- **64 models, one key** — switch models by changing the `model` string, no new accounts.
- **One Base URL** — `https://api.yqiai.ai/v1` (OpenAI-compatible) and Anthropic-compatible endpoint for Claude Code.
- **Pay per token from ×0.67** of official list prices. Compare before you commit: [AI API Cost Calculator](https://ai-api-cost-calc.pages.dev/)
- **Start small** — top up from ¥10, unused balance refundable, packages from ¥99 with no auto-renewal.
- **$10 trial credit** — join QQ group **1036990067** to claim.
- **Overseas users only** — service is offered to users outside mainland China.

Sign up: https://api.yqiai.ai?utm_source=github

## Examples

| Folder | What |
|---|---|
| [`claude-code/`](claude-code/) | Claude Code via Anthropic-compatible endpoint (env vars + settings) |
| [`cursor/`](cursor/) | Cursor BYOK (custom OpenAI base URL) |
| [`cline/`](cline/) | Cline (VS Code) OpenAI-compatible provider setup |
| [`openai-sdk/`](openai-sdk/) | OpenAI SDK — Python & Node.js |
| [`anthropic-sdk/`](anthropic-sdk/) | Anthropic SDK — Python |

All examples read the key from the `YQIAI_API_KEY` environment variable. Never commit a real key.

```bash
export YQIAI_API_KEY="sk-your-key-here"
```

## Quick check (curl)

```bash
curl https://api.yqiai.ai/v1/chat/completions \
  -H "Authorization: Bearer $YQIAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"claude-sonnet-5-5","messages":[{"role":"user","content":"Say hi in one word."}]}'
```

Model names: use the exact IDs shown in the console after sign-up.

## 繁體中文

YQI AI 官方範例庫：一個 Key 用 64 個模型（Claude / GPT / Gemini / DeepSeek 等），Base URL `https://api.yqiai.ai/v1`，同時支援 OpenAI 與 Anthropic 相容格式。按 token 計費、×0.67 起，¥10 起儲值、未用餘額可退，套餐 ¥99 起不自動續費。加入 QQ 群 **1036990067** 領 $10 試用額度。服務僅限中國大陸以外地區用戶。先算成本再決定：[AI API 成本計算器](https://ai-api-cost-calc.pages.dev/)。註冊：https://api.yqiai.ai?utm_source=github

## License

MIT — examples only. YQI AI is not affiliated with Anthropic, OpenAI, or Google.
