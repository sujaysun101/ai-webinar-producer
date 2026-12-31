import { z } from "zod";

const text = z.string().trim().min(1);
const optionalText = z.string().trim().max(500).optional();

export const brief = z.object({
  topic: text.max(500),
  audience: optionalText,
  goal: optionalText,
  speakerName: optionalText,
  speakerTitle: optionalText,
  duration: z.enum(["30 minutes", "45 minutes", "60 minutes", "90 minutes"]).default("60 minutes"),
});

export const webinar = z.object({
  webinarTitle: text,
  tagline: text,
  agenda: z.array(z.object({
    timeStamp: text,
    segment: text,
    duration: text,
    type: z.enum(["intro", "content", "demo", "poll", "qa", "cta"]),
  })).min(1),
  slides: z.array(z.object({
    slideNumber: z.number().int().positive(),
    title: text,
    bulletPoints: z.array(text).min(1),
    speakerNotes: text,
    visualSuggestion: text,
  })).min(1),
  polls: z.array(z.object({
    question: text,
    options: z.array(text).min(2),
    timing: text,
    purpose: text,
  })),
  qaPrep: z.array(z.object({
    question: text,
    answer: text,
    difficulty: z.enum(["easy", "hard"]),
  })),
  openingHook: text,
  closingCTA: text,
  promotionalCopy: z.object({
    emailSubject: text,
    emailBody: text,
    socialPost: text,
    linkedinAd: text,
  }),
  technicalChecklist: z.array(text).min(1),
});

export type WebinarPackage = z.infer<typeof webinar>;
