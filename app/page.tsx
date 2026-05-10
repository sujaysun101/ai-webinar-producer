"use client";

import { useState } from "react";

interface AgendaItem {
  timeStamp: string;
  segment: string;
  duration: string;
  type: "intro" | "content" | "demo" | "poll" | "qa" | "cta";
}

interface Slide {
  slideNumber: number;
  title: string;
  bulletPoints: string[];
  speakerNotes: string;
  visualSuggestion: string;
}

interface Poll {
  question: string;
  options: string[];
  timing: string;
  purpose: string;
}

interface QAItem {
  question: string;
  answer: string;
  difficulty: "easy" | "hard";
}

interface PromoCopy {
  emailSubject: string;
  emailBody: string;
  socialPost: string;
  linkedinAd: string;
}

interface WebinarPackage {
  webinarTitle: string;
  tagline: string;
  agenda: AgendaItem[];
  slides: Slide[];
  polls: Poll[];
  qaPrep: QAItem[];
  openingHook: string;
  closingCTA: string;
  promotionalCopy: PromoCopy;
  technicalChecklist: string[];
}

const segmentColors: Record<string, string> = {
  intro: "bg-blue-500",
  content: "bg-indigo-600",
  demo: "bg-purple-600",
  poll: "bg-amber-500",
  qa: "bg-emerald-600",
  cta: "bg-rose-600",
};

const segmentLabels: Record<string, string> = {
  intro: "Intro",
  content: "Content",
  demo: "Demo",
  poll: "Poll",
  qa: "Q&A",
  cta: "CTA",
};

export default function Home() {
  const [form, setForm] = useState({
    topic: "",
    audience: "",
    duration: "60",
    goal: "",
    speakerName: "",
    speakerTitle: "",
  });
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<WebinarPackage | null>(null);
  const [activeTab, setActiveTab] = useState("agenda");
  const [error, setError] = useState("");
  const [copied, setCopied] = useState<string>("");

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!form.topic.trim()) return;
    setLoading(true);
    setError("");
    setResult(null);

    try {
      const res = await fetch("/api/produce-webinar", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ ...form, duration: `${form.duration} minutes` }),
      });
      const data = await res.json();
      if (data.error) {
        setError(data.error);
      } else {
        setResult(data);
        setActiveTab("agenda");
      }
    } catch {
      setError("Failed to generate webinar package. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  const copyToClipboard = (text: string, key: string) => {
    navigator.clipboard.writeText(text);
    setCopied(key);
    setTimeout(() => setCopied(""), 2000);
  };

  const tabs = [
    { id: "agenda", label: "Agenda" },
    { id: "slides", label: "Slides" },
    { id: "polls", label: "Polls & Q&A" },
    { id: "promo", label: "Promo Copy" },
    { id: "scripts", label: "Scripts" },
    { id: "checklist", label: "Checklist" },
  ];

  return (
    <main className="min-h-screen bg-gradient-to-br from-slate-900 via-blue-950 to-navy-900" style={{ background: "linear-gradient(135deg, #0f172a 0%, #1e3a5f 50%, #0f172a 100%)" }}>
      {/* Header */}
      <header className="border-b border-blue-800/40 bg-slate-900/80 backdrop-blur sticky top-0 z-10">
        <div className="max-w-6xl mx-auto px-6 py-4 flex items-center gap-3">
          <div className="w-9 h-9 rounded-lg bg-blue-600 flex items-center justify-center text-white font-bold text-lg">W</div>
          <div>
            <h1 className="text-white font-bold text-lg leading-tight">AI Webinar Producer</h1>
            <p className="text-blue-300 text-xs">Complete webinar packages in minutes</p>
          </div>
        </div>
      </header>

      <div className="max-w-6xl mx-auto px-6 py-10">
        {/* Form */}
        <div className="bg-slate-800/60 border border-blue-800/40 rounded-2xl p-8 mb-8 backdrop-blur">
          <h2 className="text-white text-xl font-semibold mb-6">Configure Your Webinar</h2>
          <form onSubmit={handleSubmit} className="grid grid-cols-1 md:grid-cols-2 gap-5">
            <div className="md:col-span-2">
              <label className="block text-blue-200 text-sm font-medium mb-1.5">Webinar Topic <span className="text-rose-400">*</span></label>
              <input
                type="text"
                value={form.topic}
                onChange={e => setForm({ ...form, topic: e.target.value })}
                placeholder="e.g. AI-Powered Sales Automation for B2B Teams"
                required
                className="w-full bg-slate-700/70 border border-blue-700/50 rounded-lg px-4 py-2.5 text-white placeholder-slate-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent text-sm"
              />
            </div>

            <div>
              <label className="block text-blue-200 text-sm font-medium mb-1.5">Target Audience</label>
              <input
                type="text"
                value={form.audience}
                onChange={e => setForm({ ...form, audience: e.target.value })}
                placeholder="e.g. Mid-market sales leaders"
                className="w-full bg-slate-700/70 border border-blue-700/50 rounded-lg px-4 py-2.5 text-white placeholder-slate-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent text-sm"
              />
            </div>

            <div>
              <label className="block text-blue-200 text-sm font-medium mb-1.5">Duration</label>
              <select
                value={form.duration}
                onChange={e => setForm({ ...form, duration: e.target.value })}
                className="w-full bg-slate-700/70 border border-blue-700/50 rounded-lg px-4 py-2.5 text-white focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent text-sm"
              >
                <option value="30">30 minutes</option>
                <option value="45">45 minutes</option>
                <option value="60">60 minutes</option>
                <option value="90">90 minutes</option>
              </select>
            </div>

            <div>
              <label className="block text-blue-200 text-sm font-medium mb-1.5">Goal</label>
              <input
                type="text"
                value={form.goal}
                onChange={e => setForm({ ...form, goal: e.target.value })}
                placeholder="e.g. Generate qualified pipeline"
                className="w-full bg-slate-700/70 border border-blue-700/50 rounded-lg px-4 py-2.5 text-white placeholder-slate-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent text-sm"
              />
            </div>

            <div>
              <label className="block text-blue-200 text-sm font-medium mb-1.5">Speaker Name</label>
              <input
                type="text"
                value={form.speakerName}
                onChange={e => setForm({ ...form, speakerName: e.target.value })}
                placeholder="e.g. Sarah Chen"
                className="w-full bg-slate-700/70 border border-blue-700/50 rounded-lg px-4 py-2.5 text-white placeholder-slate-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent text-sm"
              />
            </div>

            <div>
              <label className="block text-blue-200 text-sm font-medium mb-1.5">Speaker Title</label>
              <input
                type="text"
                value={form.speakerTitle}
                onChange={e => setForm({ ...form, speakerTitle: e.target.value })}
                placeholder="e.g. VP of Revenue Operations"
                className="w-full bg-slate-700/70 border border-blue-700/50 rounded-lg px-4 py-2.5 text-white placeholder-slate-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent text-sm"
              />
            </div>

            <div className="md:col-span-2">
              <button
                type="submit"
                disabled={loading || !form.topic.trim()}
                className="w-full bg-blue-600 hover:bg-blue-500 disabled:bg-slate-600 disabled:cursor-not-allowed text-white font-semibold py-3 rounded-lg transition-colors duration-200 text-sm"
              >
                {loading ? (
                  <span className="flex items-center justify-center gap-2">
                    <span className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin"></span>
                    Generating Webinar Package...
                  </span>
                ) : "Generate Complete Webinar Package"}
              </button>
            </div>
          </form>

          {error && (
            <div className="mt-4 bg-rose-900/40 border border-rose-700/50 rounded-lg px-4 py-3 text-rose-300 text-sm">
              {error}
            </div>
          )}
        </div>

        {/* Results */}
        {result && (
          <div className="bg-slate-800/60 border border-blue-800/40 rounded-2xl overflow-hidden backdrop-blur">
            {/* Title Banner */}
            <div className="bg-gradient-to-r from-blue-700 to-indigo-700 px-8 py-6">
              <h2 className="text-white text-2xl font-bold">{result.webinarTitle}</h2>
              <p className="text-blue-200 mt-1 text-sm">{result.tagline}</p>
            </div>

            {/* Tabs */}
            <div className="flex border-b border-blue-800/40 overflow-x-auto">
              {tabs.map(tab => (
                <button
                  key={tab.id}
                  onClick={() => setActiveTab(tab.id)}
                  className={`px-5 py-3 text-sm font-medium whitespace-nowrap transition-colors duration-150 border-b-2 ${
                    activeTab === tab.id
                      ? "border-blue-400 text-blue-300 bg-blue-900/20"
                      : "border-transparent text-slate-400 hover:text-slate-300 hover:bg-slate-700/30"
                  }`}
                >
                  {tab.label}
                </button>
              ))}
            </div>

            <div className="p-8">
              {/* Agenda Tab */}
              {activeTab === "agenda" && (
                <div>
                  <h3 className="text-white font-semibold text-lg mb-5">Webinar Timeline</h3>
                  <div className="space-y-3">
                    {result.agenda.map((item, i) => (
                      <div key={i} className="flex items-start gap-4">
                        <div className="text-blue-300 text-sm font-mono w-12 mt-0.5 shrink-0">{item.timeStamp}</div>
                        <div className={`${segmentColors[item.type] || "bg-slate-600"} text-white text-xs px-2.5 py-0.5 rounded-full font-medium w-16 text-center shrink-0 mt-0.5`}>
                          {segmentLabels[item.type] || item.type}
                        </div>
                        <div className="flex-1">
                          <p className="text-white text-sm font-medium">{item.segment}</p>
                          <p className="text-slate-400 text-xs mt-0.5">{item.duration}</p>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {/* Slides Tab */}
              {activeTab === "slides" && (
                <div>
                  <h3 className="text-white font-semibold text-lg mb-5">Slide Deck ({result.slides.length} slides)</h3>
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                    {result.slides.map((slide) => (
                      <div key={slide.slideNumber} className="bg-slate-700/50 border border-blue-800/30 rounded-xl p-5">
                        <div className="flex items-center gap-2 mb-3">
                          <span className="bg-blue-700 text-white text-xs font-bold w-7 h-7 rounded-lg flex items-center justify-center shrink-0">{slide.slideNumber}</span>
                          <h4 className="text-white font-semibold text-sm leading-tight">{slide.title}</h4>
                        </div>
                        <ul className="space-y-1.5 mb-3">
                          {slide.bulletPoints.map((bp, i) => (
                            <li key={i} className="text-slate-300 text-xs flex items-start gap-2">
                              <span className="text-blue-400 mt-0.5 shrink-0">•</span>
                              {bp}
                            </li>
                          ))}
                        </ul>
                        <div className="border-t border-blue-800/30 pt-3 mt-3">
                          <p className="text-slate-400 text-xs"><span className="text-blue-400 font-medium">Notes:</span> {slide.speakerNotes}</p>
                          {slide.visualSuggestion && (
                            <p className="text-slate-500 text-xs mt-1"><span className="text-amber-400 font-medium">Visual:</span> {slide.visualSuggestion}</p>
                          )}
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {/* Polls & Q&A Tab */}
              {activeTab === "polls" && (
                <div className="space-y-8">
                  <div>
                    <h3 className="text-white font-semibold text-lg mb-4">Interactive Polls</h3>
                    <div className="space-y-4">
                      {result.polls.map((poll, i) => (
                        <div key={i} className="bg-slate-700/50 border border-amber-800/30 rounded-xl p-5">
                          <div className="flex items-center gap-2 mb-1">
                            <span className="bg-amber-500 text-white text-xs font-bold px-2.5 py-0.5 rounded-full">Poll {i + 1}</span>
                            <span className="text-slate-400 text-xs">@ {poll.timing}</span>
                          </div>
                          <p className="text-white font-medium text-sm mt-2 mb-3">{poll.question}</p>
                          <div className="grid grid-cols-1 gap-2 mb-3">
                            {poll.options.map((opt, j) => (
                              <div key={j} className="bg-slate-600/50 border border-slate-500/30 rounded-lg px-3 py-2 text-slate-200 text-sm">
                                {String.fromCharCode(65 + j)}. {opt}
                              </div>
                            ))}
                          </div>
                          <p className="text-slate-400 text-xs"><span className="text-amber-400 font-medium">Purpose:</span> {poll.purpose}</p>
                        </div>
                      ))}
                    </div>
                  </div>

                  <div>
                    <h3 className="text-white font-semibold text-lg mb-4">Q&A Preparation</h3>
                    <div className="space-y-4">
                      {result.qaPrep.map((qa, i) => (
                        <div key={i} className="bg-slate-700/50 border border-emerald-800/30 rounded-xl p-5">
                          <div className="flex items-center gap-2 mb-2">
                            <span className={`text-white text-xs font-bold px-2.5 py-0.5 rounded-full ${qa.difficulty === "hard" ? "bg-rose-600" : "bg-emerald-600"}`}>
                              {qa.difficulty === "hard" ? "Hard" : "Easy"}
                            </span>
                          </div>
                          <p className="text-white font-medium text-sm mb-2">Q: {qa.question}</p>
                          <p className="text-slate-300 text-sm"><span className="text-emerald-400 font-medium">A:</span> {qa.answer}</p>
                        </div>
                      ))}
                    </div>
                  </div>
                </div>
              )}

              {/* Promo Copy Tab */}
              {activeTab === "promo" && result.promotionalCopy && (
                <div className="space-y-5">
                  <h3 className="text-white font-semibold text-lg mb-5">Promotional Copy</h3>

                  {[
                    { key: "emailSubject", label: "Email Subject Line", value: result.promotionalCopy.emailSubject },
                    { key: "emailBody", label: "Email Body", value: result.promotionalCopy.emailBody },
                    { key: "socialPost", label: "Social Post", value: result.promotionalCopy.socialPost },
                    { key: "linkedinAd", label: "LinkedIn Ad Copy", value: result.promotionalCopy.linkedinAd },
                  ].map(item => (
                    <div key={item.key} className="bg-slate-700/50 border border-blue-800/30 rounded-xl p-5">
                      <div className="flex items-center justify-between mb-3">
                        <h4 className="text-blue-300 font-medium text-sm">{item.label}</h4>
                        <button
                          onClick={() => copyToClipboard(item.value, item.key)}
                          className="text-xs text-slate-400 hover:text-white bg-slate-600 hover:bg-slate-500 px-3 py-1 rounded-lg transition-colors"
                        >
                          {copied === item.key ? "Copied!" : "Copy"}
                        </button>
                      </div>
                      <p className="text-slate-200 text-sm whitespace-pre-wrap leading-relaxed">{item.value}</p>
                    </div>
                  ))}
                </div>
              )}

              {/* Scripts Tab */}
              {activeTab === "scripts" && (
                <div className="space-y-6">
                  <div className="bg-slate-700/50 border border-blue-800/30 rounded-xl p-6">
                    <div className="flex items-center justify-between mb-4">
                      <h3 className="text-white font-semibold">Opening Hook (First 60 Seconds)</h3>
                      <button
                        onClick={() => copyToClipboard(result.openingHook, "openingHook")}
                        className="text-xs text-slate-400 hover:text-white bg-slate-600 hover:bg-slate-500 px-3 py-1 rounded-lg transition-colors"
                      >
                        {copied === "openingHook" ? "Copied!" : "Copy"}
                      </button>
                    </div>
                    <p className="text-slate-200 text-sm whitespace-pre-wrap leading-relaxed">{result.openingHook}</p>
                  </div>

                  <div className="bg-slate-700/50 border border-rose-800/30 rounded-xl p-6">
                    <div className="flex items-center justify-between mb-4">
                      <h3 className="text-white font-semibold">Closing CTA (Last 3 Minutes)</h3>
                      <button
                        onClick={() => copyToClipboard(result.closingCTA, "closingCTA")}
                        className="text-xs text-slate-400 hover:text-white bg-slate-600 hover:bg-slate-500 px-3 py-1 rounded-lg transition-colors"
                      >
                        {copied === "closingCTA" ? "Copied!" : "Copy"}
                      </button>
                    </div>
                    <p className="text-slate-200 text-sm whitespace-pre-wrap leading-relaxed">{result.closingCTA}</p>
                  </div>
                </div>
              )}

              {/* Checklist Tab */}
              {activeTab === "checklist" && (
                <div>
                  <h3 className="text-white font-semibold text-lg mb-5">Technical Checklist</h3>
                  <div className="space-y-2">
                    {result.technicalChecklist.map((item, i) => (
                      <div key={i} className="flex items-start gap-3 bg-slate-700/40 border border-blue-800/20 rounded-lg px-4 py-3">
                        <span className="text-blue-400 mt-0.5 shrink-0">
                          <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth={2}>
                            <path strokeLinecap="round" strokeLinejoin="round" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                          </svg>
                        </span>
                        <span className="text-slate-200 text-sm">{item}</span>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </div>
          </div>
        )}
      </div>

      <footer className="text-center py-6 text-slate-500 text-xs">
        AI Webinar Producer -- Powered by Claude claude-sonnet-4-6
      </footer>
    </main>
  );
}
