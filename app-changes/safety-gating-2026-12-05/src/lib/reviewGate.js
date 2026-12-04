// Patient-safety gating (5 Dec 2026). A patient sees the AI result of a
// recording (lung-sound pattern and its scores, heart rate and murmur flag)
// and any suggested exercise plan only after a practitioner has reviewed that
// recording. The models are screening aids with modest accuracy (the lung
// model misses most wheezes; the murmur model misses about one murmur in
// three), so an unreviewed "no abnormal pattern" or "no murmur" could falsely
// reassure. Practitioners and admins keep seeing every result.
//
// "Reviewed" means a PractitionerReview exists for the recording (written only
// by the submitPractitionerReview function), or the session carries the
// status that function sets after a review.

import { base44 } from "@/api/base44Client";

export const REVIEWED_STATUSES = ["approved", "disapproved", "needs_review"];

export function seesAllResults(user) {
  return user?.role === "admin" || user?.app_role === "admin";
}

// Ids of the signed-in patient's recordings that a practitioner has reviewed.
export async function reviewedSessionIds(user) {
  const ids = new Set();
  if (!user?.id) return ids;
  try {
    const rvs = await base44.entities.PractitionerReview.filter({ patient_id: user.id }, "-created_date", 500);
    rvs.forEach((rv) => { if (rv.session_id) ids.add(rv.session_id); });
  } catch (e) { /* the session status below still counts */ }
  return ids;
}

export function isReviewed(session, ids) {
  if (!session) return false;
  if (ids && ids.has(session.id)) return true;
  return session.status === "reviewed" || REVIEWED_STATUSES.includes(session.submission_status);
}

// Analyses the signed-in user may see: all of them for an admin, otherwise
// only those of reviewed recordings.
export async function visibleAnalyses(user, sessions, analyses) {
  if (seesAllResults(user)) return analyses;
  const ids = await reviewedSessionIds(user);
  const ok = new Set((sessions || []).filter((s) => isReviewed(s, ids)).map((s) => s.id));
  return (analyses || []).filter((a) => ok.has(a.session_id));
}

export const GATE_TEXT = {
  en: {
    saved: "Recording saved",
    wait: "Your result will be shown after a practitioner reviews this recording.",
    sendHint: "Send it to a practitioner below.",
    sentHint: "It has been sent for review. You will get a notification when it has been reviewed.",
    unwell: "If you feel unwell, do not wait for the result: contact a health worker.",
    short: "Result after review",
    runNote: "The result is shown to you after a practitioner reviews it.",
    plan: "Exercises are suggested only after a practitioner reviews this recording.",
    reviewedNoAnalysis: "This recording was reviewed without an automated analysis.",
  },
  fil: {
    saved: "Na-save ang rekording",
    wait: "Ipapakita ang iyong resulta pagkatapos itong suriin ng isang praktisyuner.",
    sendHint: "Ipadala ito sa isang praktisyuner sa ibaba.",
    sentHint: "Naipadala na ito para masuri. Makakatanggap ka ng abiso kapag nasuri na.",
    unwell: "Kung masama ang pakiramdam mo, huwag nang hintayin ang resulta: kumonsulta agad sa health worker.",
    short: "Resulta pagkatapos ng pagsusuri",
    runNote: "Ipapakita sa iyo ang resulta pagkatapos itong suriin ng isang praktisyuner.",
    plan: "Magmumungkahi lamang ng mga ehersisyo pagkatapos suriin ng isang praktisyuner ang rekording na ito.",
    reviewedNoAnalysis: "Nasuri ang rekording na ito nang walang awtomatikong pagsusuri.",
  },
};

export const gateText = (lang) => GATE_TEXT[lang] || GATE_TEXT.en;
