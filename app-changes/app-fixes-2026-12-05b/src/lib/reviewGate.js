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
// status that function sets after a completed review (approved/disapproved).
//
// Needs-review hold (5 Dec 2026, user decision): a recording whose most recent
// review (the latest batch, i.e. the reviews sharing the newest reviewed_at)
// contains any "Requires Further Review" (needs_review) decision stays ON HOLD:
// its result and plan remain hidden from the patient, who sees only the
// practitioner's message. A later review batch with no needs_review releases
// it. The hold is decided from the review decisions, not from the session's
// submission_status, because that status is also "needs_review" when a
// completed review mixes approved and disapproved exercises.
//
// wasReviewed() keeps the older, broader rule (any review status at all) and
// is used only to stop new analyses or plans after any review.

import { base44 } from "@/api/base44Client";

export const REVIEWED_STATUSES = ["approved", "disapproved"];

export function seesAllResults(user) {
  return user?.role === "admin" || user?.app_role === "admin";
}

const stampOf = (rv) => {
  const t = Date.parse(rv?.reviewed_at || rv?.created_date || "");
  return Number.isFinite(t) ? t : 0;
};

// The most recent review batch of one recording: the reviews that share the
// newest reviewed_at (created_date when reviewed_at is missing).
export function latestReviewBatch(reviews) {
  const list = (reviews || []).filter(Boolean);
  if (list.length === 0) return [];
  const newest = Math.max(...list.map(stampOf));
  return list.filter((rv) => stampOf(rv) === newest);
}

// True when the latest review batch asks for further review.
export function heldFromReviews(reviews) {
  return latestReviewBatch(reviews).some((rv) => rv.decision === "needs_review");
}

// Ids of recordings whose reviews exist and are not on hold; the ids of held
// recordings are attached as the property `held` (a Set).
export function releasedIdsFrom(reviews) {
  const bySession = {};
  (reviews || []).forEach((rv) => {
    if (!rv?.session_id) return;
    (bySession[rv.session_id] = bySession[rv.session_id] || []).push(rv);
  });
  const released = new Set();
  const held = new Set();
  Object.entries(bySession).forEach(([sid, rvs]) => {
    if (heldFromReviews(rvs)) held.add(sid); else released.add(sid);
  });
  released.held = held;
  return released;
}

const emptyIds = () => { const s = new Set(); s.held = new Set(); return s; };

// Ids of the signed-in patient's recordings that a practitioner has reviewed
// and not put on hold (`held` lists the ones on hold).
export async function reviewedSessionIds(user) {
  if (!user?.id) return emptyIds();
  try {
    const rvs = await base44.entities.PractitionerReview.filter({ patient_id: user.id }, "-created_date", 500);
    return releasedIdsFrom(rvs);
  } catch (e) {
    /* the session status below still counts */
    return emptyIds();
  }
}

export function isReviewed(session, ids) {
  if (!session) return false;
  if (ids?.held?.has(session.id)) return false;
  if (ids?.has(session.id)) return true;
  return session.status === "reviewed" && REVIEWED_STATUSES.includes(session.submission_status);
}

// Any review at all, including one on hold: no new analysis or plan then.
export function wasReviewed(session) {
  if (!session) return false;
  return session.status === "reviewed" || ["approved", "disapproved", "needs_review"].includes(session.submission_status);
}

// Analyses the signed-in user may see: all of them for an admin, otherwise
// only those of reviewed recordings that are not on hold.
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
    held: "Your practitioner wants to look at this recording again before the result is shown.",
    heldNote: "Note from your practitioner",
    heldTitle: "Result on hold",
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
    held: "Nais muling suriin ng iyong praktisyuner ang rekording na ito bago ipakita ang resulta.",
    heldNote: "Tala mula sa iyong praktisyuner",
    heldTitle: "Naka-hold ang resulta",
  },
};

export const gateText = (lang) => GATE_TEXT[lang] || GATE_TEXT.en;
