import React from "react";
import { useT } from "@/lib/i18n";
import { AlertTriangle } from "lucide-react";

// 5 Dec 2026: the device note ("record.prototypeNote" in i18n.jsx, shown on the
// Record, Full Exam, Heart Exam and guide pages) said to import the .wav from the
// memory card, although the Wi-Fi transfer page exists. i18n.jsx is too large to
// save through the code API, so the corrected wording replaces the old one here,
// matched exactly; if the i18n text is ever changed, this simply stops applying.
const DEVICE_NOTE = {
  "The Resondi device records to its own memory card and serves its own Wi-Fi page. It does not send recordings to this app automatically yet: import the .wav file from the device's memory card.":
    "The Resondi device records to its own memory card and serves its own Wi-Fi page. It does not send recordings to this app automatically yet: move them with \"Transfer from Resondi device\" over the device's Wi-Fi, or import the .wav file from its memory card.",
  "Itinatala ng Resondi device ang rekording sa sarili nitong memory card at may sarili itong Wi-Fi page. Hindi pa nito awtomatikong ipinapadala ang rekording sa app na ito — i-import ang .wav file mula sa memory card ng device.":
    "Itinatala ng Resondi device ang rekording sa sarili nitong memory card at may sarili itong Wi-Fi page. Hindi pa nito awtomatikong ipinapadala ang rekording sa app na ito: ilipat ang mga ito gamit ang \"Ilipat mula sa Resondi device\" sa Wi-Fi ng device, o i-import ang .wav file mula sa memory card nito.",
};

export default function Disclaimer({ text, icon: Icon = AlertTriangle, className = "", compact = false }) {
  const t = useT();
  const raw = text || t("app.disclaimer");
  const message = DEVICE_NOTE[raw] || raw;
  return (
    <div
      className={`flex items-start ${compact ? "gap-2 p-2.5" : "gap-3 p-4"} rounded-xl border ${className}`}
      style={{ background: "var(--brand-muted)", borderColor: "var(--brand-border)" }}
    >
      <Icon className={`${compact ? "w-4 h-4" : "w-5 h-5"} flex-shrink-0 mt-0.5`} style={{ color: "var(--brand-secondary)" }} aria-hidden="true" />
      <p className={`${compact ? "text-xs" : "text-sm"} leading-relaxed`} style={{ color: "var(--brand-secondary)" }}>
        {message}
      </p>
    </div>
  );
}
