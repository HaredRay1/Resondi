import React from "react";
import { motion, useReducedMotion } from "framer-motion";
import { useT } from "@/lib/i18n";
import { enter } from "@/lib/motion";

// Practitioner review card, ported 1:1 from the design system's
// "Approved by practitioner" component. Its arrival is the subtle feedback that
// a practitioner has signed off on the plan.
// 5 Dec 2026: `reviewed` shows "Reviewed" instead of "Approved", for a recording
// that was marked as reviewed with no exercise plan to approve.
export default function ReviewCard({ practitionerName, specialization, comment, reviewed = false, className = "" }) {
  const t = useT();
  const reduced = useReducedMotion();

  return (
    <motion.div
      className={`aus-review max-w-none w-full ${className}`}
      initial={reduced ? false : { opacity: 0, y: 8 }}
      animate={{ opacity: 1, y: 0 }}
      transition={enter(reduced)}
    >
      <div className="top">
        <span className="av" aria-hidden="true" />
        <div>
          <p className="name">{practitionerName}</p>
          {specialization && <span className="spec">{specialization}</span>}
        </div>
      </div>

      <span className="badge">
        <b aria-hidden="true" />
        {t(reviewed ? "status.reviewed" : "status.approved")}
      </span>

      {comment && <p>“{comment}”</p>}
    </motion.div>
  );
}
