// OpenAI SDK (Node.js) against YQI AI's OpenAI-compatible endpoint.
// npm install openai
// export YQIAI_API_KEY="sk-your-key-here"
import OpenAI from "openai";

const client = new OpenAI({
  apiKey: process.env.YQIAI_API_KEY,
  baseURL: "https://api.yqiai.ai/v1",
});

const resp = await client.chat.completions.create({
  model: "claude-sonnet-5-5", // exact model ID from the YQI AI console
  messages: [
    { role: "system", content: "You are a concise assistant." },
    { role: "user", content: "Explain token pricing in two sentences." },
  ],
});

console.log(resp.choices[0].message.content);
console.log("usage:", resp.usage);
