import React from "react";
import { Link } from "react-router-dom";
import { ChevronRight, HeartPulse, Wind } from "lucide-react";
import { toDate } from "@/lib/dates";

// Rows for the practitioner's caseload (30 Nov 2026). A case row says, at a
// glance, who it is, what was recorded, what the screening flagged and how long
// it has waited, so the practitioner can take the most urgent case first.

const TEXT = {
  en: {
    lung: "Lung", heart: "Heart", review: "Review",
    waited: (s) => `waiting ${s}`, under: "<1 h", h: (n) => `${n} h`, d: (n) => `${n} ${n === 1 ? "day" : "days"}`,
    notRun: "Not analysed yet", murmur: "Possible murmur", noMurmur: "No murmur flagged", noRate: "Rate not measured",
    normal: "No abnormal sound flagged", recordings: (n) => `${n} ${n === 1 ? "recording" : "recordings"}`,
    waiting: (n) => `${n} waiting`, last: "last",
  },
  fil: {
    lung: "Baga", heart: "Puso", review: "Suriin",
    waited: (s) => `naghihintay ${s}`, under: "<1 oras", h: (n) => `${n} oras`, d: (n) => `${n} araw`,
    notRun: "Hindi pa nasusuri", murmur: "Posibleng murmur", noMurmur: "Walang na-flag na murmur", noRate: "Hindi nasukat ang rate",
    normal: "Walang na-flag na abnormal na tunog", recordings: (n) => `${n} rekording`,
    waiting: (n) => `${n} naghihintay`, last: "huli",
  },
};
export const caseText = (lang) => TEXT[lang] || TEXT.en;

export function waitedFor(value, L) {
  const ms = Date.now() - toDate(value).getTime();
  if (!Number.isFinite(ms) || ms < 0) return "";
  const h = Math.floor(ms / 3600000);
  if (h < 1) return L.under;
  if (h < 48) return L.h(h);
  return L.d(Math.floor(h / 24));
}

// What the screening says about a case, and how urgent that makes it.
//   heart: a HeartAnalysis record; lung: an AIAnalysis record.
export function caseFlag(session, { heart, lung }, L, t) {
  if (session.mode === "heart") {
    if (!heart) return { text: L.notRun, tone: "muted", rank: 1 };
    if (heart.murmur_flag) return { text: L.murmur, tone: "danger", rank: 3 };
    if (!heart.heart_rate_bpm) return { text: L.noRate, tone: "muted", rank: 1 };
    return { text: `${heart.heart_rate_bpm} BPM · ${L.noMurmur}`, tone: "muted", rank: 0 };
  }
  if (!lung) return { text: L.notRun, tone: "muted", rank: 1 };
  if (lung.classification === "normal") return { text: L.normal, tone: "muted", rank: 0 };
  if (lung.classification === "undetermined") return { text: t("class.undetermined"), tone: "muted", rank: 1 };
  return { text: t(`class.${lung.classification}`), tone: "warn", rank: 2 };
}

const TONE = {
  danger: { background: "rgba(216,70,43,.10)", color: "var(--brand-destructive)" },
  warn: { background: "rgba(232,133,46,.12)", color: "#B8621A" },
  muted: { background: "var(--brand-muted)", color: "var(--brand-secondary)" },
};

export function Initials({ name, size = 40 }) {
  const parts = String(name || "?").trim().split(/\s+/).filter(Boolean);
  const letters = ((parts[0]?.[0] || "?") + (parts.length > 1 ? parts[parts.length - 1][0] : "")).toUpperCase();
  return (
    <span
      aria-hidden="true"
      className="inline-flex items-center justify-center rounded-full flex-shrink-0 font-semibold"
      style={{ width: size, height: size, fontSize: size * 0.36, background: "var(--brand-muted)", color: "var(--brand-secondary)", border: "1px solid var(--brand-border)" }}
    >
      {letters}
    </span>
  );
}

export function CaseRow({ to, name, session, site, flag, waited, L }) {
  const ModeIcon = session.mode === "heart" ? HeartPulse : Wind;
  return (
    <Link to={to} className="card-base card-tap p-4 flex items-center gap-3 text-left">
      <Initials name={name} />
      <span className="flex-1 min-w-0">
        <span className="flex flex-wrap items-baseline justify-between gap-x-3">
          <span className="font-semibold text-sm break-words" style={{ color: "var(--brand-text)" }}>{name}</span>
          {waited && <span className="text-xs tabular-nums" style={{ color: "var(--brand-muted-foreground)" }}>{L.waited(waited)}</span>}
        </span>
        <span className="flex items-center gap-1.5 text-xs mt-0.5" style={{ color: "var(--brand-muted-foreground)" }}>
          <ModeIcon className="w-3.5 h-3.5 flex-shrink-0" strokeWidth={1.5} aria-hidden="true" />
          {session.mode === "heart" ? L.heart : L.lung} · {site}
        </span>
        <span className="inline-flex mt-2 px-2 py-0.5 rounded-md text-xs font-medium" style={TONE[flag.tone] || TONE.muted}>
          {flag.text}
        </span>
      </span>
      <span className="hidden sm:inline text-sm font-semibold" style={{ color: "var(--brand-primary)" }}>{L.review}</span>
      <ChevronRight className="w-4 h-4 flex-shrink-0" style={{ color: "var(--brand-muted-foreground)" }} aria-hidden="true" />
    </Link>
  );
}

export function PatientRow({ to, name, meta, trailing, after }) {
  const body = (
    <>
      <Initials name={name} />
      <span className="flex-1 min-w-0">
        <span className="block font-semibold text-sm break-words" style={{ color: "var(--brand-text)" }}>{name}</span>
        {meta && <span className="block text-xs mt-0.5" style={{ color: "var(--brand-muted-foreground)" }}>{meta}</span>}
      </span>
      {trailing}
      <ChevronRight className="w-4 h-4 flex-shrink-0" style={{ color: "var(--brand-muted-foreground)" }} aria-hidden="true" />
    </>
  );
  if (after) {
    return (
      <div className="card-base p-4 flex items-center gap-2">
        <Link to={to} className="flex-1 min-w-0 flex items-center gap-3 text-left">{body}</Link>
        {after}
      </div>
    );
  }
  return <Link to={to} className="card-base card-tap p-4 flex items-center gap-3 text-left">{body}</Link>;
}
