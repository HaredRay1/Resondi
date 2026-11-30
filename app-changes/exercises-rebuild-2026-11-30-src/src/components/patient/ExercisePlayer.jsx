import React, { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { base44 } from "@/api/base44Client";
import { useAuth } from "@/lib/AuthContext";
import { useLanguage } from "@/lib/i18n";
import ExerciseFigure from "@/components/patient/ExerciseFigure";
import {
  findExercise, exName, exText, figureFor, previewSegment,
  READINESS, STOP_SIGNS, EFFORT_TEXT,
} from "@/lib/exerciseLibrary";
import { Play, Pause, Square, Check, RotateCcw, Volume2, VolumeX, AlertTriangle, HeartPulse } from "lucide-react";

// Guided exercise session (rebuilt 30 Nov 2026). Runs the exercise's own
// program from src/lib/exerciseLibrary.js: paced breaths for breathing
// techniques, timed intervals for walking and jogging, counted repetitions for
// warm-ups. The clock is worked out from timestamps, so the session stays right
// when the phone locks or the tab is in the background.

const TEXT = {
  en: {
    stage: { warmup: "Warm-up", main: "Main part", cooldown: "Cool-down", control: "Breathing control", expansion: "Deep breaths", huff: "Huff", rest: "Rest" },
    cue: {
      in: "Breathe in through your nose", hold: "Hold gently", huff: "Huff: breathe out fast, mouth open",
      out_purse: "Breathe out slowly through pursed lips", out_open: "Breathe out gently", out_nose: "Breathe out gently",
    },
    move: { walk: "Walk", brisk: "Brisk walk", jog: "Jog", march: "March on the spot", rest: "Rest" },
    reps: { armCircles: "Arm circles", shoulderRolls: "Shoulder rolls", fwd: "forwards", back: "backwards" },
    say: {
      walk: (s) => `Walk for ${s}`, brisk: (s) => `Brisk walk for ${s}`, jog: (s) => `Jog gently for ${s}`,
      march: (s) => `March on the spot for ${s}`, rest: (s) => `Rest for ${s}`,
      reps: (name, n, d) => `${name} ${d}, ${n} times`, halfway: "Halfway", done: "Well done. Session complete.",
      control: "Breathing control", expansion: "Three deep breaths", huff: "Huff",
    },
    secs: (n) => (n >= 60 ? `${Math.round(n / 60)} minute${Math.round(n / 60) === 1 ? "" : "s"}` : `${n} seconds`),
    of: (a, b) => `${a} of ${b}`,
    breathN: (a, b) => `Breath ${a} of ${b}`,
    next: "Next",
    effortWord: { easy: "easy pace", moderate: "brisker" },
    left: "left",
    total: "Total",
    minutes: "min",
    before: "Before you start, tick anything you have right now",
    fine: "None of these, start",
    notToday: "Please don't exercise today",
    notTodayBody: "Rest, and tell your practitioner. If you have chest pain that doesn't go away, severe breathlessness or you faint, call 911 now.",
    prepCardio: "Wear supportive shoes, have water nearby and use a clear, flat space.",
    prepWheeze: "If you have a reliever inhaler, keep it with you and use it as your doctor told you.",
    stopIf: "Stop at once if you get",
    getReady: "Get ready",
    pause: "Pause", resume: "Resume", end: "End", unwell: "I don't feel well",
    sound: "Sound", soundOn: "Turn voice and sound off", soundOff: "Turn voice and sound on",
    paused: "Paused",
    doneTitle: "Session complete",
    saved: "Saved to your progress.",
    saveFailed: "Couldn't save this session. Check your connection and try again.",
    retry: "Try again",
    time: "Time", breaths: "Breaths", rounds: "Jog rounds", reps2: "Repetitions",
    rate: "How hard did that feel?",
    rateHint: "0 is resting, 10 is the hardest you can imagine",
    rateLabels: { 0: "Rest", 3: "Moderate", 5: "Hard", 7: "Very hard", 10: "Max" },
    rateHigh: "That was harder than this plan aims for. Next time go slower, and tell your practitioner.",
    rateLow: "That felt easy. Keep to the plan, and ask your practitioner before doing more.",
    rateOk: "That is the effort this plan aims for.",
    again: "Do it again", close: "Close",
    stoppedTitle: "Session ended early",
    stoppedBody: "It is saved as not finished. Rest, and try the full session another time.",
    unwellTitle: "Stop and rest now",
    unwellBody: "Sit down and breathe slowly. If chest pain lasts more than a few minutes, you faint, or you can't catch your breath, call 911 now. Tell your practitioner what happened before exercising again.",
    noProgram: "This exercise has no guided session. Follow your practitioner's instructions.",
  },
  fil: {
    stage: { warmup: "Pag-iinit", main: "Pangunahing bahagi", cooldown: "Pagpapalamig", control: "Kontroladong paghinga", expansion: "Malalim na hinga", huff: "Huff", rest: "Pahinga" },
    cue: {
      in: "Huminga papasok sa ilong", hold: "Pigilan nang marahan", huff: "Huff: ilabas nang mabilis, bukas ang bibig",
      out_purse: "Dahan-dahang ilabas sa nakatikom na labi", out_open: "Ilabas nang marahan", out_nose: "Ilabas nang marahan",
    },
    move: { walk: "Maglakad", brisk: "Mabilis na lakad", jog: "Mag-jog", march: "Magmartsa sa puwesto", rest: "Magpahinga" },
    reps: { armCircles: "Pag-ikot ng braso", shoulderRolls: "Pag-ikot ng balikat", fwd: "pasulong", back: "pabalik" },
    say: {
      walk: (s) => `Maglakad nang ${s}`, brisk: (s) => `Mabilis na lakad nang ${s}`, jog: (s) => `Mag-jog nang marahan nang ${s}`,
      march: (s) => `Magmartsa sa puwesto nang ${s}`, rest: (s) => `Magpahinga nang ${s}`,
      reps: (name, n, d) => `${name} ${d}, ${n} beses`, halfway: "Kalahati na", done: "Magaling. Tapos na ang sesyon.",
      control: "Kontroladong paghinga", expansion: "Tatlong malalim na hinga", huff: "Huff",
    },
    secs: (n) => (n >= 60 ? `${Math.round(n / 60)} minuto` : `${n} segundo`),
    of: (a, b) => `${a} sa ${b}`,
    breathN: (a, b) => `Hinga ${a} sa ${b}`,
    next: "Susunod",
    effortWord: { easy: "magaan", moderate: "mas mabilis" },
    left: "natitira",
    total: "Kabuuan",
    minutes: "min",
    before: "Bago magsimula, i-tsek kung mayroon ka nito ngayon",
    fine: "Wala sa mga ito, simulan",
    notToday: "Huwag munang mag-ehersisyo ngayong araw",
    notTodayBody: "Magpahinga, at sabihin sa iyong praktisyuner. Kung may pananakit ng dibdib na hindi nawawala, matinding hirap sa paghinga o nahimatay ka, tumawag sa 911 ngayon.",
    prepCardio: "Magsuot ng maayos na sapatos, maghanda ng tubig at gumamit ng maluwag at patag na lugar.",
    prepWheeze: "Kung may reliever inhaler ka, dalhin ito at gamitin ayon sa bilin ng iyong doktor.",
    stopIf: "Tumigil agad kung makaranas ng",
    getReady: "Maghanda",
    pause: "I-pause", resume: "Ituloy", end: "Tapusin", unwell: "Masama ang pakiramdam ko",
    sound: "Tunog", soundOn: "Patayin ang boses at tunog", soundOff: "Buksan ang boses at tunog",
    paused: "Naka-pause",
    doneTitle: "Tapos na ang sesyon",
    saved: "Nai-save sa iyong progreso.",
    saveFailed: "Hindi ma-save ang sesyon. Suriin ang koneksyon at subukang muli.",
    retry: "Subukang muli",
    time: "Oras", breaths: "Hinga", rounds: "Ikot ng jog", reps2: "Ulit",
    rate: "Gaano kahirap ang naramdaman mo?",
    rateHint: "0 ay nagpapahinga, 10 ay pinakamahirap na maiisip mo",
    rateLabels: { 0: "Pahinga", 3: "Katamtaman", 5: "Mahirap", 7: "Napakahirap", 10: "Pinakamahirap" },
    rateHigh: "Mas mahirap iyon kaysa sa layunin ng planong ito. Sa susunod, bagalan, at sabihin sa iyong praktisyuner.",
    rateLow: "Magaan iyon. Sundin ang plano, at magtanong sa iyong praktisyuner bago dagdagan.",
    rateOk: "Iyan ang hirap na layunin ng planong ito.",
    again: "Ulitin", close: "Isara",
    stoppedTitle: "Maagang natapos ang sesyon",
    stoppedBody: "Nai-save ito bilang hindi tapos. Magpahinga, at subukan ang buong sesyon sa ibang pagkakataon.",
    unwellTitle: "Tumigil at magpahinga ngayon",
    unwellBody: "Umupo at huminga nang dahan-dahan. Kung ang pananakit ng dibdib ay tumagal nang higit sa ilang minuto, nahimatay ka, o hindi ka makahinga, tumawag sa 911 ngayon. Sabihin sa iyong praktisyuner ang nangyari bago muling mag-ehersisyo.",
    noProgram: "Walang gabay na sesyon ang ehersisyong ito. Sundin ang tagubilin ng iyong praktisyuner.",
  },
};

const SOUND_KEY = "resondi_exercise_sound";
const readSound = () => { try { return localStorage.getItem(SOUND_KEY) !== "off"; } catch { return true; } };
const writeSound = (on) => { try { localStorage.setItem(SOUND_KEY, on ? "on" : "off"); } catch { /* private mode */ } };
const fmt = (s) => { const v = Math.max(0, Math.round(s)); return `${Math.floor(v / 60)}:${String(v % 60).padStart(2, "0")}`; };

// Short tones and spoken cues. Both fail quietly where the browser blocks them.
function useCues(lang) {
  const ctxRef = useRef(null);
  const tone = useCallback((freq = 660, ms = 120, gain = 0.06) => {
    try {
      const Ctx = window.AudioContext || window.webkitAudioContext;
      if (!Ctx) return;
      if (!ctxRef.current) ctxRef.current = new Ctx();
      const ctx = ctxRef.current;
      if (ctx.state === "suspended") ctx.resume();
      const o = ctx.createOscillator();
      const g = ctx.createGain();
      o.type = "sine";
      o.frequency.value = freq;
      g.gain.setValueAtTime(0.0001, ctx.currentTime);
      g.gain.exponentialRampToValueAtTime(gain, ctx.currentTime + 0.015);
      g.gain.exponentialRampToValueAtTime(0.0001, ctx.currentTime + ms / 1000);
      o.connect(g); g.connect(ctx.destination);
      o.start(); o.stop(ctx.currentTime + ms / 1000 + 0.02);
    } catch { /* no audio */ }
  }, []);
  const speak = useCallback((text) => {
    try {
      if (!("speechSynthesis" in window) || !text) return;
      window.speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(text);
      u.lang = lang === "fil" ? "fil-PH" : "en-US";
      u.rate = 0.95;
      window.speechSynthesis.speak(u);
    } catch { /* no speech */ }
  }, [lang]);
  const stopAll = useCallback(() => {
    try { window.speechSynthesis?.cancel(); } catch { /* ignore */ }
  }, []);
  useEffect(() => () => {
    stopAll();
    try { ctxRef.current?.close(); } catch { /* ignore */ }
  }, [stopAll]);
  return { tone, speak, stopAll };
}

// Keeps the screen awake during a session where the browser allows it.
function useWakeLock(on) {
  useEffect(() => {
    if (!on || !("wakeLock" in navigator)) return undefined;
    let lock = null;
    let cancelled = false;
    const get = async () => {
      try { lock = await navigator.wakeLock.request("screen"); } catch { /* denied */ }
      if (cancelled) { try { lock?.release(); } catch { /* ignore */ } }
    };
    const onVis = () => { if (document.visibilityState === "visible") get(); };
    get();
    document.addEventListener("visibilitychange", onVis);
    return () => {
      cancelled = true;
      document.removeEventListener("visibilitychange", onVis);
      try { lock?.release(); } catch { /* ignore */ }
    };
  }, [on]);
}

// Consecutive segments of the same kind merge into one block on the timeline.
function timelineBlocks(segs) {
  const blocks = [];
  segs.forEach((g) => {
    const tag = g.t === "move" ? `m-${g.move}-${g.effort}` : g.t === "reps" ? `r-${g.move}-${g.dir}` : `b-${g.stage}`;
    const lastB = blocks[blocks.length - 1];
    if (lastB && lastB.tag === tag) lastB.sec += g.sec;
    else blocks.push({ tag, sec: g.sec, effort: g.t === "move" ? g.effort : g.t === "reps" ? "easy" : g.stage === "expansion" || g.stage === "huff" ? "moderate" : "breath" });
  });
  return blocks;
}

const BLOCK_STYLE = {
  rest: { background: "var(--brand-border)" },
  breath: { background: "color-mix(in srgb, var(--brand-primary) 30%, transparent)" },
  easy: { background: "color-mix(in srgb, var(--brand-primary) 35%, transparent)" },
  moderate: { background: "color-mix(in srgb, var(--brand-primary) 65%, transparent)" },
  hard: { background: "var(--brand-primary)" },
};

export default function ExercisePlayer({ exKey, exerciseName, sessionId, classification, onClose, onSaved }) {
  const { user } = useAuth();
  const { lang } = useLanguage();
  const T = TEXT[lang] || TEXT.en;
  const ex = useMemo(() => findExercise(exKey, exerciseName), [exKey, exerciseName]);
  const segs = useMemo(() => {
    let at = 0;
    return (ex?.program || []).map((g) => { const s = { ...g, at }; at += g.sec; return s; });
  }, [ex]);
  const total = segs.reduce((s, g) => s + g.sec, 0);
  const blocks = useMemo(() => timelineBlocks(segs), [segs]);
  const isCardio = ex && ex.kind === "cardio";
  const wheezy = /wheez/.test(String(classification || ""));

  const [mode, setMode] = useState("ready"); // ready | countdown | running | paused | done | stopped | unwell
  const [checks, setChecks] = useState({});
  const [countdown, setCountdown] = useState(5);
  const [elapsed, setElapsed] = useState(0);
  const [idx, setIdx] = useState(0);
  const [breathCue, setBreathCue] = useState(null);
  const [sound, setSound] = useState(readSound);
  const [saveState, setSaveState] = useState("idle"); // idle | saving | saved | failed
  const [rating, setRating] = useState(null);
  const recordRef = useRef(null);
  const startRef = useRef(0);
  const pausedAtRef = useRef(0);
  const pausedRef = useRef(false);
  const pausedTotalRef = useRef(0);
  const idxRef = useRef(-1);
  const spokenRef = useRef({});
  const resultRef = useRef(null);
  const finishedRef = useRef(false);
  const pendingRatingRef = useRef(null);
  const { tone, speak, stopAll } = useCues(lang);
  useWakeLock(mode === "running" || mode === "countdown" || mode === "paused");

  const anyCheck = Object.values(checks).some(Boolean);
  const seg = segs[idx];

  const counted = useCallback((upTo) => {
    let n = 0;
    for (let i = 0; i < upTo && i < segs.length; i++) {
      const g = segs[i];
      if (ex.kind === "breathing" && g.t === "breath" && (g.cue === "out" || g.cue === "huff")) n += 1;
      else if (g.t === "move" && g.move === "jog") n += 1;
      else if (g.t === "reps") n += g.reps;
    }
    return n;
  }, [segs, ex]);

  const announce = useCallback((i) => {
    const g = segs[i];
    if (!g || !sound) return;
    const prev = segs[i - 1];
    if (g.t === "breath") {
      tone(g.cue === "in" ? 700 : g.cue === "hold" ? 560 : g.cue === "huff" ? 500 : 440, g.cue === "huff" ? 90 : 140);
      if ((!prev || prev.stage !== g.stage) && T.say[g.stage]) speak(T.say[g.stage]);
    } else if (g.t === "move") {
      speak(T.say[g.move](T.secs(g.sec)));
      try { navigator.vibrate?.(80); } catch { /* ignore */ }
    } else if (g.t === "reps") {
      speak(T.say.reps(T.reps[g.move], g.reps, T.reps[g.dir]));
    }
  }, [segs, sound, tone, speak, T]);

  const save = useCallback(async (completed, dur) => {
    if (!user) return;
    setSaveState("saving");
    try {
      const rec = await base44.entities.ExerciseSession.create({
        patient_id: user.id,
        session_id: sessionId,
        // An older plan keeps the name its practitioner approved.
        exercise_name: (ex?.legacy && exerciseName) || ex?.name.en || exerciseName,
        exercise_key: ex?.key,
        classification: classification || "undetermined",
        duration_seconds: Math.round(dur),
        reps_completed: resultRef.current?.count || 0,
        status: completed ? "completed" : "in_progress",
        ...(completed ? { completed_at: new Date().toISOString() } : {}),
      });
      recordRef.current = rec;
      setSaveState("saved");
      // A rating tapped while the session was still saving is added now.
      if (pendingRatingRef.current != null && rec?.id) {
        base44.entities.ExerciseSession.update(rec.id, { effort_rating: pendingRatingRef.current }).catch(() => {});
      }
      onSaved?.(rec);
    } catch (e) {
      setSaveState("failed");
    }
  }, [user, sessionId, ex, exerciseName, classification, onSaved]);

  const finish = useCallback((how) => {
    // The clock ticks every 100 ms; only the first end of a session counts.
    if (finishedRef.current) return;
    finishedRef.current = true;
    const pausedNow = pausedRef.current ? Date.now() - pausedAtRef.current : 0;
    pausedRef.current = false;
    const dur = Math.min(total, Math.max(0, (Date.now() - startRef.current - pausedTotalRef.current - pausedNow) / 1000));
    resultRef.current = { dur, count: how === "done" ? counted(segs.length) : counted(idxRef.current) };
    stopAll();
    setElapsed(dur);
    setBreathCue(null);
    setMode(how);
    if (how === "done") {
      if (sound) { tone(880, 160); setTimeout(() => speak(T.say.done), 200); }
      save(true, dur);
    } else if (how === "stopped") {
      save(false, dur);
    }
    // "unwell": nothing is saved, so the patient is not asked to "finish" it later.
  }, [total, counted, segs.length, stopAll, sound, tone, speak, T, save]);

  // Lead-in 5-4-3-2-1.
  useEffect(() => {
    if (mode !== "countdown") return undefined;
    if (countdown <= 0) {
      startRef.current = Date.now();
      pausedTotalRef.current = 0;
      idxRef.current = -1;
      spokenRef.current = {};
      finishedRef.current = false;
      setMode("running");
      return undefined;
    }
    if (sound) tone(520, 90, 0.04);
    const to = setTimeout(() => setCountdown((c) => c - 1), 1000);
    return () => clearTimeout(to);
  }, [mode, countdown, sound, tone]);

  // The clock.
  useEffect(() => {
    if (mode !== "running") return undefined;
    const tick = () => {
      if (finishedRef.current) return;
      const el = (Date.now() - startRef.current - pausedTotalRef.current) / 1000;
      if (el >= total) { finish("done"); return; }
      let i = idxRef.current < 0 ? 0 : idxRef.current;
      while (i < segs.length - 1 && el >= segs[i].at + segs[i].sec) i += 1;
      if (i !== idxRef.current) {
        idxRef.current = i;
        setIdx(i);
        const g = segs[i];
        setBreathCue(g.t === "breath"
          ? { cue: g.cue, how: g.how, dur: g.sec, start: performance.now() - (el - g.at) * 1000 }
          : null);
        announce(i);
      }
      const g = segs[i];
      if (g && g.t !== "breath" && sound) {
        const left = g.at + g.sec - el;
        const spoken = spokenRef.current;
        if (g.sec >= 120 && !spoken[`h${i}`] && el - g.at >= g.sec / 2) { spoken[`h${i}`] = 1; speak(T.say.halfway); }
        [3, 2, 1].forEach((n) => {
          if (g.sec >= 15 && !spoken[`c${i}-${n}`] && left <= n && left > n - 1) { spoken[`c${i}-${n}`] = 1; tone(n === 1 ? 780 : 620, 90, 0.05); }
        });
      }
      setElapsed(el);
    };
    tick();
    const iv = setInterval(tick, 100);
    return () => clearInterval(iv);
  }, [mode, segs, total, finish, announce, sound, speak, tone, T]);

  const begin = () => {
    // Unlocks audio on iOS: sounds must start from a tap.
    if (sound) tone(520, 60, 0.02);
    setIdx(0);
    setElapsed(0);
    setRating(null);
    setSaveState("idle");
    recordRef.current = null;
    pendingRatingRef.current = null;
    setCountdown(5);
    setMode("countdown");
  };

  const pause = () => {
    pausedAtRef.current = Date.now();
    pausedRef.current = true;
    stopAll();
    setMode("paused");
  };
  const resume = () => {
    pausedTotalRef.current += Date.now() - pausedAtRef.current;
    pausedRef.current = false;
    const el = (Date.now() - startRef.current - pausedTotalRef.current) / 1000;
    const g = segs[idxRef.current];
    if (g?.t === "breath") setBreathCue({ cue: g.cue, how: g.how, dur: g.sec, start: performance.now() - (el - g.at) * 1000 });
    setMode("running");
  };

  const toggleSound = () => {
    const next = !sound;
    setSound(next);
    writeSound(next);
    if (!next) stopAll();
  };

  const rate = async (n) => {
    setRating(n);
    const rec = recordRef.current;
    if (!rec?.id) { pendingRatingRef.current = n; return; }
    try { await base44.entities.ExerciseSession.update(rec.id, { effort_rating: n }); } catch { /* the session itself is saved */ }
  };

  if (!ex) {
    return (
      <div className="mt-2 p-4 rounded-2xl border text-sm" style={{ background: "var(--brand-muted)", borderColor: "var(--brand-border)", color: "var(--brand-secondary)" }}>
        {T.noProgram}
        <div className="mt-3"><button onClick={onClose} className="btn-outline">{T.close}</button></div>
      </div>
    );
  }

  // An older plan keeps the name its practitioner approved.
  const name = ex.legacy && exerciseName ? exerciseName : exName(ex, lang);
  const shell = "mt-2 p-4 sm:p-5 rounded-2xl border fade-in";
  const shellStyle = { background: "var(--brand-muted)", borderColor: "var(--brand-border)" };
  const hasJog = segs.some((x) => x.t === "move" && x.move === "jog");
  // Walking and marching have no rounds to count, so only the time is shown.
  const resultCountLabel = ex.kind === "breathing" ? T.breaths : isCardio ? (hasJog ? T.rounds : null) : T.reps2;

  // ------------------------------------------------------------ ready
  if (mode === "ready") {
    const pv = previewSegment(ex);
    return (
      <div className={shell} style={shellStyle}>
        <div className="flex items-start gap-4">
          <ExerciseFigure
            variant={figureFor(ex, pv)} active hands={ex.key === "diaphragmatic" ? "belly" : "lap"}
            dir={pv?.dir} travel={!!pv?.travel} className="w-28 h-28 flex-shrink-0"
          />
          <div className="min-w-0">
            <p className="text-sm font-bold" style={{ color: "var(--brand-text)" }}>{name}</p>
            {!ex.legacy && <p className="text-xs mt-0.5" style={{ color: "var(--brand-muted-foreground)" }}>{exText(ex.summary, lang)}</p>}
            <p className="text-xs mt-1 tabular-nums" style={{ color: "var(--brand-secondary)" }}>{T.total} {fmt(total)}</p>
          </div>
        </div>

        <fieldset className="mt-4">
          <legend className="text-xs font-semibold mb-2" style={{ color: "var(--brand-text)" }}>{T.before}</legend>
          <div className="space-y-1.5">
            {(READINESS[lang] || READINESS.en).map((r, i) => (
              <label key={i} className="flex items-center gap-2.5 text-sm p-2 rounded-lg cursor-pointer" style={{ background: "var(--brand-surface)", color: "var(--brand-text)" }}>
                <input type="checkbox" checked={!!checks[i]} onChange={(e) => setChecks((c) => ({ ...c, [i]: e.target.checked }))} className="w-4 h-4 accent-[var(--brand-primary)]" />
                {r}
              </label>
            ))}
          </div>
        </fieldset>

        {anyCheck ? (
          <div className="mt-3 p-3 rounded-xl flex gap-2.5" role="alert" style={{ background: "rgba(216,70,43,.08)" }}>
            <AlertTriangle className="w-4 h-4 flex-shrink-0 mt-0.5" style={{ color: "var(--brand-destructive)" }} />
            <div>
              <p className="text-sm font-semibold" style={{ color: "var(--brand-text)" }}>{T.notToday}</p>
              <p className="text-xs mt-1 leading-relaxed" style={{ color: "var(--brand-text)" }}>{T.notTodayBody}</p>
            </div>
          </div>
        ) : (
          <div className="mt-3 space-y-1">
            {isCardio && <p className="text-xs" style={{ color: "var(--brand-muted-foreground)" }}>{T.prepCardio}</p>}
            {wheezy && <p className="text-xs" style={{ color: "var(--brand-muted-foreground)" }}>{T.prepWheeze}</p>}
            <p className="text-xs" style={{ color: "var(--brand-muted-foreground)" }}>
              {T.stopIf}: {(STOP_SIGNS[lang] || STOP_SIGNS.en).map((s) => s.toLowerCase()).join("; ")}.
            </p>
          </div>
        )}

        <div className="flex flex-wrap gap-2 mt-4">
          {!anyCheck && (
            <button onClick={begin} className="btn-success">
              <Play className="w-4 h-4" /> {T.fine}
            </button>
          )}
          <button onClick={onClose} className="btn-outline">{T.close}</button>
        </div>
      </div>
    );
  }

  // ------------------------------------------------------------ results
  if (mode === "done" || mode === "stopped" || mode === "unwell") {
    const r = resultRef.current || { dur: elapsed, count: 0 };
    if (mode === "unwell") {
      return (
        <div className={shell} style={{ ...shellStyle, background: "rgba(216,70,43,.06)" }} role="alert">
          <div className="flex gap-2.5">
            <HeartPulse className="w-5 h-5 flex-shrink-0" style={{ color: "var(--brand-destructive)" }} />
            <div>
              <p className="text-sm font-bold" style={{ color: "var(--brand-text)" }}>{T.unwellTitle}</p>
              <p className="text-sm mt-1 leading-relaxed" style={{ color: "var(--brand-text)" }}>{T.unwellBody}</p>
            </div>
          </div>
          <div className="mt-4"><button onClick={onClose} className="btn-outline">{T.close}</button></div>
        </div>
      );
    }
    const done = mode === "done";
    return (
      <div className={`${shell} text-center`} style={shellStyle}>
        <span className="inline-flex items-center justify-center w-10 h-10 rounded-full mb-2" style={{ background: done ? "rgba(30,158,106,.12)" : "var(--brand-accent)", color: done ? "var(--brand-success)" : "var(--brand-secondary)" }}>
          {done ? <Check className="w-5 h-5" /> : <Square className="w-4 h-4" />}
        </span>
        <p className="text-sm font-bold" style={{ color: "var(--brand-text)" }}>{done ? T.doneTitle : T.stoppedTitle}</p>
        {!done && <p className="text-xs mt-1" style={{ color: "var(--brand-muted-foreground)" }}>{T.stoppedBody}</p>}
        <div className="flex justify-center gap-6 text-sm my-3 tabular-nums" style={{ color: "var(--brand-text)" }}>
          <span><b>{fmt(r.dur)}</b> {T.time}</span>
          {resultCountLabel && <span><b>{r.count}</b> {resultCountLabel}</span>}
        </div>
        {saveState === "saved" && <p className="text-xs" style={{ color: "var(--brand-muted-foreground)" }}>{T.saved}</p>}
        {saveState === "failed" && (
          <p className="text-xs" role="alert" style={{ color: "var(--brand-destructive)" }}>
            {T.saveFailed}{" "}
            <button className="underline font-semibold" onClick={() => save(done, r.dur)}>{T.retry}</button>
          </p>
        )}

        {done && (
          <div className="mt-4 text-left">
            <p className="text-sm font-semibold" style={{ color: "var(--brand-text)" }}>{T.rate}</p>
            <p className="text-xs mb-2" style={{ color: "var(--brand-muted-foreground)" }}>{T.rateHint}</p>
            <div className="grid grid-cols-11 gap-1" role="radiogroup" aria-label={T.rate}>
              {Array.from({ length: 11 }, (_, n) => (
                <button
                  key={n}
                  role="radio"
                  aria-checked={rating === n}
                  onClick={() => rate(n)}
                  className="h-9 rounded-lg text-sm font-semibold border tabular-nums"
                  style={{
                    background: rating === n ? "var(--brand-primary)" : "var(--brand-surface)",
                    color: rating === n ? "var(--brand-on-primary)" : "var(--brand-text)",
                    borderColor: rating === n ? "var(--brand-primary)" : "var(--brand-border)",
                  }}
                >
                  {n}
                </button>
              ))}
            </div>
            <div className="grid grid-cols-11 gap-1 mt-1">
              {Array.from({ length: 11 }, (_, n) => (
                <span key={n} className="text-[10px] leading-tight text-center" style={{ color: "var(--brand-muted-foreground)" }}>{T.rateLabels[n] || ""}</span>
              ))}
            </div>
            {rating != null && (
              <p className="text-xs mt-2" style={{ color: "var(--brand-text)" }}>
                {rating >= (isCardio ? 8 : 5) ? T.rateHigh : rating <= 2 && isCardio ? T.rateLow : T.rateOk}
              </p>
            )}
          </div>
        )}

        <div className="flex flex-wrap justify-center gap-2 mt-4">
          <button onClick={() => { setChecks({}); setMode("ready"); }} className="btn-secondary">
            <RotateCcw className="w-3.5 h-3.5" /> {T.again}
          </button>
          <button onClick={onClose} className="btn-outline">{T.close}</button>
        </div>
      </div>
    );
  }

  // ------------------------------------------------------------ running / paused / countdown
  const running = mode === "running";
  const g = mode === "countdown" ? segs[0] : seg;
  const segLeft = g ? g.at + g.sec - elapsed : 0;
  const nextSeg = segs.slice(idx + 1).find((x) => x.t !== "breath" || x.stage !== g?.stage);
  const variant = figureFor(ex, g);
  let cueText = "";
  let subText = "";
  if (mode === "countdown") {
    cueText = T.getReady;
  } else if (g?.t === "breath") {
    cueText = g.cue === "out" ? T.cue[`out_${g.how}`] : T.cue[g.cue];
    const sameStage = [];
    for (let i = idx; i >= 0 && segs[i].stage === g.stage && segs[i].t === "breath"; i--) sameStage.unshift(segs[i]);
    let j = idx + 1;
    const after = [];
    while (j < segs.length && segs[j].stage === g.stage && segs[j].t === "breath") { after.push(segs[j]); j += 1; }
    const all = [...sameStage, ...after];
    const nIn = all.filter((x) => x.cue === "in").length;
    const doneIn = sameStage.filter((x) => x.cue === "in").length;
    if (nIn > 1) subText = T.breathN(Math.max(1, doneIn), nIn);
    else if (g.stage === "expansion" || g.stage === "huff") {
      // Deep breaths and huffs alternate with easy breaths, so count them over the whole exercise.
      const ins = segs.filter((x) => x.stage === g.stage && x.cue === "in");
      const k = ins.filter((x) => x.at <= g.at).length;
      if (ins.length > 1) subText = T.breathN(Math.max(1, k), ins.length);
    }
  } else if (g?.t === "reps") {
    const done = Math.min(g.reps, Math.floor((elapsed - g.at) / g.secPerRep) + 1);
    cueText = `${T.reps[g.move]} ${T.reps[g.dir]}`;
    subText = T.of(done, g.reps);
  } else if (g) {
    cueText = T.move[g.move];
    subText = EFFORT_TEXT[lang]?.[g.effort] || EFFORT_TEXT.en[g.effort];
  }

  return (
    <div className={shell} style={shellStyle}>
      <div className="flex items-center justify-between gap-2">
        <span className="text-xs font-semibold px-2 py-1 rounded-md" style={{ background: "var(--brand-surface)", color: "var(--brand-secondary)" }}>
          {mode === "paused" ? T.paused : T.stage[g?.stage] || ""}
        </span>
        <div className="flex items-center gap-2">
          <span className="text-xs tabular-nums" style={{ color: "var(--brand-muted-foreground)" }}>{fmt(total - elapsed)} {T.left}</span>
          <button
            onClick={toggleSound}
            className="w-8 h-8 rounded-lg flex items-center justify-center border"
            style={{ borderColor: "var(--brand-border)", color: "var(--brand-secondary)", background: "var(--brand-surface)" }}
            aria-label={sound ? T.soundOn : T.soundOff}
            aria-pressed={sound}
          >
            {sound ? <Volume2 className="w-4 h-4" /> : <VolumeX className="w-4 h-4" />}
          </button>
        </div>
      </div>

      <div className="relative flex justify-center my-2">
        <ExerciseFigure
          variant={variant}
          active={running}
          breath={running ? breathCue : null}
          hands={ex.key === "diaphragmatic" ? "belly" : "lap"}
          dir={g?.dir}
          travel={!!g?.travel}
          className="w-full max-w-[240px] h-auto aspect-square"
        />
        {mode === "countdown" && (
          <span className="absolute inset-0 flex items-center justify-center text-6xl font-semibold tabular-nums" style={{ color: "var(--brand-primary)" }} aria-live="assertive">
            {countdown}
          </span>
        )}
      </div>

      <div className="text-center" role="status" aria-live="polite">
        <p className="text-lg font-semibold" style={{ color: "var(--brand-text)" }}>{cueText}</p>
        {g && g.t !== "breath" && mode !== "countdown" && (
          <p className="text-3xl font-semibold tabular-nums mt-0.5" style={{ color: "var(--brand-text)" }}>{fmt(segLeft)}</p>
        )}
        {subText && <p className="text-xs mt-1 max-w-sm mx-auto" style={{ color: "var(--brand-muted-foreground)" }}>{subText}</p>}
        {nextSeg && mode !== "countdown" && (
          <p className="text-xs mt-2" style={{ color: "var(--brand-secondary)" }}>
            {T.next}: {nextSeg.t === "move" ? `${T.move[nextSeg.move]}${nextSeg.move === g?.move && T.effortWord[nextSeg.effort] ? ` (${T.effortWord[nextSeg.effort]})` : ""} · ${fmt(nextSeg.sec)}` : nextSeg.t === "reps" ? `${T.reps[nextSeg.move]} ${T.reps[nextSeg.dir]}` : T.stage[nextSeg.stage]}
          </p>
        )}
      </div>

      {/* Timeline: each block is a part of the session; the line marks where you are. */}
      <div className="relative mt-4" aria-hidden="true">
        <div className="flex gap-[2px] h-2.5 rounded-full overflow-hidden">
          {blocks.map((bk, i) => (
            <div key={i} style={{ flexGrow: bk.sec, flexBasis: 0, ...BLOCK_STYLE[bk.effort] }} />
          ))}
        </div>
        <div className="absolute top-[-3px] bottom-[-3px] w-[3px] rounded-full" style={{ left: `calc(${Math.min(100, (elapsed / total) * 100)}% - 1px)`, background: "var(--brand-text)", transition: "left .12s linear" }} />
      </div>
      <div className="flex justify-between text-xs mt-1 tabular-nums" style={{ color: "var(--brand-muted-foreground)" }}>
        <span>{fmt(elapsed)}</span>
        <span>{fmt(total)}</span>
      </div>

      <div className="flex flex-wrap items-center justify-center gap-2 mt-4">
        {mode === "running" && <button onClick={pause} className="btn-secondary"><Pause className="w-4 h-4" /> {T.pause}</button>}
        {mode === "paused" && <button onClick={resume} className="btn-success"><Play className="w-4 h-4" /> {T.resume}</button>}
        {mode !== "countdown" && <button onClick={() => finish("stopped")} className="btn-outline"><Square className="w-3.5 h-3.5" /> {T.end}</button>}
        {mode === "countdown" && <button onClick={() => setMode("ready")} className="btn-outline">{T.close}</button>}
      </div>
      {mode !== "countdown" && (
        <div className="text-center mt-3">
          <button onClick={() => finish("unwell")} className="text-xs font-semibold underline" style={{ color: "var(--brand-destructive)" }}>
            {T.unwell}
          </button>
        </div>
      )}
    </div>
  );
}
