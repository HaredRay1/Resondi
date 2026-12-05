import React, { useState } from "react";
import { useT, useLanguage } from "@/lib/i18n";
import { Download, Loader2 } from "lucide-react";
import { jsPDF } from "jspdf";
import { getExerciseHowTo } from "@/lib/exerciseGuidelines";
import { stripHtml } from "@/lib/textUtils";
import { isEarlierModel, earlierModelText } from "@/components/EarlierModelNote";

export default function ExportPdfButton({ profile, sessions, analyses, recommendations, className = "" }) {
  const t = useT();
  const { lang } = useLanguage();
  const [exporting, setExporting] = useState(false);

  const handleExport = async () => {
    if (exporting || !sessions || sessions.length === 0) return;
    setExporting(true);
    try {
      const doc = new jsPDF({ unit: "pt", format: "a4" });
      const pageW = doc.internal.pageSize.getWidth();
      const pageH = doc.internal.pageSize.getHeight();
      const margin = 48;
      const contentW = pageW - margin * 2;
      let y = margin;

      const ensureSpace = (needed) => {
        if (y + needed > pageH - margin - 60) {
          doc.addPage();
          y = margin;
        }
      };

      const wrapped = (text, fontSize, lineHeight, indent = 0) => {
        doc.setFontSize(fontSize);
        const lines = doc.splitTextToSize(String(text), contentW - indent);
        lines.forEach((line) => {
          ensureSpace(lineHeight);
          doc.text(line, margin + indent, y);
          y += lineHeight;
        });
      };

      const label = (text, fontSize, lineHeight) => {
        ensureSpace(lineHeight);
        doc.setFontSize(fontSize);
        doc.text(text, margin, y);
        y += lineHeight;
      };

      // ── Header ──
      doc.setFont("helvetica", "bold");
      doc.setFontSize(22);
      doc.setTextColor(233, 30, 118);
      label("Resondi", 22, 26);

      doc.setFont("helvetica", "bold");
      doc.setFontSize(14);
      doc.setTextColor(42, 26, 34);
      label(t("pdf.title"), 14, 20);

      y += 4;
      doc.setDrawColor(243, 211, 225);
      doc.setLineWidth(1);
      doc.line(margin, y, pageW - margin, y);
      y += 16;

      // ── Patient info ──
      doc.setFont("helvetica", "bold");
      doc.setFontSize(11);
      doc.setTextColor(176, 18, 89);
      label(t("pdf.patientInfo"), 11, 16);

      doc.setFont("helvetica", "normal");
      doc.setFontSize(10);
      doc.setTextColor(42, 26, 34);
      const patientName = profile?.full_name || "—";
      const dob = profile?.date_of_birth || "—";
      const age = profile?.age != null ? String(profile.age) : "—";
      const sex = profile?.sex || "—";
      const bloodType = profile?.blood_type || "—";
      wrapped(`${t("pdf.name")}: ${patientName}`, 10, 14);
      wrapped(`${t("pdf.dob")}: ${dob}   ·   ${t("pdf.age")}: ${age}   ·   ${t("pdf.sex")}: ${sex}   ·   ${t("pdf.bloodType")}: ${bloodType}`, 10, 14);
      wrapped(`${t("pdf.generatedOn")}: ${new Date().toLocaleString()}`, 10, 14);
      y += 8;

      doc.setDrawColor(243, 211, 225);
      doc.setLineWidth(0.5);
      doc.line(margin, y, pageW - margin, y);
      y += 16;

      // ── Sessions ──
      sessions.forEach((s, idx) => {
        const analysis = analyses[s.id];
        const rec = recommendations[s.id];

        ensureSpace(30);
        doc.setFont("helvetica", "bold");
        doc.setFontSize(13);
        doc.setTextColor(233, 30, 118);
        label(`${t("pdf.session")} ${idx + 1}`, 13, 18);

        doc.setFont("helvetica", "normal");
        doc.setFontSize(10);
        doc.setTextColor(42, 26, 34);
        const dateStr = new Date(s.recording_date || s.created_date).toLocaleString();
        wrapped(`${t("pdf.date")}: ${dateStr}`, 10, 14);
        wrapped(`${t("pdf.location")}: ${s.body_location ? (t(`loc.${s.body_location}`) || s.body_location) : "—"}`, 10, 14);
        wrapped(`${t("pdf.status")}: ${s.submission_status ? (t(`status.${s.submission_status === "approved" ? "reviewed" : s.submission_status}`) || s.submission_status) : "—"}`, 10, 14);
        if (s.symptoms) wrapped(`${t("pdf.symptoms")}: ${stripHtml(s.symptoms)}`, 10, 14);
        y += 4;

        // AI Analysis
        if (analysis) {
          ensureSpace(16);
          doc.setFont("helvetica", "bold");
          doc.setFontSize(11);
          doc.setTextColor(176, 18, 89);
          label(t("pdf.aiAnalysis"), 11, 16);
          doc.setFont("helvetica", "normal");
          doc.setFontSize(10);
          doc.setTextColor(42, 26, 34);
          wrapped(`${t("pdf.classification")}: ${analysis.classification ? (t(`class.${analysis.classification}`) || analysis.classification) : "—"}`, 10, 14);
          // Results from the withdrawn model say so on paper as well as on screen.
          if (isEarlierModel(analysis)) {
            doc.setFont("helvetica", "italic");
            wrapped(earlierModelText(lang), 9, 12, 16);
            doc.setFont("helvetica", "normal");
          }
          if (analysis.summary) {
            wrapped(`${t("pdf.summary")}:`, 10, 14);
            wrapped(analysis.summary, 10, 14, 16);
          }
          y += 4;
        }

        // Recommendation
        if (rec) {
          ensureSpace(16);
          doc.setFont("helvetica", "bold");
          doc.setFontSize(11);
          doc.setTextColor(176, 18, 89);
          label(t("pdf.recommendation"), 11, 16);
          doc.setFont("helvetica", "normal");
          doc.setFontSize(10);
          doc.setTextColor(42, 26, 34);
          wrapped(rec.recommendation || "—", 10, 14, 16);
          y += 2;

          // 5 Dec 2026: only the exercises the practitioner approved go on paper.
          const exercises = (Array.isArray(rec.exercises) ? rec.exercises : []).filter((ex) => ex?.status === "approved");
          if (exercises.length) {
            ensureSpace(16);
            doc.setFont("helvetica", "bold");
            doc.setFontSize(10);
            doc.setTextColor(176, 18, 89);
            label(t("ai.exercises"), 10, 15);
            doc.setTextColor(42, 26, 34);
            exercises.forEach((ex, i) => {
              doc.setFont("helvetica", "bold");
              wrapped(`${i + 1}. ${ex.name || "—"}`, 10, 14, 16);
              doc.setFont("helvetica", "normal");
              if (ex.description) wrapped(ex.description, 10, 14, 28);
              const howTo = getExerciseHowTo(ex.name);
              if (howTo) wrapped(howTo, 9, 12, 28);
            });
            doc.setFont("helvetica", "normal");
          }
          y += 4;
        }

        y += 6;
        ensureSpace(10);
        doc.setDrawColor(243, 211, 225);
        doc.setLineWidth(0.5);
        doc.line(margin, y, pageW - margin, y);
        y += 16;
      });

      // ── Footer disclaimer on every page ──
      const pageCount = doc.internal.getNumberOfPages();
      for (let i = 1; i <= pageCount; i++) {
        doc.setPage(i);
        doc.setFont("helvetica", "italic");
        doc.setFontSize(8);
        doc.setTextColor(138, 111, 121);
        const footerLines = doc.splitTextToSize(t("pdf.disclaimer"), contentW);
        let fy = pageH - margin - footerLines.length * 10 + 8;
        footerLines.forEach((line) => {
          doc.text(line, margin, fy);
          fy += 10;
        });
      }

      const fileName = `resondi-history-${new Date().toISOString().slice(0, 10)}.pdf`;
      doc.save(fileName);
    } catch (e) {
      // bubble
    } finally {
      setExporting(false);
    }
  };

  return (
    <button
      onClick={handleExport}
      disabled={exporting || !sessions || sessions.length === 0}
      className={`btn-outline justify-center ${className}`}
    >
      {exporting ? <Loader2 className="w-4 h-4 animate-spin" /> : <Download className="w-4 h-4" />}
      {exporting ? t("patient.exporting") : t("patient.exportPdf")}
    </button>
  );
}