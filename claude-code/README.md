# Claude Code with YQI AI

Claude Code talks to an Anthropic-compatible endpoint. Point it at YQI AI and your usage bills per token from your prepaid balance instead of a subscription quota.

## Option A — environment variables

```bash
export ANTHROPIC_BASE_URL="https://api.yqiai.ai"
export ANTHROPIC_AUTH_TOKEN="sk-your-yqiai-key"
export ANTHROPIC_MODEL="claude-sonnet-5-5"   # exact ID from the YQI AI console
claude
```

## Option B — settings file

Copy [`settings.json`](settings.json) to `~/.claude/settings.json` (merge with your existing file if you have one) and replace the placeholder key.

## Notes

- When a subscription limit would normally stop you mid-task, prepaid per-token billing keeps going; top up from ¥10, unused balance refundable.
- Switch models by changing `ANTHROPIC_MODEL` — 64 models behind the same key.
- Overseas users only. Sign up: https://api.yqiai.ai?utm_source=github · $10 trial via QQ group 1036990067.
