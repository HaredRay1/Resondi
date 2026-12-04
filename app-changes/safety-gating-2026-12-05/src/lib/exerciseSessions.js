// Exercise plan helpers (30 Nov 2026). Exercises, their programs and the plan
// rules live in exerciseLibrary.js; this file keeps the names other pages import.

import { base44 } from "@/api/base44Client";
import { buildBreathingPlan } from "./breathingPlans";
import { findExercise, programInfo, planFor } from "./exerciseLibrary";

// Older callers: breathing steps for an exercise (inhale / hold / exhale only).
export function buildExerciseSteps(exerciseName, classification) {
  const ex = findExercise(exerciseName);
  if (ex) {
    const steps = ex.program
      .filter((g) => g.t === "breath")
      .map((g) => ({ phase: g.stage === "cooldown" ? "cooldown" : g.stage === "warmup" ? "warmup" : "rampup", cue: g.cue === "in" ? "inhale" : g.cue === "hold" ? "hold" : "exhale", duration: g.sec }));
    if (steps.length) return steps;
  }
  return buildBreathingPlan(classification);
}

// Length and counts of the exercise, for the exercise card's meta line.
export function exerciseInfo(exerciseName, classification, exKey) {
  const info = programInfo(findExercise(exKey, exerciseName));
  if (info) return info;
  const steps = buildBreathingPlan(classification);
  const seconds = steps.reduce((sum, s) => sum + s.duration, 0);
  return { seconds, minutes: Math.max(1, Math.round(seconds / 60)), breaths: steps.filter((s) => s.cue === "inhale").length, huffs: 0, jogRounds: 0, reps: 0 };
}

export function exerciseAnimation(exerciseName) {
  return findExercise(exerciseName)?.figure || "seated";
}

// The patient's age from their profile, for the plan rules. Null when unknown.
export async function patientAge(userId) {
  try {
    const profiles = await base44.entities.PatientProfile.filter({ created_by_id: userId });
    const a = Number(profiles[0]?.age);
    return Number.isFinite(a) && a > 0 ? a : null;
  } catch {
    return null;
  }
}

// 5 Dec 2026 safety change: a flagged murmur gets no automatic activity plan
// at all (it used to get a light plan). An undiagnosed murmur, for example
// aortic stenosis, can make exertion unsafe, so the practitioner who listens
// to the recording decides. This overrides the murmur branch of planFor()
// for every heart plan, which is only built here.
export function heartPlan(heart, age = null) {
  if (heart?.murmur_flag) {
    return {
      level: "none",
      recommendation: "No activity plan is suggested automatically. A practitioner decides what activity is safe.",
      reason: "The screening flagged a possible murmur. ACSM screening guidance lists a heart murmur among the signs that call for medical clearance before exercise, so no activity plan is suggested automatically: the practitioner who listens to the recording decides what activity is safe.",
      exercises: [],
    };
  }
  return planFor({ mode: "heart", heart, age });
}

// Attaches the heart exercise plan to a heart recording. `heart` is the
// HeartAnalysis record (null before the analysis is run, which gives a
// light-activity plan). `practitionerIds` are the reviewers already assigned.
export async function attachCardiacPlan(sessionId, practitionerIds = [], heart = null, age = null) {
  const plan = heartPlan(heart, age);
  return base44.entities.AIRecommendation.create({
    session_id: sessionId,
    practitioner_ids: Array.isArray(practitionerIds) ? practitionerIds : [],
    recommendation: plan.recommendation,
    reason: plan.reason,
    status: "pending_review",
    exercises: plan.exercises,
    // No plan (a flagged murmur): the practitioner decides.
    no_plan: plan.exercises.length === 0,
    created_at: new Date().toISOString(),
  });
}

// Rebuilds a heart plan from a new heart analysis, but only while no
// practitioner has reviewed it, so a decision is never changed underneath them.
export async function refreshCardiacPlan(rec, heart, age = null) {
  if (!rec?.id) return null;
  // If the reviews can't be read, leave the plan alone.
  const reviews = await base44.entities.PractitionerReview.filter({ recommendation_id: rec.id }, "-created_date", 1).catch(() => null);
  if (!reviews || reviews.length > 0) return null;
  const plan = heartPlan(heart, age);
  const noPlan = plan.exercises.length === 0;
  const same = JSON.stringify((rec.exercises || []).map((e) => [e.key, e.why])) === JSON.stringify(plan.exercises.map((e) => [e.key, e.why]))
    && !!rec.no_plan === noPlan;
  if (same) return null;
  return base44.entities.AIRecommendation.update(rec.id, {
    recommendation: plan.recommendation,
    reason: plan.reason,
    status: "pending_review",
    exercises: plan.exercises,
    no_plan: noPlan,
  });
}
