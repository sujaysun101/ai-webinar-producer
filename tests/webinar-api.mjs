import { test } from "node:test";
import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { createServer } from "node:http";
import { once } from "node:events";
import { setTimeout as delay } from "node:timers/promises";

const validPackage = {
  webinarTitle: "Forecasting",
  tagline: "Plan for growth",
  agenda: [{ timeStamp: "0:00", segment: "Welcome", duration: "30 minutes", type: "intro" }],
  slides: [{ slideNumber: 1, title: "Plan", bulletPoints: ["Review"], speakerNotes: "Welcome", visualSuggestion: "Chart" }],
  polls: [],
  qaPrep: [],
  openingHook: "Welcome",
  closingCTA: "Subscribe",
  promotionalCopy: { emailSubject: "Plan", emailBody: "Join", socialPost: "Learn", linkedinAd: "Attend" },
  technicalChecklist: ["Test microphone"],
};

test("production route rejects invalid briefs and incomplete provider results", async t => {
  let calls = 0;
  let result = validPackage;
  let stop = "end_turn";
  let status = 200;
  const provider = createServer((req, res) => {
    calls++;
    req.resume();
    res.writeHead(status, { "Content-Type": "application/json" });
    res.end(JSON.stringify({
      content: [{ type: "text", text: JSON.stringify(result) }],
      stop_reason: stop,
    }));
  });
  provider.listen(0, "127.0.0.1");
  await once(provider, "listening");
  t.after(() => provider.close());

  const server = spawn(process.execPath, ["node_modules/next/dist/bin/next", "start", "-H", "127.0.0.1", "-p", "34781"], {
    env: {
      ...process.env,
      ANTHROPIC_API_KEY: "local-fixture",
      ANTHROPIC_BASE_URL: "http://127.0.0.1:" + provider.address().port,
    },
    stdio: "inherit",
  });
  t.after(() => server.kill());
  const endpoint = "http://127.0.0.1:34781/api/produce-webinar";
  for (let i = 0; i < 100; i++) {
    if (await fetch(endpoint).catch(() => null)) break;
    await delay(100);
  }
  const post = (body) => fetch(endpoint, { method: "POST", body });
  const brief = JSON.stringify({ topic: "Forecasting", duration: "30 minutes" });
  for (const body of ["{", "null", '{"topic":" "}', '{"topic":"Tax","duration":"invalid"}']) {
    assert.equal((await post(body)).status, 400);
  }
  assert.equal(calls, 0);
  assert.deepEqual(await (await post(brief)).json(), validPackage);
  stop = "max_tokens";
  assert.equal((await post(brief)).status, 502);
  stop = "end_turn";
  result = { ...validPackage, slides: [{}] };
  assert.equal((await post(brief)).status, 502);
  status = 429;
  assert.equal((await post(brief)).status, 503);
  assert.equal(calls, 4);
});
