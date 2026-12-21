# Windsurf & Roo Code BYOK with YQI AI

Both **Windsurf** and **Roo Code** support custom OpenAI-compatible (and Anthropic-compatible) BYOK endpoints.

## Windsurf

1. Open **Windsurf Settings → Models / Custom Providers**.
2. Add or configure an **OpenAI-compatible** custom provider:
   - **Base URL**:
     ```
     https://api.yqiai.ai/v1
     ```
   - **API Key**: your YQI AI key.
3. Add an exact model ID from the YQI AI console (e.g. `claude-sonnet-5-5`, `gpt-6-2-sol`, `gemini-3-8-flash`).

## Roo Code

1. Open **Roo Code Settings** in VS Code.
2. **API Provider**: select `OpenAI Compatible` (or `Anthropic` if using Anthropic-native models).
3. **Base URL**:
   - **OpenAI Compatible**: `https://api.yqiai.ai/v1` (includes `/v1`)
   - **Anthropic**: `https://api.yqiai.ai` (without `/v1` — the Anthropic SDK appends `/v1/messages` automatically)
4. **API Key**: your YQI AI key.
5. **Model ID**: an exact model ID from the YQI AI console (e.g. `claude-sonnet-5-5`).

## Notes

- One key covers all supported models; add multiple model IDs and switch between fast/cheap and flagship models freely.
- Pay per token from ×0.67 of official list prices; estimate costs at https://ai-api-cost-calc.pages.dev/
- Overseas users only. Sign up: https://api.yqiai.ai?utm_source=github
