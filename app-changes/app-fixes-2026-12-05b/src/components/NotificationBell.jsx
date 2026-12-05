import React, { useState, useEffect, useRef } from "react";
import { useNavigate } from "react-router-dom";
import { useAuth } from "@/lib/AuthContext";
import { useT, useLanguage } from "@/lib/i18n";
import { formatDateTime } from "@/lib/dates";
import { base44 } from "@/api/base44Client";
import { Bell, CheckCheck } from "lucide-react";

// 5 Dec 2026: an "approved" review alert said "Your practitioner approved your recommendation", also after
// "Mark as reviewed", where nothing was approved. It now says what is true in every case.
const REVIEWED_TITLE = {
  en: "Your practitioner reviewed your recording",
  fil: "Nasuri na ng iyong praktisyuner ang iyong rekording",
};

export default function NotificationBell() {
  const { user } = useAuth();
  const t = useT();
  const { lang } = useLanguage();
  const navigate = useNavigate();
  const [notifications, setNotifications] = useState([]);
  const [open, setOpen] = useState(false);
  const ref = useRef(null);

  const load = async () => {
    if (!user?.id) return;
    try {
      const notifs = await base44.entities.Notification.filter({ user_id: user.id }, "-created_date", 30);
      setNotifications(notifs);
    } catch {}
  };

  useEffect(() => { load(); }, [user?.id]);

  useEffect(() => {
    const interval = setInterval(load, 30000);
    return () => clearInterval(interval);
  }, [user?.id]);

  useEffect(() => {
    const handler = (e) => {
      if (ref.current && !ref.current.contains(e.target)) setOpen(false);
    };
    document.addEventListener("mousedown", handler);
    return () => document.removeEventListener("mousedown", handler);
  }, []);

  const unreadCount = notifications.filter((n) => !n.read).length;

  // Alerts store the recording's mode (and a review's outcome) rather than fixed
  // wording, so they read in whichever language the person is using; anything
  // older or unrecognised shows the text as it was stored.
  const alertTitle = (n) => {
    if (n.type === "submission" && n.mode) return t(`notif.newRecording.${n.mode}`);
    if (n.type === "review" && n.decision === "approved") return REVIEWED_TITLE[lang] || REVIEWED_TITLE.en;
    if (n.type === "review" && n.decision) return t(`notif.review.${n.decision}`);
    if (n.type === "exercise_reminder") return t("notif.exerciseReminder");
    return n.title;
  };
  const alertMessage = (n) => {
    if (n.type === "submission" && n.mode) return t(`notif.newRecordingDesc.${n.mode}`);
    if (n.type === "review" && n.mode) return t(`notif.reviewDesc.${n.mode}`);
    if (n.type === "exercise_reminder") return t("notif.exerciseReminderDesc");
    return n.message;
  };

  const handleClick = async (notif) => {
    if (!notif.read) {
      try { await base44.entities.Notification.update(notif.id, { read: true }); } catch {}
    }
    setOpen(false);
    if (notif.type === "review" && notif.related_id) {
      navigate(`/patient/session/${notif.related_id}`);
    } else if (notif.type === "submission") {
      navigate("/practitioner/patients");
    }
    load();
  };

  const handleMarkAll = async () => {
    const unread = notifications.filter((n) => !n.read);
    if (unread.length === 0) return;
    try {
      await base44.entities.Notification.bulkUpdate(unread.map((n) => ({ id: n.id, read: true })));
    } catch {}
    load();
  };

  return (
    <div className="relative" ref={ref}>
      <button
        onClick={() => setOpen(!open)}
        className="btn-icon-ghost relative"
        style={{ width: 42, height: 42 }}
        aria-label={t("notif.title")}
      >
        <Bell className="w-5 h-5" strokeWidth={1.8} />
        {unreadCount > 0 && (
          <span
            className="absolute -top-1 -right-1 min-w-[18px] h-[18px] px-1 rounded-full flex items-center justify-center text-[10px] font-extrabold"
            style={{ background: "var(--brand-primary)", color: "var(--brand-on-primary)" }}
          >
            {unreadCount > 9 ? "9+" : unreadCount}
          </span>
        )}
      </button>

      {open && (
        // Phone: a full-width panel under the header; anchoring it to the bell
        // would push it past the left edge of a narrow screen.
        <div
          className="fixed left-3 right-3 top-[4.5rem] z-50 flex max-h-[calc(100dvh-5.75rem)] flex-col overflow-hidden rounded-2xl border shadow-lg sm:absolute sm:left-auto sm:right-0 sm:top-12 sm:max-h-[26rem] sm:w-80"
          style={{ background: "var(--brand-surface)", borderColor: "var(--brand-border)", boxShadow: "var(--brand-shadow-lg)" }}
        >
          <div className="flex items-center justify-between p-3 border-b" style={{ borderColor: "var(--brand-border)" }}>
            <p className="font-extrabold text-sm" style={{ color: "var(--brand-text)" }}>{t("notif.title")}</p>
            {unreadCount > 0 && (
              <button onClick={handleMarkAll} className="text-xs font-bold flex items-center gap-1" style={{ color: "var(--brand-primary)" }}>
                <CheckCheck className="w-3.5 h-3.5" /> {t("notif.markAll")}
              </button>
            )}
          </div>
          <div className="min-h-0 flex-1 overflow-y-auto sm:max-h-80">
            {notifications.length === 0 ? (
              <p className="text-sm text-center py-8" style={{ color: "var(--brand-muted-foreground)" }}>{t("notif.empty")}</p>
            ) : (
              notifications.map((n) => (
                <button
                  key={n.id}
                  onClick={() => handleClick(n)}
                  className="w-full text-left p-3 border-b flex gap-2.5 transition-colors"
                  style={{
                    borderColor: "var(--brand-border)",
                    background: n.read ? "transparent" : "var(--brand-muted)",
                  }}
                >
                  <span className="w-2 flex-shrink-0">
                    {!n.read && <span className="block w-2 h-2 rounded-full mt-1.5" style={{ background: "var(--brand-primary)" }} />}
                  </span>
                  <div className="flex-1 min-w-0">
                    <p className="text-sm font-bold" style={{ color: "var(--brand-text)" }}>{alertTitle(n)}</p>
                    {alertMessage(n) && <p className="text-xs mt-0.5" style={{ color: "var(--brand-muted-foreground)" }}>{alertMessage(n)}</p>}
                    <p className="text-xs mt-1" style={{ color: "var(--brand-muted-foreground)" }}>{formatDateTime(n.created_date)}</p>
                  </div>
                </button>
              ))
            )}
          </div>
        </div>
      )}
    </div>
  );
}