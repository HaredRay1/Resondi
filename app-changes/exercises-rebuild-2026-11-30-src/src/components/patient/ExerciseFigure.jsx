import React, { useEffect, useRef, useState } from "react";
import { useReducedMotion } from "framer-motion";

// Animated demonstration for the exercise player (rebuilt 30 Nov 2026).
//
// A jointed figure: hips, knees, ankles, shoulders and elbows are computed from
// joint angles every frame, and the lower foot is locked to the floor, so a
// walk, a jog with its flight phase, high-knee marching, arm circles, shoulder
// rolls and seated breathing all move the way the body really does. Breathing
// is drawn as the belly or the lungs filling and as air at the nose and lips,
// driven by the player's current cue so the picture and the timer agree.
//
// Props
//   variant  walk | brisk | jog | march | stand | seated | frontIdle |
//            armCircles | shoulderRolls | standExpand
//   active   animate (false: hold a readable pose)
//   breath   { cue: "in" | "hold" | "out" | "huff", how, start (ms), dur (s) } for breathing segments
//   hands    "belly" (diaphragmatic) | "lap", seated only
//   dir      "fwd" | "back" for circles
//   travel   scroll the floor (walking outdoors) or not (on the spot)

const GROUND = 184;
const L = { torso: 46, neck: 4, head: 11, thigh: 34, shin: 32, foot: 10, upper: 26, fore: 23 };
const SIDE = new Set(["walk", "brisk", "jog", "march", "stand", "seated"]);
const PERIOD = { walk: 1.15, brisk: 0.98, jog: 0.7, march: 1.3, stand: 4.5, seated: 4.5, frontIdle: 4.5, armCircles: 2.5, shoulderRolls: 4, standExpand: 4.5 };
const SPEED = { walk: 34, brisk: 46, jog: 78 }; // floor scroll, px/s

const rad = (d) => (d * Math.PI) / 180;
const dir = (a) => [Math.sin(rad(a)), Math.cos(rad(a))]; // 0 = straight down, + = forward / outward
const add = (p, v, k) => [p[0] + v[0] * k, p[1] + v[1] * k];
const pos = (x) => Math.max(0, x);
const ease = (p) => 0.5 - 0.5 * Math.cos(Math.PI * Math.min(1, Math.max(0, p)));
const lerp = (a, b, k) => a + (b - a) * k;

// ---------------------------------------------------------------- poses
function sidePose(variant, th, b, hands, huff) {
  const s = Math.sin(th);
  const sB = Math.sin(th + Math.PI);
  switch (variant) {
    case "walk":
    case "brisk": {
      const k = variant === "brisk" ? 1.2 : 1;
      const knee = (x) => 5 + 44 * k * Math.pow(pos(Math.cos(x + 0.5)), 2);
      return {
        lean: 3 * k, hipA: 22 * k * s, kneeA: knee(th), hipB: 22 * k * sB, kneeB: knee(th + Math.PI),
        shA: -18 * k * s, elA: variant === "brisk" ? 70 : 14, shB: -18 * k * sB, elB: variant === "brisk" ? 70 : 14,
        lift: 0, b,
      };
    }
    case "jog": {
      const knee = (x) => 16 + 88 * Math.pow(pos(Math.cos(x + 0.35)), 1.6);
      return {
        lean: 9, hipA: 30 * s + 4, kneeA: knee(th), hipB: 30 * sB + 4, kneeB: knee(th + Math.PI),
        shA: -30 * s + 10, elA: 92, shB: -30 * sB + 10, elB: 92,
        lift: 3.5 * (0.5 - 0.5 * Math.cos(2 * th)), b,
      };
    }
    case "march": {
      const lift = (x) => 58 * Math.pow(pos(Math.sin(x)), 1.3);
      const hA = lift(th);
      const hB = lift(th + Math.PI);
      return {
        lean: 0, hipA: hA, kneeA: hA * 1.25, hipB: hB, kneeB: hB * 1.25,
        shA: 28 * pos(sB) - 8 * pos(s), elA: 70, shB: 28 * pos(s) - 8 * pos(sB), elB: 70,
        lift: 0, b,
      };
    }
    case "seated": {
      const belly = hands === "belly";
      return {
        lean: -4 + 14 * huff, hipA: 86, kneeA: 86, hipB: 83, kneeB: 83,
        shA: belly ? -20 : 16, elA: belly ? 93 : 62, shB: belly ? -8 : 12, elB: belly ? 143 : 64,
        lift: 0, b, seated: true,
      };
    }
    default: // stand
      return { lean: 0, hipA: 3, kneeA: 3, hipB: -3, kneeB: 3, shA: 6, elA: 10, shB: -4, elB: 10, lift: 0, b };
  }
}

function frontPose(variant, th, b, dirSign) {
  switch (variant) {
    case "armCircles":
      return { arm: 86 + 9 * Math.sin(th * dirSign), elbow: 0, reach: 1 - 0.16 * (0.5 + 0.5 * Math.cos(th * dirSign)), roll: 0, rollX: 0, b, circle: true };
    case "shoulderRolls":
      return { arm: 7, elbow: 4, reach: 1, roll: -6 * (0.5 + 0.5 * Math.sin(th * dirSign - Math.PI / 2)), rollX: 1.6 * Math.cos(th * dirSign), b, rolls: true };
    case "standExpand":
      return { arm: 14 + 82 * b, elbow: 12 * b, reach: 1, roll: 0, rollX: 0, b, lungs: true };
    default:
      return { arm: 9, elbow: 6, reach: 1, roll: 0, rollX: 0, b };
  }
}

function blend(a, b, k) {
  const out = { ...b };
  Object.keys(b).forEach((key) => {
    if (typeof b[key] === "number" && typeof a?.[key] === "number") out[key] = lerp(a[key], b[key], k);
  });
  return out;
}

// Breath fill 0..1 from the player's current cue.
function breathValue(breath, now, th) {
  if (!breath) return 0.35 + 0.15 * Math.sin(th);
  const p = breath.dur > 0 ? (now - breath.start) / (breath.dur * 1000) : 1;
  if (breath.cue === "in") return ease(p);
  if (breath.cue === "hold") return 1;
  if (breath.cue === "huff") return 1 - Math.min(1, Math.pow(Math.max(0, p) * 1.4, 0.6));
  return 1 - ease(p);
}

// ---------------------------------------------------------------- component
export default function ExerciseFigure({ variant = "stand", active = false, breath = null, hands = "lap", dir: circleDir = "fwd", travel = false, className = "", label }) {
  const reduced = useReducedMotion();
  const animate = active && !reduced;
  const [now, setNow] = useState(() => performance.now());
  const t0 = useRef(performance.now());
  const last = useRef(null);
  const blendRef = useRef({ from: null, at: 0, variant });

  useEffect(() => {
    if (!animate && !breath) return undefined;
    let id;
    const loop = (t) => { setNow(t); id = requestAnimationFrame(loop); };
    id = requestAnimationFrame(loop);
    return () => cancelAnimationFrame(id);
  }, [animate, breath]);

  // Smooth hand-over when the movement changes (march -> jog, jog -> walk).
  if (blendRef.current.variant !== variant) {
    blendRef.current = { from: last.current, at: now, variant };
  }

  const period = PERIOD[variant] || 1.2;
  const secs = animate ? (now - t0.current) / 1000 : 0;
  // A still frame shows a readable mid-stride pose rather than both legs together.
  const th = animate ? (2 * Math.PI * secs) / period : variant === "march" ? Math.PI / 2 : 0.9;
  const breathNow = breath && !reduced ? now : breath ? breath.start + breath.dur * 1000 : now;
  const b = breath ? breathValue(breath, breathNow, th) : breathValue(null, now, animate ? (2 * Math.PI * secs) / 4.5 : 0);
  const huff = breath?.cue === "huff" ? 1 - b : 0;
  const isSide = SIDE.has(variant);
  const dirSign = circleDir === "back" ? -1 : 1;

  let pose = isSide ? sidePose(variant, th, b, hands, huff) : frontPose(variant, th, b, dirSign);
  const bl = blendRef.current;
  const k = bl.from && bl.from.__side === isSide ? Math.min(1, (now - bl.at) / 350) : 1;
  if (k < 1) pose = blend(bl.from, pose, ease(k));
  pose.__side = isSide;
  last.current = pose;

  const floorShift = travel && animate ? -((secs * (SPEED[variant] || 0)) % 18) : 0;

  return (
    <svg viewBox="8 30 184 164" className={className} role="img" aria-label={label || ""} aria-hidden={label ? undefined : "true"} focusable="false">
      {/* floor */}
      <line x1="16" y1={GROUND + 0.5} x2="184" y2={GROUND + 0.5} stroke="var(--brand-border)" strokeWidth="2" strokeLinecap="round" />
      {travel && (
        <line
          x1="16" y1={GROUND + 6} x2="184" y2={GROUND + 6}
          stroke="var(--brand-border)" strokeWidth="2" strokeLinecap="round"
          strokeDasharray="6 12" strokeDashoffset={floorShift}
          opacity="0.8"
        />
      )}
      {isSide ? <SideFigure pose={pose} breath={breath} now={now} hands={hands} /> : <FrontFigure pose={pose} breath={breath} now={now} />}
    </svg>
  );
}

// ---------------------------------------------------------------- side view
function leg(H, hip, knee) {
  const K = add(H, dir(hip), L.thigh);
  const shinA = hip - knee;
  const A = add(K, dir(shinA), L.shin);
  const T = add(A, dir(Math.max(20, Math.min(125, shinA + 90))), L.foot);
  return { K, A, T };
}

function arm(S, sh, el) {
  const E = add(S, dir(sh), L.upper);
  const W = add(E, dir(sh + el), L.fore);
  return { E, W };
}

const NEAR = { stroke: "var(--brand-text)", strokeLinecap: "round", strokeLinejoin: "round", fill: "none" };

function Limb({ pts, w = 7, opacity = 1 }) {
  return <polyline points={pts.map((p) => p.join(",")).join(" ")} {...NEAR} strokeWidth={w} opacity={opacity} />;
}

function SideFigure({ pose, breath, now, hands }) {
  // Place the hip so the lower foot rests on the floor (or the chair, seated).
  const base = [96, 0];
  const lA0 = leg(base, pose.hipA, pose.kneeA);
  const lB0 = leg(base, pose.hipB, pose.kneeB);
  const lowest = Math.max(lA0.A[1], lA0.T[1], lB0.A[1], lB0.T[1]);
  const hipY = GROUND - 3 - lowest - (pose.lift || 0);
  const H = [pose.seated ? 84 : 96, hipY];
  const lA = leg(H, pose.hipA, pose.kneeA);
  const lB = leg(H, pose.hipB, pose.kneeB);
  const S = [H[0] + Math.sin(rad(pose.lean)) * L.torso, H[1] - Math.cos(rad(pose.lean)) * L.torso];
  const aA = arm(S, pose.shA, pose.elA);
  const aB = arm(S, pose.shB, pose.elB);
  const headC = [S[0] + Math.sin(rad(pose.lean)) * (L.neck + L.head), S[1] - Math.cos(rad(pose.lean)) * (L.neck + L.head)];
  const lean = rad(pose.lean);
  // Points along the torso, and the forward direction perpendicular to it.
  const along = (f) => [H[0] + (S[0] - H[0]) * f, H[1] + (S[1] - H[1]) * f];
  const fwd = [Math.cos(lean), Math.sin(lean)];
  const b = pose.b ?? 0;
  const bellyBig = hands === "belly" || pose.seated;
  const belly = add(along(0.32), fwd, 6 + 5 * b * (bellyBig ? 1 : 0.4));
  const chest = add(along(0.72), fwd, 6 + 3 * b);
  const shadowW = 22 + (pose.lift ? -pose.lift * 2 : 0);

  return (
    <g>
      <ellipse cx={H[0] + 4} cy={GROUND + 1} rx={shadowW} ry="3.5" fill="var(--brand-border)" opacity="0.55" />
      {pose.seated && <Chair H={H} />}
      {/* far side */}
      <Limb pts={[S, aB.E, aB.W]} w={6} opacity={0.35} />
      <Limb pts={[H, lB.K, lB.A, lB.T]} w={7} opacity={0.35} />
      {/* breath: belly and chest fill */}
      <ellipse cx={belly[0]} cy={belly[1]} rx={6 + 5 * b} ry={9 + 2 * b} fill="var(--brand-primary)" opacity={0.12 + 0.18 * b} />
      <ellipse cx={chest[0]} cy={chest[1]} rx={5 + 3 * b} ry={8 + 1.5 * b} fill="var(--brand-primary)" opacity={0.08 + 0.1 * b} />
      {/* torso and head */}
      <line x1={H[0]} y1={H[1]} x2={S[0]} y2={S[1]} {...NEAR} strokeWidth="11" />
      <circle cx={headC[0]} cy={headC[1]} r={L.head} fill="var(--brand-text)" />
      <Face c={headC} lean={pose.lean} breath={breath} />
      {/* near side */}
      <Limb pts={[H, lA.K, lA.A, lA.T]} w={7.5} />
      <Limb pts={[S, aA.E, aA.W]} w={6.5} />
      <Air c={headC} lean={pose.lean} breath={breath} now={now} />
    </g>
  );
}

function Chair({ H }) {
  const seatY = H[1] + 5;
  return (
    <g stroke="var(--brand-border)" strokeWidth="4" strokeLinecap="round" fill="none">
      <line x1={H[0] - 16} y1={seatY} x2={H[0] + 22} y2={seatY} />
      <line x1={H[0] - 14} y1={seatY} x2={H[0] - 14} y2={GROUND} />
      <line x1={H[0] + 20} y1={seatY} x2={H[0] + 20} y2={GROUND} />
      <line x1={H[0] - 16} y1={seatY} x2={H[0] - 20} y2={seatY - 46} />
    </g>
  );
}

// Eye and mouth on the side-view head, facing right. Lips purse on a pursed
// breath out and open on a huff.
function Face({ c, lean, breath }) {
  const r = L.head;
  const rot = (x, y) => {
    const a = rad(lean);
    return [c[0] + x * Math.cos(a) - y * Math.sin(a), c[1] + x * Math.sin(a) + y * Math.cos(a)];
  };
  const eye = rot(r * 0.45, -r * 0.2);
  const mouth = rot(r * 0.78, r * 0.42);
  const cue = breath?.cue;
  const how = breath?.how;
  return (
    <g>
      <circle cx={eye[0]} cy={eye[1]} r="1.6" fill="var(--brand-surface, #fff)" />
      {cue === "out" && how === "purse" ? (
        <circle cx={mouth[0] + 1.5} cy={mouth[1]} r="1.9" fill="none" stroke="var(--brand-surface, #fff)" strokeWidth="1.3" />
      ) : cue === "huff" || (cue === "out" && how === "open") ? (
        <ellipse cx={mouth[0]} cy={mouth[1]} rx="2.2" ry="2.8" fill="var(--brand-surface, #fff)" />
      ) : (
        <line x1={mouth[0] - 2.5} y1={mouth[1]} x2={mouth[0] + 1.5} y2={mouth[1]} stroke="var(--brand-surface, #fff)" strokeWidth="1.3" strokeLinecap="round" />
      )}
    </g>
  );
}

// Air moving in at the nose, or out through pursed lips, an open mouth or a huff.
function Air({ c, lean, breath, now }) {
  if (!breath || breath.cue === "hold") return null;
  const p = Math.min(1, Math.max(0, (now - breath.start) / (Math.max(0.1, breath.dur) * 1000)));
  const a = rad(lean);
  const nose = [c[0] + L.head * Math.cos(a) + 1, c[1] + L.head * Math.sin(a) - 1];
  const mouth = [c[0] + L.head * 0.85 * Math.cos(a) - L.head * 0.42 * Math.sin(a) + 2, c[1] + L.head * 0.42 * Math.cos(a) + 2];
  const dots = [];
  if (breath.cue === "in") {
    for (let i = 0; i < 4; i++) {
      const f = (p * 2.2 + i / 4) % 1; // 1 = far away, 0 = at the nose
      const d = 36 * (1 - f);
      dots.push(<circle key={i} cx={nose[0] + d} cy={nose[1] - d * 0.12} r={1.4 + f * 1.4} fill="var(--brand-primary)" opacity={0.15 + 0.7 * f} />);
    }
  } else {
    const purse = breath.how === "purse";
    const huff = breath.cue === "huff";
    const n = huff ? 6 : purse ? 5 : 4;
    const speed = huff ? 3.5 : purse ? 1.6 : 1.9;
    for (let i = 0; i < n; i++) {
      const f = (p * speed + i / n) % 1;
      const d = (huff ? 46 : purse ? 44 : 32) * f;
      const spread = huff ? 9 : purse ? 1.5 : 6;
      const y = mouth[1] + d * 0.1 + Math.sin(i * 2.1) * spread * f;
      dots.push(<circle key={i} cx={mouth[0] + d} cy={y} r={(purse ? 1.2 : 1.8) + (1 - f) * 0.8} fill="var(--brand-primary)" opacity={0.85 * (1 - f)} />);
    }
  }
  return <g>{dots}</g>;
}

// ---------------------------------------------------------------- front view
function FrontFigure({ pose, breath, now }) {
  const cx = 100;
  const hipY = GROUND - 3 - L.thigh - L.shin;
  const shY = hipY - L.torso + 4 + (pose.roll || 0);
  const headC = [cx, hipY - L.torso - L.neck - L.head + 2];
  const b = pose.b ?? 0;
  const sides = [-1, 1];
  const arms = sides.map((sd) => {
    const S = [cx + sd * (17 + (pose.rollX || 0)), shY];
    const a = pose.arm;
    const u = [sd * Math.sin(rad(a)), Math.cos(rad(a))];
    const E = add(S, u, L.upper * pose.reach);
    const fa = a + (pose.elbow || 0);
    const W = add(E, [sd * Math.sin(rad(fa)), Math.cos(rad(fa))], L.fore * pose.reach);
    return { S, E, W, sd };
  });
  const chestW = 15 + 3 * b;

  return (
    <g>
      <ellipse cx={cx} cy={GROUND + 1} rx="26" ry="3.5" fill="var(--brand-border)" opacity="0.55" />
      {/* legs */}
      {sides.map((sd) => (
        <Limb key={`l${sd}`} pts={[[cx + sd * 8, hipY], [cx + sd * 10, hipY + L.thigh], [cx + sd * 11, GROUND - 3], [cx + sd * 18, GROUND - 3]]} w={7.5} />
      ))}
      {/* torso */}
      <path
        d={`M ${cx - chestW} ${shY + 2} Q ${cx - chestW - 2} ${hipY - 14} ${cx - 11} ${hipY + 2} L ${cx + 11} ${hipY + 2} Q ${cx + chestW + 2} ${hipY - 14} ${cx + chestW} ${shY + 2} Q ${cx} ${shY - 4} ${cx - chestW} ${shY + 2} Z`}
        fill="var(--brand-text)"
      />
      {/* lungs fill on the breath */}
      {sides.map((sd) => (
        <ellipse
          key={`g${sd}`}
          cx={cx + sd * (6.5 + 1.5 * b)} cy={shY + 15}
          rx={4.5 + 2.2 * b} ry={9 + 3 * b}
          fill="var(--brand-primary)" opacity={pose.lungs ? 0.45 + 0.45 * b : 0.25 + 0.2 * b}
        />
      ))}
      {/* arms */}
      {arms.map(({ S, E, W, sd }) => (
        <g key={`a${sd}`}>
          <Limb pts={[S, E, W]} w={6.5} />
          {pose.circle && (
            <ellipse cx={W[0]} cy={W[1]} rx="3.5" ry="10" fill="none" stroke="var(--brand-primary)" strokeWidth="1.2" strokeDasharray="2 3" opacity="0.7" />
          )}
        </g>
      ))}
      {pose.rolls && arms.map(({ S, sd }) => (
        <circle key={`r${sd}`} cx={S[0]} cy={shY + 2 - (pose.roll || 0)} r="7" fill="none" stroke="var(--brand-primary)" strokeWidth="1.2" strokeDasharray="2 3" opacity="0.7" />
      ))}
      {/* neck and head */}
      <line x1={cx} y1={shY - 2} x2={cx} y2={headC[1] + L.head - 2} {...NEAR} strokeWidth="6" />
      <circle cx={headC[0]} cy={headC[1]} r={L.head} fill="var(--brand-text)" />
      <circle cx={cx - 4} cy={headC[1] - 1.5} r="1.5" fill="var(--brand-surface, #fff)" />
      <circle cx={cx + 4} cy={headC[1] - 1.5} r="1.5" fill="var(--brand-surface, #fff)" />
      {breath?.cue === "out" && breath.how === "purse"
        ? <circle cx={cx} cy={headC[1] + 5} r="1.8" fill="none" stroke="var(--brand-surface, #fff)" strokeWidth="1.3" />
        : <line x1={cx - 2.5} y1={headC[1] + 5} x2={cx + 2.5} y2={headC[1] + 5} stroke="var(--brand-surface, #fff)" strokeWidth="1.3" strokeLinecap="round" />}
      {breath && breath.cue !== "hold" && <FrontAir y={headC[1] + 5} cx={cx} breath={breath} now={now} />}
    </g>
  );
}

function FrontAir({ cx, y, breath, now }) {
  const p = Math.min(1, Math.max(0, (now - breath.start) / (Math.max(0.1, breath.dur) * 1000)));
  const dots = [];
  for (let i = 0; i < 4; i++) {
    const f = (p * 2 + i / 4) % 1;
    const inn = breath.cue === "in";
    const d = inn ? 20 * (1 - f) : 20 * f;
    dots.push(
      <circle key={i} cx={cx + (i % 2 ? 1 : -1) * (3 + d * 0.5)} cy={y - 4 - d * 0.35} r={1.3} fill="var(--brand-primary)" opacity={inn ? 0.2 + 0.6 * f : 0.8 * (1 - f)} />
    );
  }
  return <g>{dots}</g>;
}
