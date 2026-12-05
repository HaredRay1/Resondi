import React, { useState, useMemo } from "react";
import { useT, useLanguage } from "@/lib/i18n";
import StatusBadge from "@/components/brand/StatusBadge";
import Disclaimer from "@/components/Disclaimer";
import EarlierModelNote from "@/components/EarlierModelNote";
import ConfidenceDropdown from "@/components/patient/ConfidenceDropdown";
import AudioPlayer from "@/components/AudioPlayer";
import HeartAnalysisCard from "@/components/patient/HeartAnalysisCard";
import { hasAudio, useAudioSrc } from "@/lib/audioSource";
import { parseExercises } from "@/lib/exercises";
import { findExercise, exName, exText, programInfo, previewSegment, figureFor } from "@/lib/exerciseLibrary";
import ExerciseFigure from "@/components/patient/ExerciseFigure";
import { stripHtml } from "@/lib/textUtils";
import { flagWords, cleanReason } from "@/lib/screeningFlag";
import { Sparkles, ShieldCheck, Check, X, RotateCw, Loader2, Activity } from "lucide-react";

// 30 Nov 2026: each exercise shows its demonstration, its exact program and
// the rule that chose it, so the practitioner approves what the patient will do.
const RL = {
  en: {
    why: "Why suggested", program: "Program", min: "min",
    noPlan: "No exercise plan was suggested automatically. Write your advice on activity in the note below, then mark the recording as reviewed. The patient sees the AI result, this note and any plan only after your review.",
    mark: "Mark as reviewed",
  },
  fil: {
    why: "Bakit iminungkahi", program: "Programa", min: "min",
    noPlan: "Walang awtomatikong iminungkahing plano ng ehersisyo. Isulat sa tala sa ibaba ang iyong payo tungkol sa aktibidad, saka markahang nasuri ang rekording. Makikita lamang ng pasyente ang resulta ng AI, ang talang ito at anumang plano pagkatapos ng iyong pagsusuri.",
    mark: "Markahang nasuri",
  },
};
// 5 Dec 2026 safety gating: a recording with no exercises to decide (a flagged
// murmur, an undetermined result, or no plan record) can still be reviewed,
// with the practitioner's note, so the patient's result is released.


export default function SessionReviewCard({ session, status, analysis, rec, reviews, submitting, onReview }) {
  const t = useT();
  const { lang } = useLanguage();
  const s = session;
  const st = status || s.submission_status;
  const a = analysis;
  const r = rec;
  // reviews is now a map: { [exerciseIndex]: reviewRecord }
  const reviewsMap = reviews || {};

  const exercises = useMemo(() => parseExercises(r), [r]);
  const { src: audioSrc } = useAudioSrc(s);

  // Per-exercise decision state: { [index]: { decision, comment } }
  const [decisions, setDecisions] = useState({});
  const [overallComment, setOverallComment] = useState("");

  const setExerciseDecision = (index, decision) => {
    setDecisions((d) => ({ ...d, [index]: { ...d[index], decision } }));
  };
  const setExerciseComment = (index, comment) => {
    setDecisions((d) => ({ ...d, [index]: { ...d[index], comment } }));
  };

  const allDecided = exercises.length > 0 && exercises.every((ex) => decisions[ex.index]?.decision);
  const noPlan = exercises.length === 0;
  const canSubmit = noPlan || allDecided;
  const RLt = RL[lang] || RL.en;

  const handleSubmit = () => {
    if (noPlan) { onReview(s.id, [], overallComment); return; }
    const exerciseDecisions = exercises.map((ex) => ({
      index: ex.index,
      decision: decisions[ex.index]?.decision || "needs_review",
      comment: decisions[ex.index]?.comment || "",
    }));
    onReview(s.id, exerciseDecisions, overallComment);
  };

  // One segmented choice in the brand's single accent: the chosen decision
  // fills, the others stay neutral. The meaning of each decision is shown
  // afterwards by its status badge, so the buttons need no colours of their own.
  const decisionBtn = (index, value, label, Icon) => {
    const active = decisions[index]?.decision === value;
    return (
      <button
        onClick={() => setExerciseDecision(index, value)}
        aria-pressed={active}
        className="flex-1 py-2.5 rounded-lg text-xs font-semibold transition-colors border flex items-center justify-center gap-1"
        style={{
          background: active ? "var(--brand-primary)" : "var(--brand-surface)",
          color: active ? "var(--brand-on-primary)" : "var(--brand-text)",
          borderColor: active ? "var(--brand-primary)" : "var(--brand-border)",
        }}
      >
        <Icon className="w-3.5 h-3.5" /> {label}
      </button>
    );
  };

  return (
    <div className="card-base card-static p-5 space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-y-2">
        <div className="min-w-0">
          <p className="font-bold text-sm break-words" style={{ color: "var(--brand-text)" }}>{t(`loc.${s.body_location}`)}</p>
          <p className="text-xs" style={{ color: "var(--brand-muted-foreground)" }}>{new Date(s.recording_date || s.created_date).toLocaleString(undefined, { dateStyle: "medium", timeStyle: "short" })}{s.duration_seconds > 0 ? ` · ${s.duration_seconds}s` : ""}</p>
        </div>
        <StatusBadge status={st} />
      </div>

      {hasAudio(s) && (
        <div>
          <p className="text-xs font-bold uppercase mb-1.5" style={{ color: "var(--brand-muted-foreground)" }}>{t("practitioner.listen")}</p>
          {audioSrc
            ? <AudioPlayer src={audioSrc} />
            : <p className="text-xs" style={{ color: "var(--brand-muted-foreground)" }}>{t("audio.loading")}</p>}
        </div>
      )}

      {s.symptoms && (
        <div className="p-3 rounded-xl" style={{ background: "var(--brand-muted)" }}>
          <p className="text-xs font-bold mb-0.5" style={{ color: "var(--brand-muted-foreground)" }}>{t("record.symptoms")}</p>
          <p className="text-sm whitespace-pre-wrap" style={{ color: "var(--brand-text)" }}>{stripHtml(s.symptoms)}</p>
        </div>
      )}

      {/* AI Analysis: heart recordings show the heart-sound result the patient ran (read-only here). */}
      <div className="p-3 rounded-xl border" style={{ background: "var(--brand-muted)", borderColor: "var(--brand-border)" }}>
        <div className="flex items-center gap-1.5 mb-2">
          <Sparkles className="w-4 h-4" style={{ color: "var(--brand-primary)" }} strokeWidth={1.8} />
          <p className="text-xs font-bold uppercase" style={{ color: "var(--brand-secondary)" }}>{s.mode === "heart" ? (lang === "fil" ? "Pagsusuri ng Tunog ng Puso" : "Heart Sound Analysis") : t("ai.title")}</p>
        </div>
        {s.mode === "heart" ? (
          <HeartAnalysisCard session={s} canRun={false} />
        ) : a ? (
          <div className="space-y-1 text-sm">
            <p><span className="font-bold" style={{ color: "var(--brand-text)" }}>{t("ai.classification")}:</span> <span style={{ color: "var(--brand-text)" }}>{t(`class.${a.classification}`)}</span></p>
            {a.confidence != null && <p><span className="font-bold" style={{ color: "var(--brand-text)" }}>{t("ai.confidence")}:</span> <span style={{ color: "var(--brand-text)" }}>{a.confidence}%</span></p>}
            {/* 5 Dec 2026: the AI's screening flag, not a clinical severity (src/lib/screeningFlag.js) */}
            {a.severity && flagWords(lang)[a.severity] && <p><span className="font-bold" style={{ color: "var(--brand-text)" }}>{flagWords(lang).label}:</span> <span style={{ color: "var(--brand-text)" }}>{a.severity === "normal" ? flagWords(lang).normal : flagWords(lang)[a.severity]}</span></p>}
            {a.summary && <p style={{ color: "var(--brand-text)" }}>{a.summary}</p>}
            <ConfidenceDropdown analysis={a} className="pt-1" />
            <EarlierModelNote analysis={a} className="mt-2" />
          </div>
        ) : <p className="text-sm" style={{ color: "var(--brand-muted-foreground)" }}>{t("practitioner.noAnalysis")}</p>}
      </div>

      {/* Per-exercise review */}
      {(r || st === "pending_review") && (
        <div>
          <div className="flex items-center gap-1.5 mb-3">
            <Activity className="w-4 h-4" style={{ color: "var(--brand-primary)" }} strokeWidth={1.8} />
            <p className="text-xs font-bold uppercase" style={{ color: "var(--brand-secondary)" }}>{s.mode === "heart" ? (lang === "fil" ? "Mga Inirerekomendang Ehersisyo para sa Puso" : "Recommended Heart Exercises") : t("ai.exercises")}</p>
          </div>
          {r?.reason && <p className="text-sm mb-3" style={{ color: "var(--brand-muted-foreground)" }}>{cleanReason(r.reason)}</p>}
          {noPlan && st === "pending_review" && (
            <p className="text-xs mb-3" style={{ color: "var(--brand-secondary)" }}>{RLt.noPlan}</p>
          )}

          <div className="space-y-3">
            {exercises.map((ex) => {
              const rv = reviewsMap[ex.index];
              const lib = findExercise(ex.key, ex.name);
              const info = programInfo(lib);
              const pv = previewSegment(lib);
              const RLx = RL[lang] || RL.en;
              return (
                <div key={ex.index} className="p-3 rounded-xl border" style={{ background: "var(--brand-surface)", borderColor: "var(--brand-border)" }}>
                  <div className="flex flex-wrap items-start justify-between gap-2 mb-2">
                    <div className="flex items-start gap-3 min-w-0">
                      {lib && (
                        <ExerciseFigure
                          variant={figureFor(lib, pv)} active
                          hands={lib.key === "diaphragmatic" ? "belly" : "lap"}
                          dir={pv?.dir} travel={!!pv?.travel}
                          className="w-16 h-16 flex-shrink-0 rounded-lg"
                        />
                      )}
                      <div className="min-w-0">
                        <p className="text-sm font-bold break-words" style={{ color: "var(--brand-text)" }}>{lib && ex.key ? exName(lib, lang) : ex.name}</p>
                        {ex.description && <p className="text-xs mt-0.5" style={{ color: "var(--brand-muted-foreground)" }}>{ex.description}</p>}
                        {lib && (
                          <p className="text-xs mt-1" style={{ color: "var(--brand-secondary)" }}>
                            <span className="font-semibold">{RLx.program}:</span> {lib.legacy ? "" : `${exText(lib.summary, lang)} · `}{info.minutes} {RLx.min}
                          </p>
                        )}
                        {ex.why && (
                          <p className="text-xs mt-1" style={{ color: "var(--brand-secondary)" }}>
                            <span className="font-semibold">{RLx.why}:</span> {ex.why}
                          </p>
                        )}
                      </div>
                    </div>
                    {rv && <StatusBadge decision status={rv.decision === "approved" ? "approved" : rv.decision === "disapproved" ? "disapproved" : "needs_review"} />}
                  </div>

                  {rv ? (
                    <div className="mt-1">
                      {rv.comment && <p className="text-xs italic mb-1" style={{ color: "var(--brand-text)" }}>"{rv.comment}"</p>}
                      <p className="text-xs" style={{ color: "var(--brand-muted-foreground)" }}>{rv.practitioner_name} · {new Date(rv.reviewed_at).toLocaleString(undefined, { dateStyle: "medium", timeStyle: "short" })}</p>
                    </div>
                  ) : st === "pending_review" ? (
                    <div className="space-y-2 mt-2">
                      <div className="flex gap-1.5">
                        {decisionBtn(ex.index, "approved", t("practitioner.approve"), Check)}
                        {decisionBtn(ex.index, "disapproved", t("practitioner.disapprove"), X)}
                        {decisionBtn(ex.index, "needs_review", t("practitioner.requestReview"), RotateCw)}
                      </div>
                      <div>
                        <p className="text-xs font-bold uppercase mb-1" style={{ color: "var(--brand-muted-foreground)" }}>
                          {t("practitioner.exerciseNote")}
                        </p>
                        <textarea
                          value={decisions[ex.index]?.comment || ""}
                          onChange={(e) => setExerciseComment(ex.index, e.target.value)}
                          placeholder={t("practitioner.exerciseNotePlaceholder")}
                          rows={2}
                          className="w-full p-2.5 rounded-lg border text-xs resize-none"
                          style={{ background: "var(--brand-surface)", borderColor: "var(--brand-border)", color: "var(--brand-text)" }}
                        />
                      </div>
                    </div>
                  ) : null}
                </div>
              );
            })}
          </div>

          {/* The overall note sent with a finished review (28 Nov 2026: it was not shown here) */}
          {st !== "pending_review" && (() => {
            const note = Object.values(reviewsMap).find((x) => x?.review_comment)?.review_comment;
            return note ? (
              <div className="mt-3 p-3 rounded-xl" style={{ background: "var(--brand-muted)" }}>
                <p className="text-xs font-bold mb-1" style={{ color: "var(--brand-muted-foreground)" }}>{t("practitioner.planNote")}</p>
                <p className="text-sm italic" style={{ color: "var(--brand-text)" }}>"{note}"</p>
              </div>
            ) : null;
          })()}

          {/* Overall comment + submit (only for pending) */}
          {st === "pending_review" && (
            <div className="space-y-3 mt-4">
              <Disclaimer text={t("ai.disclaimer")} />
              <div>
                <p className="text-xs font-bold uppercase mb-1.5" style={{ color: "var(--brand-muted-foreground)" }}>{t("practitioner.planNote")}</p>
                <textarea
                  value={overallComment}
                  onChange={(e) => setOverallComment(e.target.value)}
                  placeholder={t("practitioner.planNotePlaceholder")}
                  rows={3}
                  className="w-full p-3 rounded-xl border text-sm resize-none"
                  style={{ background: "var(--brand-surface)", borderColor: "var(--brand-border)", color: "var(--brand-text)" }}
                />
              </div>
              <button onClick={handleSubmit} disabled={!canSubmit || submitting} className="btn-primary w-full">
                {submitting ? <><Loader2 className="w-4 h-4 animate-spin" /> {t("practitioner.submitting")}</> : noPlan ? RLt.mark : t("practitioner.submitReview")}
              </button>
              {!canSubmit && (
                <p className="text-xs text-center" style={{ color: "var(--brand-muted-foreground)" }}>{t("practitioner.reviewEachExercise")}</p>
              )}
            </div>
          )}
        </div>
      )}
    </div>
  );
}
