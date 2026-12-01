import React, { useEffect, useRef, useState } from "react";
import { Link } from "react-router-dom";
import { useLanguage } from "@/lib/i18n";
import { findExercise, exName, programInfo, previewSegment, figureFor } from "@/lib/exerciseLibrary";
import ExerciseFigure from "@/components/patient/ExerciseFigure";
import { toDate } from "@/lib/dates";
import { ChevronRight, Clock } from "lucide-react";

// The patient's exercise plan on the dashboard (1 Dec 2026): the approved
// exercises with their moving demonstrations, the days exercised this week and
// the practitioner's note. It sits first because it is the daily habit.

const TEXT = {
  en: {
    title: "Your exercises", week: "This week", sessions: (n) => `${n} ${n === 1 ? "session" : "sessions"}`, min: "min",
    waiting: (n) => `${n} ${n === 1 ? "exercise is" : "exercises are"} waiting for your practitioner's approval.`,
    note: "Note from your practitioner", open: "Open plan", today: "Today",
  },
  fil: {
    title: "Iyong mga ehersisyo", week: "Ngayong linggo", sessions: (n) => `${n} sesyon`, min: "min",
    waiting: (n) => `${n} ehersisyo ang naghihintay ng pag-apruba ng iyong praktisyuner.`,
    note: "Tala mula sa iyong praktisyuner", open: "Buksan ang plano", today: "Ngayon",
  },
};

const dayKey = (d) => `${d.getFullYear()}-${d.getMonth()}-${d.getDate()}`;

// Animates only while on screen, so a list of figures doesn't run off-screen.
function InViewFigure(props) {
  const ref = useRef(null);
  const [on, setOn] = useState(false);
  useEffect(() => {
    const el = ref.current;
    if (!el || typeof IntersectionObserver === "undefined") return undefined;
    const io = new IntersectionObserver(([e]) => setOn(e.isIntersecting), { threshold: 0.3 });
    io.observe(el);
    return () => io.disconnect();
  }, []);
  return (
    <span ref={ref} className="flex-shrink-0 rounded-xl flex items-center justify-center" style={{ width: 56, height: 56, background: "var(--brand-muted)" }}>
      <ExerciseFigure {...props} active={on} className="w-12 h-12" />
    </span>
  );
}

export default function PlanCard({ sessionId, rec, note, practitionerName, exerciseSessions = [] }) {
  const { lang } = useLanguage();
  const L = TEXT[lang] || TEXT.en;
  const all = Array.isArray(rec?.exercises) ? rec.exercises : [];
  const approved = all.filter((e) => e.status === "approved");
  const pending = all.filter((e) => !e.status || e.status === "pending_review").length;

  // The last seven days, oldest first, each marked when a session was finished.
  const today = new Date();
  const done = new Set(exerciseSessions.map((s) => dayKey(toDate(s.completed_at || s.created_date))));
  const days = Array.from({ length: 7 }, (_, i) => {
    const d = new Date(today);
    d.setDate(today.getDate() - (6 - i));
    return { d, done: done.has(dayKey(d)), isToday: i === 6 };
  });
  const weekAgo = today.getTime() - 7 * 86400000;
  const thisWeek = exerciseSessions.filter((s) => toDate(s.completed_at || s.created_date).getTime() >= weekAgo);
  const weekMinutes = Math.round(thisWeek.reduce((m, s) => m + (s.duration_seconds || 0), 0) / 60);

  if (!approved.length && !pending) return null;

  return (
    <section className="card-base card-static p-4 sm:p-5" aria-labelledby="plan-title">
      <div className="flex items-baseline justify-between gap-2 mb-3">
        <h2 id="plan-title" className="font-semibold text-base" style={{ color: "var(--brand-text)" }}>{L.title}</h2>
        <Link to={`/patient/session/${sessionId}`} className="btn-text is-sm">
          {L.open} <ChevronRight className="w-3.5 h-3.5" />
        </Link>
      </div>

      {/* Week strip */}
      <div className="flex items-center justify-between gap-3 mb-4">
        <div className="flex gap-1.5" role="img" aria-label={`${L.week}: ${L.sessions(thisWeek.length)}`}>
          {days.map(({ d, done: hit, isToday }) => (
            <span key={dayKey(d)} className="flex flex-col items-center gap-1">
              <span
                className="w-7 h-7 rounded-full flex items-center justify-center text-[11px] font-semibold"
                style={{
                  background: hit ? "var(--brand-primary)" : "var(--brand-muted)",
                  color: hit ? "var(--brand-on-primary)" : "var(--brand-muted-foreground)",
                  outline: isToday ? "2px solid var(--brand-primary)" : "none",
                  outlineOffset: 2,
                }}
              >
                {d.toLocaleDateString(lang === "fil" ? "fil-PH" : undefined, { weekday: "narrow" })}
              </span>
            </span>
          ))}
        </div>
        <div className="text-right">
          <p className="text-sm font-semibold tabular-nums" style={{ color: "var(--brand-text)" }}>{L.sessions(thisWeek.length)}</p>
          <p className="text-xs tabular-nums" style={{ color: "var(--brand-muted-foreground)" }}>{weekMinutes} {L.min} · {L.week.toLowerCase()}</p>
        </div>
      </div>

      {approved.length > 0 && (
        <ul className="space-y-2">
          {approved.map((e, i) => {
            const lib = findExercise(e.key, e.name);
            const info = programInfo(lib);
            const pv = previewSegment(lib);
            return (
              <li key={`${e.name}-${i}`}>
                <Link to={`/patient/session/${sessionId}`} className="flex items-center gap-3 p-2 -mx-2 rounded-xl card-tap">
                  {lib ? (
                    <InViewFigure variant={figureFor(lib, pv)} hands={lib.key === "diaphragmatic" ? "belly" : "lap"} dir={pv?.dir} travel={!!pv?.travel} />
                  ) : (
                    <span className="w-14 h-14 rounded-xl flex-shrink-0" style={{ background: "var(--brand-muted)" }} />
                  )}
                  <span className="flex-1 min-w-0">
                    <span className="block text-sm font-semibold break-words" style={{ color: "var(--brand-text)" }}>
                      {lib && e.key ? exName(lib, lang) : e.name}
                    </span>
                    {info && (
                      <span className="flex items-center gap-1 text-xs mt-0.5 tabular-nums" style={{ color: "var(--brand-muted-foreground)" }}>
                        <Clock className="w-3 h-3" aria-hidden="true" /> {info.minutes} {L.min}
                      </span>
                    )}
                  </span>
                  <ChevronRight className="w-4 h-4 flex-shrink-0" style={{ color: "var(--brand-muted-foreground)" }} aria-hidden="true" />
                </Link>
              </li>
            );
          })}
        </ul>
      )}

      {pending > 0 && (
        <p className="text-xs mt-3" style={{ color: "var(--brand-muted-foreground)" }}>{L.waiting(pending)}</p>
      )}

      {note && (
        <figure className="mt-4 pt-3 border-t" style={{ borderColor: "var(--brand-border)" }}>
          <figcaption className="text-xs mb-1" style={{ color: "var(--brand-muted-foreground)" }}>
            {L.note}{practitionerName ? ` · ${practitionerName}` : ""}
          </figcaption>
          <blockquote className="text-sm" style={{ color: "var(--brand-text)" }}>"{note}"</blockquote>
        </figure>
      )}
    </section>
  );
}
