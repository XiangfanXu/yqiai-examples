# Cursor BYOK with YQI AI

Cursor can use any OpenAI-compatible endpoint as a custom model provider.

1. Open **Cursor Settings → Models**.
2. Enable **Override OpenAI Base URL** and set it to:
   ```
   https://api.yqiai.ai/v1
   ```
3. Paste your YQI AI key into the **OpenAI API Key** field.
4. Click **Add model** and enter an exact model ID from the YQI AI console (e.g. `claude-sonnet-5-5`, `gpt-6-2-sol`, `gemini-3-8-flash`).
5. Verify with the built-in check, then select the model in Chat/Composer.

Notes:
- One key covers 64 models; add several model IDs and switch freely.
- Pay per token from ×0.67 of official list prices; estimate your bill first at https://ai-api-cost-calc.pages.dev/
- Overseas users only. Sign up: https://api.yqiai.ai?utm_source=github · $10 trial via QQ group 1036990067.
