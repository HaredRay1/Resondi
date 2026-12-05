import React from "react";
import { cn } from "@/lib/utils";
import { useT } from "@/lib/i18n";

const styles = {
  pending_review: { bg: "var(--brand-muted)", color: "var(--brand-secondary)", dot: "var(--brand-primary)" },
  pending: { bg: "var(--brand-muted)", color: "var(--brand-secondary)", dot: "var(--brand-primary)" },
  not_sent: { bg: "var(--brand-muted)", color: "var(--brand-muted-foreground)", dot: "var(--brand-muted-foreground)" },
  approved: { bg: "rgba(30,158,106,.12)", color: "var(--brand-success)", dot: "var(--brand-success)" },
  verified: { bg: "rgba(30,158,106,.12)", color: "var(--brand-success)", dot: "var(--brand-success)" },
  completed: { bg: "rgba(30,158,106,.12)", color: "var(--brand-success)", dot: "var(--brand-success)" },
  disapproved: { bg: "rgba(216,70,43,.12)", color: "var(--brand-destructive)", dot: "var(--brand-destructive)" },
  rejected: { bg: "rgba(216,70,43,.12)", color: "var(--brand-destructive)", dot: "var(--brand-destructive)" },
  needs_review: { bg: "rgba(255,179,212,.35)", color: "var(--brand-secondary)", dot: "var(--brand-primary)" },
  draft: { bg: "var(--brand-muted)", color: "var(--brand-muted-foreground)", dot: "var(--brand-muted-foreground)" },
  sent: { bg: "var(--brand-muted)", color: "var(--brand-secondary)", dot: "var(--brand-primary)" },
  reviewed: { bg: "rgba(30,158,106,.12)", color: "var(--brand-success)", dot: "var(--brand-success)" },
};

// 5 Dec 2026: a recording's own status "approved" means a practitioner has
// reviewed it (after "Mark as reviewed" there is nothing to approve), not that
// the result is normal, so it reads "Reviewed". A practitioner's decision on one
// exercise is a real approval: those badges pass `decision` and keep "Approved".
export default function StatusBadge({ status, label, className, decision = false }) {
  const t = useT();
  const shown = status === "approved" && !decision ? "reviewed" : status;
  const s = styles[shown] || styles.draft;
  const text = label || t(`status.${shown}`) || shown;
  return (
    // A quiet status: a dot and the label, wrapping rather than overflowing.
    <span
      className={cn("inline-flex items-center gap-1.5 text-xs font-semibold px-2 py-1 rounded-md self-start whitespace-normal sm:whitespace-nowrap", className)}
      style={{ background: s.bg, color: s.color }}
    >
      <span className="w-1.5 h-1.5 rounded-full" style={{ background: s.dot }} />
      {text}
    </span>
  );
}
