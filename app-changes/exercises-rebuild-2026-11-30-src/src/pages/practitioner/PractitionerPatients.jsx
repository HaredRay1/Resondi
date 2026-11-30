import React, { useEffect, useState, useCallback } from "react";
import { useAuth } from "@/lib/AuthContext";
import { useT, useLanguage } from "@/lib/i18n";
import { base44 } from "@/api/base44Client";
import StatusBadge from "@/components/brand/StatusBadge";
import RemovePatientButton from "@/components/practitioner/RemovePatientButton";
import StickySearchBar from "@/components/practitioner/StickySearchBar";
import { PatientRow, caseText } from "@/components/practitioner/CaseRow";
import { toDate } from "@/lib/dates";
import EmptyState from "@/components/EmptyState";
import PageSkeleton from "@/components/brand/PageSkeleton";
import PageHeader from "@/components/brand/PageHeader";
import { Users, Search } from "lucide-react";

// 30 Nov 2026: rows show the patient's initials, age and sex, how many
// recordings they have sent and when the last one came in.
export default function PractitionerPatients() {
  const { user } = useAuth();
  const t = useT();
  const { lang } = useLanguage();
  const L = caseText(lang);
  const [submissions, setSubmissions] = useState([]);
  const [patients, setPatients] = useState({});
  const [loading, setLoading] = useState(true);
  const [query, setQuery] = useState("");

  const load = useCallback(async () => {
    try {
      const subs = await base44.entities.SessionSubmission.filter({ practitioner_id: user.id }, "-created_date", 200);
      setSubmissions(subs);
      const ids = Array.from(new Set(subs.map((s) => s.patient_id).filter(Boolean)));
      // Patient profiles come from a function that verifies each patient really
      // has a case assigned to this practitioner.
      const res = await base44.functions.invoke("getCasePatientProfiles", { patientIds: ids });
      setPatients(res.data?.profiles || {});
    } catch (e) {} finally { setLoading(false); }
  }, [user]);

  useEffect(() => { load(); }, [load]);

  if (loading) return <PageSkeleton rows={4} />;

  const patientIds = Object.keys(patients);

  // Name search over the loaded caseload. The list is already here, so the term
  // narrows what is shown instead of refetching the patients.
  const needle = query.trim().toLowerCase();
  const visibleIds = needle
    ? patientIds.filter((pid) => (patients[pid]?.full_name || "").toLowerCase().includes(needle))
    : patientIds;
  const noMatches = needle.length > 0 && visibleIds.length === 0;
  const sexLabel = (sex) => t(`onboarding.sex${sex === "prefer_not_to_say" ? "Prefer" : sex.charAt(0).toUpperCase() + sex.slice(1)}`);

  return (
    <div className="space-y-4 fade-in">
      <PageHeader title={t("practitioner.myPatients")} />

      {patientIds.length > 0 && <StickySearchBar value={query} onChange={setQuery} />}

      {noMatches && <EmptyState icon={Search} description={t("practitioner.searchNoResults")} />}

      {patientIds.length === 0 ? (
        <EmptyState icon={Users} title={t("practitioner.myPatients")} description={t("practitioner.noPatientsDesc")} />
      ) : (
        <div className={noMatches ? "hidden" : "space-y-3"}>
          {visibleIds.map((pid) => {
            const p = patients[pid];
            const pSubs = submissions.filter((s) => s.patient_id === pid);
            const pendingCount = pSubs.filter((s) => s.submission_status === "pending_review").length;
            const last = pSubs[0];
            const meta = [
              p?.age != null ? (lang === "fil" ? `${p.age} taon` : `${p.age} yrs`) : null,
              p?.sex ? sexLabel(p.sex) : null,
              L.recordings(pSubs.length),
              last ? `${L.last} ${toDate(last.created_date).toLocaleDateString()}` : null,
            ].filter(Boolean).join(" · ");
            return (
              <PatientRow
                key={pid}
                to={`/practitioner/patient/${pid}`}
                name={p?.full_name || "Patient"}
                meta={meta}
                trailing={pendingCount > 0 ? <StatusBadge status="pending_review" className="w-auto justify-start whitespace-nowrap" /> : undefined}
                after={<RemovePatientButton patientName={p?.full_name || "Patient"} submissions={pSubs} onRemoved={load} />}
              />
            );
          })}
        </div>
      )}
    </div>
  );
}
