#!/usr/bin/env node
// Minimal MCP stdio server exposing Google Gemini as a tool for cross-checking.
// No dependencies: speaks JSON-RPC 2.0 over stdin/stdout directly.
// Key comes from GEMINI_API_KEY in the environment — never hardcode it here.

const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');

const API = 'https://generativelanguage.googleapis.com/v1beta/models';
const DEFAULT_MODEL = 'gemini-flash-latest';

// Requests made here go to the API-key quota and are invisible to the Gemini
// CLI's own logs, so record them for the status line. Never fatal to a call.
const USAGE_LOG = path.join(os.homedir(), '.gemini', 'claude-mcp-usage.jsonl');

function recordUsage(model, tokens, ok) {
  try {
    fs.mkdirSync(path.dirname(USAGE_LOG), { recursive: true });
    fs.appendFileSync(
      USAGE_LOG,
      JSON.stringify({ t: Date.now(), model, tokens, ok }) + '\n'
    );
  } catch { /* usage logging must never break a request */ }
}

const TOOLS = [
  {
    name: 'ask_gemini',
    description:
      'Send a prompt to Google Gemini and return its reply. Use for a second opinion or ' +
      'cross-check on code, designs, or reasoning from a different model family. Gemini has ' +
      'no filesystem access, so paste any code or context inline in the prompt.',
    inputSchema: {
      type: 'object',
      properties: {
        prompt: {
          type: 'string',
          description: 'The full prompt, with any code or context included inline.',
        },
        model: {
          type: 'string',
          description:
            `Gemini model id. Defaults to ${DEFAULT_MODEL}. ` +
            'Pro models require billing enabled on the API key and will 429 on the free tier.',
        },
      },
      required: ['prompt'],
    },
  },
];

async function askGemini(prompt, model) {
  const key = process.env.GEMINI_API_KEY;
  if (!key) throw new Error('GEMINI_API_KEY is not set in the environment');
  if (!prompt || !String(prompt).trim()) throw new Error('prompt is required');

  const m = model || DEFAULT_MODEL;
  const res = await fetch(`${API}/${encodeURIComponent(m)}:generateContent`, {
    method: 'POST',
    headers: { 'x-goog-api-key': key, 'Content-Type': 'application/json' },
    body: JSON.stringify({ contents: [{ parts: [{ text: String(prompt) }] }] }),
  });

  const raw = await res.text();
  if (!res.ok) {
    recordUsage(m, 0, false);
    let detail = raw;
    try { detail = JSON.parse(raw).error?.message ?? raw; } catch { /* keep raw */ }
    if (res.status === 429) {
      throw new Error(
        `Gemini quota/rate limit (429) for "${m}". The free tier is Flash-only — ` +
        `Pro models need billing enabled. Detail: ${detail}`
      );
    }
    throw new Error(`Gemini API ${res.status} for "${m}": ${detail}`);
  }

  const data = JSON.parse(raw);
  const cand = data.candidates?.[0];
  const text = (cand?.content?.parts ?? []).map((p) => p.text).filter(Boolean).join('');
  if (!text) {
    throw new Error(`Gemini returned no text (finishReason=${cand?.finishReason ?? 'unknown'})`);
  }

  const used = data.usageMetadata?.totalTokenCount ?? '?';
  recordUsage(data.modelVersion ?? m, data.usageMetadata?.totalTokenCount ?? null, true);
  return `${text}\n\n---\n[${data.modelVersion ?? m} · ${used} tokens]`;
}

async function handle({ method, params }) {
  switch (method) {
    case 'initialize':
      return {
        protocolVersion: params?.protocolVersion || '2025-06-18',
        capabilities: { tools: {} },
        serverInfo: { name: 'gemini', version: '1.0.0' },
      };
    case 'tools/list':
      return { tools: TOOLS };
    case 'tools/call': {
      const { name, arguments: args } = params ?? {};
      if (name !== 'ask_gemini') throw new Error(`Unknown tool: ${name}`);
      return { content: [{ type: 'text', text: await askGemini(args?.prompt, args?.model) }] };
    }
    default:
      throw Object.assign(new Error(`Method not found: ${method}`), { code: -32601 });
  }
}

function send(msg) {
  process.stdout.write(JSON.stringify(msg) + '\n');
}

let inFlight = 0;
let stdinClosed = false;

function maybeExit() {
  // Only leave once stdin is done AND every request has been answered, so a
  // client that closes the pipe mid-call still gets its response.
  if (stdinClosed && inFlight === 0) process.exit(0);
}

async function dispatch(line) {
  let req;
  try { req = JSON.parse(line); } catch { return; }
  if (req.id === undefined || req.id === null) return; // notification — no reply
  inFlight++;
  try {
    send({ jsonrpc: '2.0', id: req.id, result: await handle(req) });
  } catch (e) {
    send({
      jsonrpc: '2.0',
      id: req.id,
      error: { code: e.code ?? -32000, message: String(e?.message ?? e) },
    });
  } finally {
    inFlight--;
    maybeExit();
  }
}

let buf = '';
process.stdin.setEncoding('utf8');
process.stdin.on('data', (chunk) => {
  buf += chunk;
  let i;
  while ((i = buf.indexOf('\n')) >= 0) {
    const line = buf.slice(0, i).trim();
    buf = buf.slice(i + 1);
    if (line) dispatch(line);
  }
});
process.stdin.on('end', () => {
  stdinClosed = true;
  maybeExit();
});
