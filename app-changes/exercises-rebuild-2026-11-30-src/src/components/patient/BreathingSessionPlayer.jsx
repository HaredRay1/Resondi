import React from "react";
import ExercisePlayer from "@/components/patient/ExercisePlayer";

// Replaced on 30 Nov 2026 by ExercisePlayer, which runs each exercise's own
// program (breaths, intervals or repetitions). Kept so any older import still works.
export default function BreathingSessionPlayer({ exerciseName, exKey, sessionId, classification, onClose, onSaved }) {
  return (
    <ExercisePlayer
      exKey={exKey}
      exerciseName={exerciseName}
      sessionId={sessionId}
      classification={classification}
      onClose={onClose}
      onSaved={onSaved}
    />
  );
}
