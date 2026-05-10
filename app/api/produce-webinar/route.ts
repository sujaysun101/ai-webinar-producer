import Anthropic from "@anthropic-ai/sdk";
import { NextRequest, NextResponse } from "next/server";

const client = new Anthropic({ apiKey: process.env.ANTHROPIC_API_KEY });

export async function POST(req: NextRequest) {
  const { topic, audience, duration, goal, speakerName, speakerTitle } = await req.json();

  const msg = await client.messages.create({
    model: "claude-sonnet-4-6",
    max_tokens: 4096,
    messages: [
      {
        role: "user",
        content: `Produce a complete webinar package.\n\nTopic: ${topic}\nAudience: ${audience || "business professionals"}\nDuration: ${duration || "60 minutes"}\nGoal: ${goal || "educate and generate leads"}\nSpeaker: ${speakerName || "Host"}, ${speakerTitle || "Expert"}\n\nReturn JSON:\n{"webinarTitle":"string","tagline":"string","agenda":[{"timeStamp":"0:00","segment":"string","duration":"string","type":"intro|content|demo|poll|qa|cta"}],"slides":[{"slideNumber":1,"title":"string","bulletPoints":["string"],"speakerNotes":"string","visualSuggestion":"string"}],"polls":[{"question":"string","options":["string"],"timing":"string","purpose":"string"}],"qaPrep":[{"question":"string","answer":"string","difficulty":"easy|hard"}],"openingHook":"first 60 seconds verbatim script","closingCTA":"last 3 minutes script","promotionalCopy":{"emailSubject":"string","emailBody":"string","socialPost":"string","linkedinAd":"string"},"technicalChecklist":["string"]}`
      }
    ]
  });

  const c = msg.content[0];
  if (c.type !== "text") return NextResponse.json({ error: "No response" }, { status: 500 });

  try {
    const m = c.text.match(/\{[\s\S]*\}/);
    if (m) return NextResponse.json(JSON.parse(m[0]));
    return NextResponse.json({ error: "Parse error" }, { status: 500 });
  } catch {
    return NextResponse.json({ error: "Failed to parse" }, { status: 500 });
  }
}
