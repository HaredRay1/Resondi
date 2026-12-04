// Helper to derive individual exercises from an AIRecommendation record.
// If the recommendation has a populated `exercises` array, use it directly.
// Otherwise, parse the `recommendation` string into individual exercises.
// Since 30 Nov 2026 an exercise may also carry `key` (its entry in
// exerciseLibrary.js) and `why` (the plan rule that chose it); both are kept.

export function parseExercises(rec) {
  if (!rec) return [];
  // 5 Dec 2026: a plan saved with no_plan (a flagged murmur, an undetermined
  // result) has no exercises; its text must not be split into fake ones.
  if (rec.no_plan) return [];
  if (Array.isArray(rec.exercises) && rec.exercises.length > 0) {
    return rec.exercises.map((ex, i) => ({
      index: i,
      key: ex.key || "",
      why: ex.why || "",
      name: ex.name || `Exercise ${i + 1}`,
      description: ex.description || "",
      status: ex.status || "pending_review",
    }));
  }
  if (!rec.recommendation) return [];
  // Split on ". " to separate exercises, then split each on " — " for name/description
  const parts = rec.recommendation
    .split(/\.\s+/)
    .map((p) => p.trim())
    .filter((p) => p.length > 0);
  return parts.map((part, i) => {
    const dashIdx = part.indexOf("—");
    let name = part;
    let description = "";
    if (dashIdx > -1) {
      name = part.slice(0, dashIdx).trim();
      description = part.slice(dashIdx + 1).trim();
    }
    return {
      index: i,
      key: "",
      why: "",
      name,
      description,
      status: rec.status || "pending_review",
    };
  });
}

// Compute the combined session status from per-exercise statuses.
// all approved -> "approved", all disapproved -> "disapproved", otherwise -> "needs_review"
export function combinedExerciseStatus(exercises) {
  if (!exercises || exercises.length === 0) return "pending_review";
  const statuses = exercises.map((e) => e.status);
  if (statuses.every((s) => s === "approved")) return "approved";
  if (statuses.every((s) => s === "disapproved")) return "disapproved";
  if (statuses.every((s) => s === "pending_review")) return "pending_review";
  return "needs_review";
}
