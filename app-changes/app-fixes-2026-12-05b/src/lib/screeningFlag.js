// 5 Dec 2026: the lung result pill read "Severity · Normal". That reads as a
// clinical grade, and it calls the patient normal. The stored `severity` value
// (normal / mild / moderate / severe) is kept, because the exercise plans and the
// trend score use it; only the words shown change. They now say what it is: the
// AI's screening flag for this one recording.
//
// Text is kept here rather than in i18n.jsx (too large to save through the API).

const FLAG = {
  en: {
    label: "AI flag",
    normal: "No abnormal sound flagged",
    mild: "Low",
    moderate: "Medium",
    severe: "High",
  },
  fil: {
    label: "Flag ng AI",
    normal: "Walang natukoy na abnormal na tunog",
    mild: "Mababa",
    moderate: "Katamtaman",
    severe: "Mataas",
  },
};

export function flagWords(lang) {
  return FLAG[lang] || FLAG.en;
}

// A plan's reason (written by exerciseLibrary.js and saved with the plan) said
// "...because the severity was rated high." Saved plans keep that text, so it is
// corrected where it is shown (5 Dec 2026, evening).
export function cleanReason(text) {
  return String(text || "").replace(/because the severity was rated high\./g, "because the AI flag was high.");
}

// "No abnormal sound flagged" for a normal result; "AI flag · Medium" otherwise.
export function flagText(severity, lang) {
  const F = flagWords(lang);
  if (!F[severity]) return "";
  return severity === "normal" ? F.normal : `${F.label} · ${F[severity]}`;
}
