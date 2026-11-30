import React, { useEffect, useState, useCallback } from "react";
import { useAuth } from "@/lib/AuthContext";
import { useT, useLanguage } from "@/lib/i18n";
import { base44 } from "@/api/base44Client";
import StatusBadge from "@/components/brand/StatusBadge";
import StickySearchBar from "@/components/practitioner/StickySearchBar";
import FollowUpRequests from "@/components/practitioner/FollowUpRequests";
import { CaseRow, PatientRow, caseFlag, caseText, waitedFor } from "@/components/practitioner/CaseRow";
import { isAuthorizedFor, modeOf } from "@/lib/specialization";
import { withTimeout } from "@/lib/withTimeout";
import { toDate } from "@/lib/dates";
import { ShieldCheck, Users, Clock, AlertCircle, Search } from "lucide-react";
import PageLoader from "@/components/PageLoader";
import EmptyState from "@/components/EmptyState";
import StatusNotice from "@/components/brand/StatusNotice";
import PageHeader from "@/components/brand/PageHeader";
import SectionHeader from "@/components/brand/SectionHeader";
import StatTile from "@/components/brand/StatTile";

// 30 Nov 2026: the pending list is a triage queue. Each case shows its mode,
// site, screening flag and waiting time; flagged cases come first, then the
// ones that have waited longest.
export default function PractitionerDashboard() {
  const { user } = useAuth();
  const t = useT();
  const { lang } = useLanguage();
  const L = caseText(lang);
  const [profile, setProfile] = useState(null);
  const [sessions, setSessions] = useState([]);
  const [patients, setPatients] = useState({});
  const [results, setResults] = useState({});
  const [loading, setLoading] = useState(true);
  const [query, setQuery] = useState("");

  const load = useCallback(async () => {
    try {
      const p = await base44.entities.PractitionerProfile.filter({ created_by_id: user.id });
      setProfile(p[0] || null);
      const subs = await withTimeout(
        base44.entities.SessionSubmission.filter({ practitioner_id: user.id }, "-created_date", 200),
        "Submissions"
      );
      const loaded = await Promise.all(
        subs.map(async (sub) => {
          try {
            const s = await withTimeout(base44.entities.AuscultationSession.get(sub.session_id), "Recording");
            return { ...s, submission_status: sub.submission_status, submitted_at: sub.created_date };
          } catch (e) { return null; }
        })
      );
      const unique = loaded.filter(Boolean);
      setSessions(unique);

      // The screening result of each waiting case, for its flag. A case whose
      // result can't be read just shows "not analysed yet".
      const pending = unique.filter((s) => s.submission_status === "pending_review");
      const found = await Promise.all(pending.map(async (s) => {
        try {
          if (modeOf(s) === "heart") {
            const h = await withTimeout(base44.entities.HeartAnalysis.filter({ session_id: s.id }, "-created_date", 1), "Heart analysis", 4000);
            return [s.id, { heart: h[0] || null }];
          }
          const a = await withTimeout(base44.entities.AIAnalysis.filter({ session_id: s.id }, "-created_date", 1), "Analysis", 4000);
          return [s.id, { lung: a[0] || null }];
        } catch (e) { return [s.id, {}]; }
      }));
      setResults(Object.fromEntries(found));

      // Patient profiles come from a function that verifies each patient really
      // has a case assigned to this practitioner.
      const patientIds = [...new Set(unique.map((s) => s.patient_id).filter(Boolean))];
      // The profile lookup is a convenience: if it fails the caseload still
      // renders, using the name stamped on each submission.
      try {
        const res = await withTimeout(
          base44.functions.invoke("getCasePatientProfiles", { patientIds }),
          "Patient profiles",
          4000
        );
        setPatients(res.data?.profiles || {});
      } catch (e) {
        setPatients({});
      }
    } catch (e) {} finally { setLoading(false); }
  }, [user]);

  useEffect(() => { load(); }, [load]);

  if (loading) return <PageLoader />;

  const verified = profile?.verification_status === "verified";
  const rejected = profile?.verification_status === "rejected";

  // Cases outside this practitioner's authorized specializations are not shown.
  const scopedSessions = sessions.filter((s) => isAuthorizedFor(profile, modeOf(s)));
  const pendingSessions = scopedSessions.filter((s) => s.submission_status === "pending_review");
  const reviewedSessions = scopedSessions.filter((s) => ["approved", "disapproved", "needs_review"].includes(s.submission_status));
  const reviewedPatientIds = Array.from(new Set(reviewedSessions.map((s) => s.patient_id)));

  const nameOfSession = (s) => patients[s.patient_id]?.full_name || s.patient_name || "Patient";
  const nameOfPatient = (pid) => patients[pid]?.full_name || "Patient";
  const submittedAt = (s) => s.submitted_at || s.created_date;

  // Triage order: the strongest flag first, then the longest wait.
  const triaged = pendingSessions
    .map((s) => ({ s, flag: caseFlag({ ...s, mode: modeOf(s) }, results[s.id] || {}, L, t) }))
    .sort((a, b) => b.flag.rank - a.flag.rank || toDate(submittedAt(a.s)) - toDate(submittedAt(b.s)));
  const oldest = pendingSessions.reduce((o, s) => (!o || toDate(submittedAt(s)) < toDate(submittedAt(o)) ? s : o), null);

  // Name search across both lists. The caseload is already loaded for this
  // screen, so the term narrows what is shown rather than querying again.
  const needle = query.trim().toLowerCase();
  const isSearching = needle.length > 0;
  const matches = (name) => name.toLowerCase().includes(needle);
  const visiblePending = isSearching ? triaged.filter(({ s }) => matches(nameOfSession(s))) : triaged;
  const visiblePatients = isSearching ? reviewedPatientIds.filter((pid) => matches(nameOfPatient(pid))) : reviewedPatientIds;
  const hasCases = pendingSessions.length > 0 || reviewedPatientIds.length > 0;
  const noMatches = isSearching && visiblePending.length === 0 && visiblePatients.length === 0;

  return (
    <div className="space-y-5 fade-in">
      <PageHeader
        title={t("practitioner.greeting", { name: profile?.full_name?.split(" ").slice(-1)[0] || "Practitioner" })}
        subtitle={t("practitioner.subtitle")}
      />

      {/* Verification status. One notice says where verification stands — it used
          to take two stacked banners to say it twice. */}
      {verified ? (
        <StatusNotice
          tone="success"
          icon={ShieldCheck}
          title={profile?.specialization ? `${t("status.verified")} · ${profile.specialization}` : t("status.verified")}
          description={`${t("spec.badge")}: ${
            (profile?.specialization_types || []).length > 0
              ? profile.specialization_types.map((s) => t(`spec.${s}`)).join(" · ")
              : t("spec.unspecified")
          }`}
        />
      ) : (
        <StatusNotice
          tone={rejected ? "danger" : "warning"}
          icon={rejected ? AlertCircle : Clock}
          title={rejected ? t("practitioner.verificationRejected") : t("practitioner.verificationPending")}
          description={rejected ? t("practitioner.verificationRejectedDesc") : t("practitioner.verificationPendingDesc")}
        />
      )}

      {/* Stats */}
      <div className="grid grid-cols-3 gap-3">
        <StatTile label={t("practitioner.pendingReview")} value={pendingSessions.length} accent={pendingSessions.length > 0} />
        <StatTile label={lang === "fil" ? "Pinakamatagal na naghihintay" : "Longest wait"} value={oldest ? waitedFor(submittedAt(oldest), L) : "—"} />
        <StatTile label={t("practitioner.myPatients")} value={reviewedPatientIds.length} to="/practitioner/patients" />
      </div>

      <FollowUpRequests />

      {hasCases && (
        <StickySearchBar value={query} onChange={setQuery} />
      )}

      {noMatches && <EmptyState icon={Search} description={t("practitioner.searchNoResults")} />}

      {/* Pending submissions, in triage order. While a search is running, a
          section with no match gives way to the single "no patients match" state. */}
      <div className={isSearching && visiblePending.length === 0 ? "hidden" : undefined}>
        <SectionHeader title={t("practitioner.pendingReview")} count={visiblePending.length} className="mb-3" />
        {visiblePending.length === 0 ? (
          <EmptyState icon={Users} description={t("practitioner.noPatientsDesc")} />
        ) : (
          <div className="space-y-3">
            {visiblePending.map(({ s, flag }) => (
              <CaseRow
                key={s.id}
                to={`/practitioner/patient/${s.patient_id}`}
                name={nameOfSession(s)}
                session={{ ...s, mode: modeOf(s) }}
                site={t(`loc.${s.body_location}`)}
                flag={flag}
                waited={waitedFor(submittedAt(s), L)}
                L={L}
              />
            ))}
          </div>
        )}
      </div>

      {/* My Patients (reviewed) */}
      {visiblePatients.length > 0 && (
        <div>
          <SectionHeader title={t("practitioner.myPatients")} count={visiblePatients.length} className="mb-3" />
          <div className="space-y-3">
            {visiblePatients.map((pid) => {
              const pReviewed = reviewedSessions.filter((s) => s.patient_id === pid);
              const latest = pReviewed[0];
              return (
                <PatientRow
                  key={pid}
                  to={`/practitioner/patient/${pid}`}
                  name={nameOfPatient(pid)}
                  meta={`${L.recordings(pReviewed.length)} · ${L.last} ${toDate(latest.recording_date || latest.created_date).toLocaleDateString()}`}
                  trailing={<StatusBadge status={latest.submission_status} className="w-auto justify-start whitespace-nowrap" />}
                />
              );
            })}
          </div>
        </div>
      )}
    </div>
  );
}
