import React, { useState } from "react";
import { useT, useLanguage } from "@/lib/i18n";
import { findExercise, exText, previewSegment, figureFor, SOURCES, STOP_SIGNS, EFFORT_TEXT } from "@/lib/exerciseLibrary";
import ExerciseFigure from "@/components/patient/ExerciseFigure";
import { BookOpen, ChevronDown } from "lucide-react";

// "What is this exercise and how to do it", from src/lib/exerciseLibrary.js
// (30 Nov 2026): a moving demonstration, the steps, how hard it should feel,
// how often, when to stop, and the sources it is based on.

const TEXT = {
  en: { effort: "How hard it should feel", often: "How often", caution: "Take care", stop: "Stop at once if you get", sources: "Sources", demo: "Demonstration" },
  fil: { effort: "Gaano kahirap dapat", often: "Gaano kadalas", caution: "Mag-ingat", stop: "Tumigil agad kung makaranas ng", sources: "Mga sanggunian", demo: "Pagpapakita" },
};

export default function ExerciseGuideline({ name, exKey }) {
  const t = useT();
  const { lang } = useLanguage();
  const L = TEXT[lang] || TEXT.en;
  const [open, setOpen] = useState(false);
  const ex = findExercise(exKey, name);
  if (!ex) return null;
  const pv = previewSegment(ex);
  const efforts = [...new Set(ex.program.filter((g) => g.t === "move" && g.effort !== "rest").map((g) => g.effort))];

  return (
    <div className="mt-2 rounded-xl border overflow-hidden" style={{ borderColor: "var(--brand-border)", background: "var(--brand-muted)" }}>
      <button
        onClick={() => setOpen((o) => !o)}
        aria-expanded={open}
        className="w-full flex items-center justify-between gap-2 px-3 py-2.5 text-left"
      >
        <span className="flex items-center gap-2 text-xs font-semibold" style={{ color: "var(--brand-secondary)" }}>
          <BookOpen className="w-3.5 h-3.5" strokeWidth={1.8} />
          {t("guide.title")}
        </span>
        <ChevronDown className="w-4 h-4 transition-transform" style={{ color: "var(--brand-secondary)", transform: open ? "rotate(180deg)" : "none" }} />
      </button>

      {open && (
        <div className="px-3 pb-3 space-y-3">
          <div className="flex justify-center rounded-lg" style={{ background: "var(--brand-surface)" }}>
            <ExerciseFigure
              variant={figureFor(ex, pv)}
              active
              hands={ex.key === "diaphragmatic" ? "belly" : "lap"}
              dir={pv?.dir}
              travel={!!pv?.travel}
              label={`${L.demo}: ${ex.name[lang] || ex.name.en}`}
              className="w-40 h-40"
            />
          </div>

          <Block label={t("guide.whatIs")}><P>{ex.whatIs}</P></Block>
          <Block label={t("guide.whyItHelps")}><P>{ex.why}</P></Block>
          <Block label={t("guide.howTo")}>
            <ol className="space-y-1.5">
              {ex.steps.map((s, i) => (
                <li key={i} className="flex gap-2 text-xs leading-relaxed" style={{ color: "var(--brand-text)" }}>
                  <span className="flex-shrink-0 w-5 h-5 rounded-full flex items-center justify-center text-xs font-semibold mt-0.5" style={{ background: "var(--brand-primary)", color: "var(--brand-on-primary)" }}>{i + 1}</span>
                  <span>{s}</span>
                </li>
              ))}
            </ol>
          </Block>
          {efforts.length > 0 && (
            <Block label={L.effort}>
              <ul className="space-y-1">
                {efforts.map((e) => <li key={e}><P>{EFFORT_TEXT[lang]?.[e] || EFFORT_TEXT.en[e]}</P></li>)}
              </ul>
            </Block>
          )}
          <Block label={L.often}><P>{exText(ex.dose, lang)}</P></Block>
          {ex.caution && <Block label={L.caution}><P>{ex.caution}</P></Block>}
          <Block label={L.stop}>
            <ul className="list-disc pl-4 space-y-0.5">
              {(STOP_SIGNS[lang] || STOP_SIGNS.en).map((s) => <li key={s} className="text-xs" style={{ color: "var(--brand-text)" }}>{s}</li>)}
            </ul>
            <a href={SOURCES.ahaPlan.url} target="_blank" rel="noopener noreferrer" className="text-xs underline" style={{ color: "var(--brand-secondary)" }}>{SOURCES.ahaPlan.label}</a>
          </Block>
          <Block label={L.sources}>
            <ul className="space-y-1">
              {ex.sources.map((k) => SOURCES[k]).filter(Boolean).map((s) => (
                <li key={s.url} className="text-xs">
                  <a href={s.url} target="_blank" rel="noopener noreferrer" className="underline" style={{ color: "var(--brand-secondary)" }}>{s.label}</a>
                </li>
              ))}
            </ul>
          </Block>
          <p className="text-xs" style={{ color: "var(--brand-muted-foreground)" }}>{t("guide.disclaimer")}</p>
        </div>
      )}
    </div>
  );
}

function P({ children }) {
  return <p className="text-xs leading-relaxed" style={{ color: "var(--brand-text)" }}>{children}</p>;
}

function Block({ label, children }) {
  return (
    <div>
      <p className="text-xs font-semibold mb-1" style={{ color: "var(--brand-muted-foreground)" }}>{label}</p>
      {children}
    </div>
  );
}
