import { createClientFromRequest } from 'npm:@base44/sdk@0.8.44';

const CLASSIFICATIONS = ["normal", "crackles", "wheezing", "wheezing_crackles", "other_abnormal", "undetermined"];

// 19 Dec 2026: no AI language model any more, and no patient data used.
// Until today this function sent the patient's age, sex, symptoms, medical history
// and family history to a general-purpose language model (InvokeLLM), which set
// the flag level and wrote the patient's note. No paper described that, and it
// sent sensitive personal information to a third-party processor. It now uses
// only the classifier output: the flag is the same rule as deriveSeverity() in
// src/lib/lungClassifier.js, and the note is fixed text. Any patient fields the
// app still sends are ignored and never stored or forwarded.

function flagLevel(classification, confidence) {
  if (classification === "normal") return "normal";
  if (classification === "undetermined") return "mild";
  return confidence >= 85 ? "moderate" : "mild";
}

const REVIEW = {
  en: "A practitioner will review this recording.",
  fil: "Susuriin ng isang practitioner ang recording na ito.",
};

const NOTES = {
  en: {
    normal: "No abnormal lung sound was flagged in this recording. This is an AI suggestion about this one recording only, not a clinical all-clear.",
    crackles: "The AI classifier flagged a possible crackling sound in this recording. This is a possibility, not a diagnosis.",
    wheezing: "The AI classifier flagged a possible wheezing sound in this recording. This is a possibility, not a diagnosis.",
    wheezing_crackles: "The AI classifier flagged a possible mix of wheezing and crackling sounds in this recording. This is a possibility, not a diagnosis.",
    other_abnormal: "The AI classifier flagged a possible abnormal lung sound in this recording. This is a possibility, not a diagnosis.",
    undetermined: "The AI classifier could not tell which sound pattern this recording has.",
  },
  fil: {
    normal: "Walang na-flag na abnormal na tunog ng baga sa recording na ito. Mungkahi lamang ito ng AI para sa isang recording na ito, at hindi patunay na walang problema.",
    crackles: "Nag-flag ang AI classifier ng posibleng tunog na crackles (kaluskos) sa recording na ito. Posibilidad lamang ito, hindi diagnosis.",
    wheezing: "Nag-flag ang AI classifier ng posibleng tunog na wheezing (huni) sa recording na ito. Posibilidad lamang ito, hindi diagnosis.",
    wheezing_crackles: "Nag-flag ang AI classifier ng posibleng halo ng wheezing at crackles sa recording na ito. Posibilidad lamang ito, hindi diagnosis.",
    other_abnormal: "Nag-flag ang AI classifier ng posibleng abnormal na tunog ng baga sa recording na ito. Posibilidad lamang ito, hindi diagnosis.",
    undetermined: "Hindi matukoy ng AI classifier kung anong uri ng tunog ang nasa recording na ito.",
  },
};

export default async function(req) {
  try {
    const base44 = createClientFromRequest(req);
    const user = await base44.auth.me();
    if (!user) return Response.json({ error: 'Unauthorized' }, { status: 401 });

    const body = await req.json();
    const classification = String(body.classification || "");
    const confidence = Number(body.confidence);
    if (!CLASSIFICATIONS.includes(classification) || !Number.isFinite(confidence) || confidence < 0 || confidence > 100) {
      return Response.json({ error: 'Invalid input' }, { status: 400 });
    }
    const lang = body.language === "fil" ? "fil" : "en";
    const severity = flagLevel(classification, confidence);
    const observations = `${NOTES[lang][classification]} ${REVIEW[lang]}`;
    return Response.json({ severity, observations, source: "rule" });
  } catch (error) {
    return Response.json({ error: error.message }, { status: 500 });
  }
}
