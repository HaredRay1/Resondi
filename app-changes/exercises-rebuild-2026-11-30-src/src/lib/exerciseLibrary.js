// Resondi exercise library (30 Nov 2026).
//
// One source of truth for every exercise the app can recommend: what it is,
// how to do it, how hard it should feel, when to stop, which sources it rests
// on, and the exact timed program the session player runs. The program is a
// list of segments, so a breathing technique paces breaths while a walk-jog
// session paces intervals; they are no longer forced into one breathing loop.
//
// Plans are chosen by planFor() with simple, visible safety rules (see the
// bottom of this file). Every plan still waits for a practitioner's approval.
//
// Segment types:
//   { t: "breath", cue: "in" | "hold" | "out" | "huff", sec, how: "nose" | "purse" | "open", stage }
//   { t: "move", move: "walk" | "brisk" | "jog" | "march" | "rest", sec, effort: "rest" | "easy" | "moderate" | "hard", stage, travel }
//   { t: "reps", move: "armCircles" | "shoulderRolls", reps, secPerRep, dir: "fwd" | "back", stage }
// Stages: warmup, main, cooldown, control, expansion, huff, rest.

// ---------------------------------------------------------------- sources
// Every link was checked on 30 Nov 2026 (two sites block automated readers;
// their identity was confirmed another way, noted below).
export const SOURCES = {
  who2020: { label: "WHO 2020 guidelines on physical activity and sedentary behaviour (Bull et al., Br J Sports Med 2020)", url: "https://doi.org/10.1136/bjsports-2020-102955" },
  c25k: { label: "NHS: Couch to 5K running plan", url: "https://www.nhs.uk/better-health/get-active/get-running-with-couch-to-5k/couch-to-5k-running-plan" },
  cdcIntensity: { label: "CDC: Measuring physical activity intensity (talk test, 0 to 10 effort)", url: "https://www.cdc.gov/physical-activity-basics/measuring/index.html" },
  atsers2013: { label: "ATS/ERS statement on pulmonary rehabilitation (Spruit et al., 2013)", url: "https://doi.org/10.1164/rccm.201309-1634ST" },
  bts2013: { label: "BTS guideline on pulmonary rehabilitation in adults (Bolton et al., 2013)", url: "https://doi.org/10.1136/thoraxjnl-2013-203808" },
  bts2009: { label: "BTS/ACPRC guidance on physiotherapy for adults with COPD (Bott et al., 2009)", url: "https://doi.org/10.1136/thx.2008.110726" },
  // Automated readers get a captcha; Europe PMC confirms it is Nguyen & Duong, "Pursed-lip Breathing".
  plbStatPearls: { label: "StatPearls (NIH): Pursed-lip breathing", url: "https://www.ncbi.nlm.nih.gov/books/NBK545289/" },
  diaphragmaticCC: { label: "Cleveland Clinic: Diaphragmatic breathing", url: "https://my.clevelandclinic.org/health/articles/9445-diaphragmatic-breathing" },
  huffCC: { label: "Cleveland Clinic: Huff cough", url: "https://my.clevelandclinic.org/health/treatments/8697-huff-cough" },
  boxCC: { label: "Cleveland Clinic: Box breathing", url: "https://health.clevelandclinic.org/box-breathing-benefits" },
  acbtHull: { label: "Hull University Teaching Hospitals NHS: Active cycle of breathing technique", url: "https://www.hey.nhs.uk/patient-leaflet/active-cycle-of-breathing-technique-acbt-secretion-clearance-technique/" },
  acbtCuh: { label: "Cambridge University Hospitals NHS: Active cycle of breathing technique", url: "https://www.cuh.nhs.uk/patient-information/airway-clearance-active-cycle-of-breathing-technique-acbt/" },
  lungAssoc: { label: "American Lung Association: Breathing exercises", url: "https://www.lung.org/lung-health-diseases/wellness/breathing-exercises" },
  atsEib: { label: "ATS guideline on exercise-induced bronchoconstriction (Parsons et al., 2013)", url: "https://doi.org/10.1164/rccm.201303-0437ST" },
  ahaAdults: { label: "American Heart Association: Recommendations for physical activity in adults and kids", url: "https://www.heart.org/en/healthy-living/fitness/fitness-basics/aha-recs-for-physical-activity-in-adults" },
  ahaPlan: { label: "American Heart Association: Warning signs to stop exercising", url: "https://www.heart.org/en/health-topics/cardiac-rehab/getting-physically-active/develop-a-physical-activity-plan-for-you" },
  nhsWarmup: { label: "NHS: How to warm up before exercising", url: "https://www.nhs.uk/live-well/exercise/how-to-warm-up-before-exercising/" },
  nhsWalking: { label: "NHS: Walking for health", url: "https://www.nhs.uk/live-well/exercise/walking-for-health/" },
  nhsNewcastle: { label: "Newcastle Hospitals NHS: Exercise and your health, getting started", url: "https://www.newcastle-hospitals.nhs.uk/services/newcastle-occupational-health-service/information-for-staff/physiotherapy/self-help-leaflets/exercise-and-your-health-a-guide-to-getting-started/" },
  acsmScreen: { label: "ACSM pre-participation screening (Riebe et al., 2015; Whitfield et al., 2017)", url: "https://doi.org/10.1249/MSS.0000000000001331" },
};

// ---------------------------------------------------------------- program helpers
const breath = (cue, sec, how, stage) => ({ t: "breath", cue, sec, how, stage });

// n breaths of in/hold/out with the given breathing style.
function breaths(n, { inn, hold = 0, out, how = "nose", outHow, stage }) {
  const segs = [];
  for (let i = 0; i < n; i++) {
    segs.push(breath("in", inn, "nose", stage));
    if (hold > 0) segs.push(breath("hold", hold, "nose", stage));
    segs.push(breath("out", out, outHow || how, stage));
  }
  return segs;
}

const move = (move, sec, effort, stage, travel = true) => ({ t: "move", move, sec, effort, stage, travel });
const reps = (move, n, secPerRep, dir, stage) => ({ t: "reps", move, reps: n, secPerRep, dir, stage, sec: n * secPerRep });

function repeat(n, make) {
  const out = [];
  for (let i = 0; i < n; i++) out.push(...make(i));
  return out;
}

// ---------------------------------------------------------------- shared texts
// Stop signs follow the warning signs that AHA, NHS and ACSM materials list for
// exercise. Kept in both languages because they are safety text.
export const STOP_SIGNS = {
  en: [
    "Chest pain, pressure or tightness",
    "Feeling dizzy, faint or light-headed",
    "Much more breathless than usual, or you cannot speak",
    "A racing, pounding or irregular heartbeat",
    "Feeling sick, or a cold sweat",
  ],
  fil: [
    "Pananakit, paninikip o bigat sa dibdib",
    "Pagkahilo o pakiramdam na mahihimatay",
    "Mas hinihingal kaysa karaniwan, o hindi makapagsalita",
    "Mabilis, malakas o hindi regular na tibok ng puso",
    "Pagduduwal, o malamig na pawis",
  ],
};

// Asked before every session. Any "yes" means: do not exercise today.
export const READINESS = {
  en: [
    "Chest pain or pressure right now",
    "Dizziness or feeling faint",
    "A fever, or feeling unwell today",
    "More breathless than usual while resting",
  ],
  fil: [
    "Pananakit o bigat sa dibdib ngayon",
    "Pagkahilo o pakiramdam na mahihimatay",
    "Lagnat, o masama ang pakiramdam ngayong araw",
    "Mas hinihingal kaysa karaniwan kahit nagpapahinga",
  ],
};

export const EFFORT_TEXT = {
  en: {
    rest: "Rest: stand or sit and let your breathing settle",
    easy: "Easy: you can talk in full sentences and could sing",
    moderate: "Moderate: you can talk, but not sing. Effort about 5 to 6 out of 10",
    hard: "Jog: a gentle pace where you can still say short sentences. Effort about 6 to 7 out of 10. If you can only say a few words, slow down",
  },
  fil: {
    rest: "Pahinga: tumayo o umupo at hayaang kumalma ang paghinga",
    easy: "Magaan: nakakapagsalita ka nang buong pangungusap at kaya mong kumanta",
    moderate: "Katamtaman: nakakapagsalita ka pero hindi makakanta. Hirap na mga 5 hanggang 6 sa 10",
    hard: "Jog: marahang bilis kung saan nakakapagsabi ka pa ng maiikling pangungusap. Hirap na mga 6 hanggang 7 sa 10. Kung ilang salita na lang ang kaya, bagalan",
  },
};

// ---------------------------------------------------------------- the exercises
const EX = {};

EX.pursed_lip = {
  key: "pursed_lip",
  mode: "lung",
  kind: "breathing",
  figure: "seated",
  aliases: ["pursed-lip breathing", "pursed lip breathing"],
  name: { en: "Pursed-lip breathing", fil: "Paghinga nang nakatikom ang labi" },
  dose: { en: "About 2 minutes at a time, several times a day (5 to 10 minutes a day in all), and whenever you feel short of breath", fil: "Mga 2 minuto bawat beses, ilang beses sa isang araw (5 hanggang 10 minuto sa kabuuan), at tuwing hinihingal ka" },
  summary: { en: "3 settling breaths, 12 paced breaths (in 2 s, out 4 s), 3 easy breaths", fil: "3 pampakalmang hinga, 12 hinga (2 s papasok, 4 s palabas), 3 magaang hinga" },
  program: [
    ...breaths(3, { inn: 2, out: 3, how: "open", stage: "warmup" }),
    ...breaths(12, { inn: 2, out: 4, how: "purse", stage: "main" }),
    ...breaths(3, { inn: 2, out: 3, how: "open", stage: "cooldown" }),
  ],
  whatIs: "Breathing in gently through the nose and out slowly through lips pursed as if to whistle, so each breath out takes about twice as long as the breath in.",
  why: "The narrow opening keeps the airways open longer as you breathe out, which lets trapped air escape and slows your breathing. It is one of the main techniques taught in pulmonary rehabilitation for breathlessness.",
  steps: [
    "Sit upright and relax your neck and shoulders.",
    "Breathe in gently through your nose for about 2 seconds, mouth closed.",
    "Purse your lips as if you were going to whistle or blow out a candle.",
    "Breathe out slowly and gently through your pursed lips for about 4 seconds.",
    "Do not force the air out. Keep each breath out about twice as long as the breath in.",
  ],
  caution: "Use it during activities that make you breathless, such as climbing stairs.",
  sources: ["plbStatPearls", "atsers2013", "lungAssoc"],
};

EX.diaphragmatic = {
  key: "diaphragmatic",
  mode: "lung",
  kind: "breathing",
  figure: "seated",
  aliases: ["diaphragmatic breathing", "breathing control", "belly breathing"],
  name: { en: "Diaphragmatic breathing", fil: "Paghinga gamit ang diaphragm" },
  dose: { en: "About 5 minutes, 3 to 4 times a day, sitting or lying down", fil: "Mga 5 minuto, 3 hanggang 4 na beses sa isang araw, nakaupo o nakahiga" },
  summary: { en: "42 slow breaths: in 3 s through the nose, out 3 to 4 s", fil: "42 mabagal na hinga: 3 s papasok sa ilong, 3 hanggang 4 s palabas" },
  program: [
    ...breaths(4, { inn: 3, out: 3, how: "open", stage: "warmup" }),
    ...breaths(34, { inn: 3, out: 4, how: "open", stage: "main" }),
    ...breaths(4, { inn: 3, out: 3, how: "open", stage: "cooldown" }),
  ],
  whatIs: "Slow, relaxed breathing led by the diaphragm, the dome-shaped muscle under the lungs, so the belly rises as you breathe in while the upper chest stays quiet.",
  why: "It helps you breathe more slowly and with less effort from the neck and shoulder muscles.",
  steps: [
    "Sit upright, or lie on your back with your knees bent.",
    "Put one hand on your upper chest and the other on your belly, just below the ribs.",
    "Breathe in slowly through your nose so the hand on your belly rises. The hand on your chest should stay still.",
    "Breathe out slowly and let your belly fall.",
    "Keep the breaths gentle. You should never feel dizzy.",
  ],
  caution: "If this makes you more breathless, stop and use pursed-lip breathing instead. British Thoracic Society guidance says it should not be taught routinely to people with severe COPD.",
  sources: ["diaphragmaticCC", "bts2009", "lungAssoc"],
};

EX.acbt = {
  key: "acbt",
  mode: "lung",
  kind: "breathing",
  figure: "seated",
  aliases: ["active cycle of breathing technique", "active cycle of breathing", "acbt"],
  name: { en: "Active cycle of breathing", fil: "Active cycle of breathing (ACBT)" },
  dose: { en: "2 cycles (about 5 minutes), once or twice a day, or as your practitioner advises", fil: "2 ikot (mga 5 minuto), isa o dalawang beses sa isang araw, o ayon sa iyong praktisyuner" },
  summary: { en: "Each cycle: breathing control, 3 deep breaths, breathing control, 3 deep breaths, 2 huffs", fil: "Bawat ikot: kontroladong paghinga, 3 malalim na hinga, kontroladong paghinga, 3 malalim na hinga, 2 huff" },
  program: repeat(2, () => [
    ...breaths(3, { inn: 3, out: 4, how: "open", stage: "control" }),
    ...breaths(3, { inn: 4, hold: 3, out: 4, how: "open", stage: "expansion" }),
    ...breaths(2, { inn: 3, out: 4, how: "open", stage: "control" }),
    ...breaths(3, { inn: 4, hold: 3, out: 4, how: "open", stage: "expansion" }),
    ...breaths(2, { inn: 3, out: 4, how: "open", stage: "control" }),
    breath("in", 3, "nose", "huff"), breath("huff", 2, "open", "huff"),
    ...breaths(2, { inn: 3, out: 4, how: "open", stage: "control" }),
    breath("in", 3, "nose", "huff"), breath("huff", 2, "open", "huff"),
    ...breaths(3, { inn: 3, out: 4, how: "open", stage: "control" }),
  ]),
  whatIs: "A set cycle of three parts: gentle breathing control, deep chest-expansion breaths, and huffs. Used to loosen and move mucus.",
  why: "The deep breaths get air behind mucus, and the huffs move it up the airways so it can be cleared with less effort than repeated coughing.",
  steps: [
    "Sit upright and relaxed.",
    "Breathing control: breathe gently at your normal rate for 20 to 30 seconds, shoulders relaxed.",
    "Deep breaths: take 3 to 4 slow, deep breaths in through your nose, hold for about 3 seconds, then breathe out gently.",
    "Breathing control again, then 3 more deep breaths.",
    "Huff: take a medium breath in, then breathe out fast through an open mouth, as if steaming up a mirror. Do 1 to 2 huffs.",
    "If mucus is ready to come up, give one cough and spit it out. Then start the next cycle with breathing control.",
  ],
  caution: "Stop for breathing control whenever you feel tight or wheezy. Limit huffs to one or two at a time, and do not cough hard again and again.",
  sources: ["acbtHull", "acbtCuh"],
};

EX.huff = {
  key: "huff",
  mode: "lung",
  kind: "breathing",
  figure: "seated",
  aliases: ["huff coughing", "huff cough", "huffing"],
  name: { en: "Huff coughing", fil: "Huff na pag-ubo" },
  dose: { en: "3 sets when you feel mucus, up to 3 times a day", fil: "3 set kapag may plema, hanggang 3 beses sa isang araw" },
  summary: { en: "3 sets: deep breath in, short hold, a long huff, then 2 easy breaths", fil: "3 set: malalim na hinga, saglit na pigil, mahabang huff, at 2 magaang hinga" },
  program: [
    ...breaths(2, { inn: 3, out: 4, how: "open", stage: "control" }),
    ...repeat(3, () => [
      breath("in", 3, "nose", "huff"),
      breath("hold", 2, "nose", "huff"),
      breath("huff", 2, "open", "huff"),
      ...breaths(2, { inn: 3, out: 4, how: "open", stage: "control" }),
    ]),
  ],
  whatIs: "A breath out that is fast and open-mouthed but not a full cough, as if you were steaming up a mirror.",
  why: "It moves mucus up from the smaller airways while keeping them open, with less strain than a forceful cough.",
  steps: [
    "Sit upright with your chin slightly up and your mouth open.",
    "Breathe in slowly until your lungs are about three-quarters full.",
    "Hold for 2 to 3 seconds.",
    "Breathe out forcefully but steadily through your open mouth: a 'huff'.",
    "Do 2 easy breaths, then repeat. When mucus reaches your throat, cough once to clear it.",
    "Drinking water through the day keeps mucus thinner.",
  ],
  caution: "Huff, do not shout. Stop if you start to wheeze or feel dizzy.",
  sources: ["huffCC", "acbtCuh"],
};

EX.chest_expansion = {
  key: "chest_expansion",
  mode: "lung",
  kind: "breathing",
  figure: "standExpand",
  aliases: ["chest expansion breathing", "standing chest opening", "chest expansion", "thoracic expansion"],
  name: { en: "Chest expansion with arm raise", fil: "Pagbuka ng dibdib na may pagtaas ng braso" },
  dose: { en: "5 slow breaths, twice a day", fil: "5 mabagal na hinga, dalawang beses sa isang araw" },
  summary: { en: "5 deep breaths with arms opening, each followed by an easy breath", fil: "5 malalim na hinga habang bumubuka ang braso, at isang magaang hinga pagkatapos ng bawat isa" },
  program: [
    ...breaths(2, { inn: 3, out: 4, how: "open", stage: "warmup" }),
    ...repeat(5, () => [
      breath("in", 4, "nose", "expansion"),
      breath("hold", 2, "nose", "expansion"),
      breath("out", 6, "purse", "expansion"),
      breath("in", 3, "nose", "control"),
      breath("out", 4, "open", "control"),
    ]),
  ],
  whatIs: "Slow deep breaths in while the arms open out to the sides, so the lower ribs and chest expand fully.",
  why: "Opening the chest helps air reach the lower parts of the lungs and keeps the chest wall moving.",
  steps: [
    "Stand tall or sit upright, arms relaxed by your sides.",
    "Breathe in slowly through your nose while you open your arms out to the sides.",
    "Hold the breath for 2 seconds with your chest open.",
    "Breathe out slowly through pursed lips as you bring your arms back down.",
    "Take one easy breath before the next one. Stop if you feel dizzy.",
  ],
  sources: ["acbtHull", "lungAssoc"],
};

EX.shoulder_rolls = {
  key: "shoulder_rolls",
  mode: "both",
  kind: "warmup",
  figure: "front",
  aliases: ["shoulder rolls", "shoulder roll"],
  name: { en: "Shoulder rolls", fil: "Pag-ikot ng balikat" },
  dose: { en: "10 slow circles as a warm-up before breathing or walking", fil: "10 mabagal na ikot bilang pag-iinit bago huminga o maglakad" },
  summary: { en: "5 circles backwards, 5 forwards, 4 seconds each", fil: "5 ikot pabalik, 5 pasulong, 4 segundo bawat isa" },
  program: [
    reps("shoulderRolls", 5, 4, "back", "warmup"),
    reps("shoulderRolls", 5, 4, "fwd", "main"),
  ],
  whatIs: "Slow, full circles of the shoulders while you keep breathing evenly.",
  why: "Loosens the neck, shoulders and upper chest so the chest moves more freely when you breathe.",
  steps: [
    "Sit or stand tall with your arms hanging loosely.",
    "Lift both shoulders up towards your ears as you breathe in.",
    "Roll them back and down as you breathe out.",
    "Do 5 circles backwards, then 5 forwards.",
    "Keep your jaw and neck relaxed.",
  ],
  sources: ["nhsWarmup"],
};

EX.arm_circles = {
  key: "arm_circles",
  mode: "both",
  kind: "warmup",
  figure: "front",
  aliases: ["arm circles", "arm circle"],
  name: { en: "Arm circles", fil: "Pag-ikot ng braso" },
  dose: { en: "10 each way, as a warm-up", fil: "10 bawat direksyon, bilang pag-iinit" },
  summary: { en: "10 small circles forwards, a short rest, 10 backwards", fil: "10 maliit na ikot pasulong, maikling pahinga, 10 pabalik" },
  program: [
    reps("armCircles", 10, 2.5, "fwd", "warmup"),
    move("rest", 10, "rest", "rest", false),
    reps("armCircles", 10, 2.5, "back", "main"),
  ],
  whatIs: "Small, slow circles with both arms held out to the sides.",
  why: "Warms up the shoulders and upper body and gently raises the heart rate before walking or jogging.",
  steps: [
    "Stand tall with your arms out to the sides at shoulder height.",
    "Make small, slow circles forwards, breathing evenly.",
    "Lower your arms and rest for a few seconds.",
    "Lift them again and circle backwards.",
    "Keep the circles small and your shoulders relaxed. Lower your arms if they ache.",
  ],
  sources: ["nhsNewcastle"],
};

EX.marching = {
  key: "marching",
  mode: "both",
  kind: "cardio",
  figure: "side",
  aliases: ["marching on the spot", "seated marching", "marching in place", "marching"],
  name: { en: "Marching on the spot", fil: "Pagmartsa sa puwesto" },
  dose: { en: "About 6 minutes, once a day. Sit on a firm chair and lift your knees if standing is hard", fil: "Mga 6 minuto, isang beses sa isang araw. Umupo sa matibay na upuan at itaas ang tuhod kung mahirap tumayo" },
  summary: { en: "1 min slow march, 2 rounds of 90 s brisker march with 30 s rest, 1 min slow", fil: "1 min mabagal na martsa, 2 ikot ng 90 s mas mabilis na martsa na may 30 s pahinga, 1 min mabagal" },
  program: [
    move("march", 60, "easy", "warmup", false),
    ...repeat(2, () => [move("march", 90, "moderate", "main", false), move("rest", 30, "rest", "rest", false)]),
    move("march", 60, "easy", "cooldown", false),
  ],
  whatIs: "Lifting each knee in turn, as if marching, without moving forward.",
  why: "A gentle way to raise the heart rate and keep the hips and legs moving, indoors and in a small space.",
  steps: [
    "Stand tall next to a wall or a sturdy chair you can hold.",
    "Lift one knee, then lower it and lift the other, swinging your arms gently.",
    "Start slowly, then march a little faster and lift your knees a little higher.",
    "Keep breathing steadily. You should be able to talk.",
    "Slow down for the last minute.",
  ],
  sources: ["nhsWarmup", "who2020"],
};

EX.gentle_walk = {
  key: "gentle_walk",
  mode: "both",
  kind: "cardio",
  figure: "side",
  aliases: ["gentle walking", "easy walking", "paced walking with breathing", "paced walking"],
  name: { en: "Easy walking", fil: "Magaang paglalakad" },
  dose: { en: "10 minutes on most days. Add 1 to 2 minutes a week while it still feels easy", fil: "10 minuto sa karamihan ng araw. Magdagdag ng 1 hanggang 2 minuto bawat linggo habang magaan pa ang pakiramdam" },
  summary: { en: "2 min slow, 6 min at an easy pace, 2 min slow", fil: "2 min mabagal, 6 min sa magaang bilis, 2 min mabagal" },
  program: [
    move("walk", 120, "easy", "warmup"),
    move("walk", 360, "easy", "main"),
    move("walk", 120, "easy", "cooldown"),
  ],
  whatIs: "Walking on flat ground at a pace where you can still talk in full sentences.",
  why: "Regular walking improves stamina and helps the heart and lungs. It is the base of most pulmonary and cardiac rehabilitation programs.",
  steps: [
    "Wear comfortable shoes and walk on flat, safe ground.",
    "Start slowly for the first 1 to 2 minutes.",
    "Walk at an easy pace where you can still talk. Let your arms swing.",
    "If you feel breathless, slow down and use pursed-lip breathing.",
    "Finish with 1 to 2 minutes of slow walking.",
  ],
  sources: ["nhsWalking", "atsers2013", "cdcIntensity"],
};

EX.brisk_walk = {
  key: "brisk_walk",
  mode: "both",
  kind: "cardio",
  figure: "side",
  aliases: ["brisk walking intervals", "brisk walking", "brisk walk"],
  name: { en: "Brisk walking intervals", fil: "Mabilis na paglalakad na may pahinga" },
  dose: { en: "3 to 5 days a week. Over time, work up to 150 minutes a week of moderate activity", fil: "3 hanggang 5 araw bawat linggo. Unti-unting umabot sa 150 minuto bawat linggo ng katamtamang aktibidad" },
  summary: { en: "3 min easy, 4 rounds of 3 min brisk and 1 min easy, 3 min easy", fil: "3 min magaan, 4 na ikot ng 3 min mabilis at 1 min magaan, 3 min magaan" },
  program: [
    move("walk", 180, "easy", "warmup"),
    ...repeat(4, () => [move("brisk", 180, "moderate", "main"), move("walk", 60, "easy", "main")]),
    move("walk", 180, "easy", "cooldown"),
  ],
  whatIs: "Walking that alternates brisk minutes, where you breathe harder but can still talk, with easy minutes.",
  why: "Intervals let you reach a moderate effort, the level that guidelines link to better heart and lung health, with regular recovery. Pulmonary rehabilitation uses intervals for people who cannot keep up a steady pace.",
  steps: [
    "Walk at an easy pace for 3 minutes to warm up.",
    "Speed up to a brisk walk: you can talk, but not sing.",
    "After 3 minutes, slow to an easy walk for 1 minute.",
    "Repeat 4 times, then walk easily for 3 minutes to cool down.",
    "Slow down at any time if you can't talk.",
  ],
  sources: ["who2020", "cdcIntensity", "atsers2013", "nhsWalking"],
};

EX.jog_in_place = {
  key: "jog_in_place",
  mode: "both",
  kind: "cardio",
  figure: "side",
  aliases: ["light jogging in place", "jogging in place", "jog in place", "light jogging"],
  name: { en: "Light jogging in place", fil: "Magaang pag-jog sa puwesto" },
  dose: { en: "3 times a week, with a rest day between", fil: "3 beses bawat linggo, may pahingang araw sa pagitan" },
  summary: { en: "2 min march, 3 rounds of 40 s jog and 20 s march, 2 min easy", fil: "2 min martsa, 3 ikot ng 40 s jog at 20 s martsa, 2 min magaan" },
  program: [
    move("march", 120, "easy", "warmup", false),
    ...repeat(3, () => [move("jog", 40, "hard", "main", false), move("march", 20, "easy", "main", false)]),
    move("march", 120, "easy", "cooldown", false),
  ],
  whatIs: "A light jog on the spot in short rounds, with marching in between.",
  why: "Short rounds raise the heart rate to a moderate-to-vigorous level for a little while, then let it settle. It builds stamina safely and needs no outdoor space.",
  steps: [
    "Clear a space and wear supportive shoes. Have water nearby.",
    "March on the spot for 2 minutes to warm up.",
    "Jog lightly on the spot for 40 seconds: small steps, land softly on the balls of your feet, elbows bent.",
    "March for 20 seconds, then jog again. Do 3 rounds.",
    "March slowly for 2 minutes to cool down.",
  ],
  caution: "You should still be able to say short sentences while jogging. If you can't, march instead.",
  sources: ["who2020", "cdcIntensity", "ahaAdults"],
};

EX.walk_jog = {
  key: "walk_jog",
  mode: "both",
  kind: "cardio",
  figure: "side",
  aliases: ["walk-jog intervals", "walk jog intervals", "walk-jog", "couch to 5k"],
  name: { en: "Walk-jog intervals", fil: "Paglakad at pag-jog na salitan" },
  dose: { en: "3 times a week, with a rest day between. Stay at this step for at least a week", fil: "3 beses bawat linggo, may pahingang araw sa pagitan. Manatili sa hakbang na ito nang hindi bababa sa isang linggo" },
  summary: { en: "5 min brisk walk, 7 rounds of 60 s jog and 90 s walk, 5 min easy walk", fil: "5 min mabilis na lakad, 7 ikot ng 60 s jog at 90 s lakad, 5 min magaang lakad" },
  program: [
    move("brisk", 300, "moderate", "warmup"),
    ...repeat(7, () => [move("jog", 60, "hard", "main"), move("walk", 90, "easy", "main")]),
    move("walk", 300, "easy", "cooldown"),
  ],
  whatIs: "A beginner running session that alternates 1 minute of gentle jogging with 1.5 minutes of walking. It follows week 1 of the NHS Couch to 5K plan.",
  why: "Running in short, repeated bouts builds fitness gradually and lets beginners reach vigorous activity safely.",
  steps: [
    "Walk briskly for 5 minutes to warm up.",
    "Jog gently for 60 seconds: a slow, relaxed pace where you can still say short sentences.",
    "Walk for 90 seconds to recover.",
    "Repeat 7 times. The app tells you when to switch.",
    "Walk easily for 5 minutes to cool down. Rest a day before the next session.",
  ],
  caution: "Move on to longer jogs only when your practitioner agrees and this session feels comfortable 3 times in a row.",
  sources: ["c25k", "who2020", "cdcIntensity"],
};

// Kept so plans saved before 30 Nov still open with their own pattern.
EX.box_breathing = {
  key: "box_breathing",
  mode: "lung",
  kind: "breathing",
  figure: "seated",
  legacy: true,
  aliases: ["box breathing"],
  name: { en: "Box breathing", fil: "Box breathing" },
  dose: { en: "3 minutes", fil: "3 minuto" },
  summary: { en: "Breathe in 4 s, hold 4 s, out 4 s, rest", fil: "Huminga 4 s, pigil 4 s, palabas 4 s, pahinga" },
  program: [
    ...breaths(2, { inn: 4, hold: 2, out: 4, how: "open", stage: "warmup" }),
    ...breaths(8, { inn: 4, hold: 4, out: 4, how: "open", stage: "main" }),
    ...breaths(2, { inn: 4, out: 4, how: "open", stage: "cooldown" }),
  ],
  whatIs: "Even breathing with equal counts in, held and out.",
  why: "A relaxation technique that can steady breathing. It is not a treatment for a lung condition, so newer plans use pursed-lip breathing instead.",
  steps: [
    "Sit upright and let your shoulders drop.",
    "Breathe in through your nose for a count of four.",
    "Hold gently for a count of four.",
    "Breathe out for a count of four.",
    "Stop holding your breath if it makes you breathless or dizzy.",
  ],
  sources: ["boxCC"],
};

export const EXERCISES = EX;

// ---------------------------------------------------------------- lookups
const normalize = (s) => String(s || "").toLowerCase().replace(/[^a-z0-9]+/g, " ").trim();
const BY_ALIAS = {};
Object.values(EX).forEach((e) => {
  BY_ALIAS[normalize(e.key)] = e;
  BY_ALIAS[normalize(e.name.en)] = e;
  e.aliases.forEach((a) => { BY_ALIAS[normalize(a)] = e; });
});

// Plans saved before 30 Nov 2026 name an exercise without a key, and a
// practitioner may already have approved its old length. Those keep exactly
// the length that was approved.
const LEGACY_PROGRAMS = {
  "seated marching": [
    move("march", 30, "easy", "warmup", false),
    move("march", 60, "moderate", "main", false),
    move("march", 30, "easy", "cooldown", false),
  ],
  "gentle walking": [move("walk", 60, "easy", "warmup"), move("walk", 180, "easy", "main"), move("walk", 60, "easy", "cooldown")],
  "paced walking with breathing": [move("walk", 60, "easy", "warmup"), move("walk", 180, "easy", "main"), move("walk", 60, "easy", "cooldown")],
};

// Finds an exercise by its saved key, or by any name it has had.
export function findExercise(keyOrName, name) {
  if (keyOrName && EX[keyOrName]) return EX[keyOrName];
  const byName = (keyOrName && BY_ALIAS[normalize(keyOrName)]) || (name && BY_ALIAS[normalize(name)]) || null;
  if (!byName) return null;
  const legacy = LEGACY_PROGRAMS[normalize(name || keyOrName)];
  return legacy ? { ...byName, program: legacy, legacy: true } : byName;
}

export const exName = (ex, lang) => (ex ? ex.name[lang] || ex.name.en : "");
export const exText = (obj, lang) => (obj ? obj[lang] || obj.en : "");

// Total time and counts, for cards and the practitioner view.
export function programInfo(ex) {
  if (!ex) return null;
  const p = ex.program;
  const seconds = p.reduce((s, g) => s + g.sec, 0);
  return {
    seconds,
    minutes: Math.max(1, Math.round(seconds / 60)),
    breaths: p.filter((g) => g.t === "breath" && g.cue === "in").length,
    huffs: p.filter((g) => g.t === "breath" && g.cue === "huff").length,
    jogRounds: p.filter((g) => g.t === "move" && g.move === "jog").length,
    reps: p.filter((g) => g.t === "reps").reduce((s, g) => s + g.reps, 0),
  };
}

// The animation variant to show for a segment of an exercise.
export function figureFor(ex, seg) {
  if (!seg) return ex?.figure === "front" ? "frontIdle" : ex?.figure === "standExpand" ? "standExpand" : ex?.figure === "seated" ? "seated" : "stand";
  if (seg.t === "breath") return ex.figure === "standExpand" ? "standExpand" : "seated";
  if (seg.t === "reps") return seg.move;
  if (seg.move === "rest") return ex.figure === "front" ? "frontIdle" : "stand";
  return seg.move; // walk | brisk | jog | march
}

// The representative segment used for previews (first "main" segment).
export function previewSegment(ex) {
  if (!ex) return null;
  return ex.program.find((g) => g.stage === "main" && g.move !== "rest") || ex.program[0];
}

// ---------------------------------------------------------------- plans
// A screening rule, not a diagnosis: the usual resting heart rate is about 60
// to 100 BPM in adults (a fit adult may sit near 50), and higher in children,
// so the limits follow age when the profile has one. A rate outside them only
// means "light activity until a practitioner checks it".
function restingRange(age) {
  const a = Number(age);
  if (Number.isFinite(a) && a > 0 && a < 10) return [60, 120];
  if (Number.isFinite(a) && a >= 10 && a < 18) return [55, 105];
  return [50, 100];
}

const item = (key, why) => ({
  key,
  name: EX[key].name.en,
  description: EX[key].dose.en,
  why,
  status: "pending_review",
});

// Chooses the exercises for a recording. The rules are deliberately simple and
// are written into each exercise's "why", so a practitioner can see them.
//   lung: { mode: "lung", classification, severity, age }
//   heart: { mode: "heart", heart: HeartAnalysis | null, age }
export function planFor({ mode, classification, severity, heart, age }) {
  const a = Number(age);
  const olderAdult = Number.isFinite(a) && a >= 65;
  const jogOrWalk = (why) =>
    olderAdult
      ? item("brisk_walk", why + " Brisk walking is suggested instead of jogging for people aged 65 or over until a practitioner advises otherwise.")
      : item("jog_in_place", why);

  if (mode === "heart") {
    const rate = heart?.heart_rate_bpm;
    const [lo, hi] = restingRange(age);
    if (!heart) {
      return {
        level: "light",
        recommendation: "Light activity only until the heart sound has been analysed and reviewed.",
        reason: "The heart-sound analysis has not been run yet, so only light activity is suggested. Jogging can be added after the analysis and a practitioner's review.",
        exercises: [
          item("arm_circles", "Light warm-up."),
          item("marching", "Light activity while the heart sound has not been analysed."),
          item("gentle_walk", "Light activity while the heart sound has not been analysed."),
        ],
      };
    }
    if (heart.murmur_flag) {
      return {
        level: "light",
        recommendation: "Light activity only. Jogging waits until a practitioner has listened to the possible murmur.",
        reason: "The screening flagged a possible murmur. ACSM screening guidance lists a heart murmur among the signs that call for medical clearance before exercise, so until a practitioner has listened to it and cleared you, only light activity is suggested; jogging is left out.",
        exercises: [
          item("diaphragmatic", "Relaxed breathing; no strain on the heart."),
          item("gentle_walk", "Light activity only, because a possible murmur was flagged."),
          item("arm_circles", "Light mobility."),
        ],
      };
    }
    if (!rate || rate < lo || rate > hi) {
      const why = rate
        ? `The estimated heart rate (${rate} BPM) is outside the usual resting range of ${lo} to ${hi} BPM, so only light activity is suggested until a practitioner checks it.`
        : "The heart rate could not be measured from this recording, so only light activity is suggested.";
      return {
        level: "light",
        recommendation: "Light activity only until a practitioner checks the heart rate.",
        reason: why,
        exercises: [
          item("marching", why),
          item("gentle_walk", why),
          item("arm_circles", "Light mobility."),
        ],
      };
    }
    const ok = `No murmur was flagged and the estimated heart rate (${rate} BPM) is in the usual resting range.`;
    return {
      level: "full",
      recommendation: olderAdult
        ? "A progressive aerobic plan: warm-up, marching and brisk walking intervals."
        : "A progressive aerobic plan: warm-up, marching, jogging intervals and walk-jog intervals.",
      reason: olderAdult
        ? `${ok} The plan builds up from a warm-up to brisk walking intervals, at an effort where you can still talk.`
        : `${ok} The plan builds up from a warm-up to jogging intervals, at an effort where you can still talk.`,
      exercises: [
        item("arm_circles", "Warm-up before every session."),
        item("marching", "Low-impact cardio and a warm-up for jogging."),
        jogOrWalk(ok),
        olderAdult ? item("gentle_walk", "Steady walking on rest days.") : item("walk_jog", `${ok} A beginner walk-jog plan for outdoors.`),
      ],
    };
  }

  // Lung plans. A severe rating from the severity assessment keeps the plan to
  // breathing techniques only.
  const severe = /severe|high/i.test(String(severity || ""));
  const plans = {
    normal: {
      reason: "No abnormal lung sound was flagged. These keep the chest mobile and build fitness, at an effort where you can still talk.",
      exercises: [
        item("pursed_lip", "A technique to use whenever you feel breathless during activity."),
        item("shoulder_rolls", "Warm-up."),
        item("brisk_walk", "Builds towards the recommended 150 minutes of moderate activity a week."),
        olderAdult
          ? item("marching", "Low-impact cardio. Jogging is left out for people aged 65 or over until a practitioner advises otherwise.")
          : item("jog_in_place", "No abnormal lung sound was flagged, so short jogging rounds are included."),
      ],
    },
    crackles: {
      reason: "A possible crackling pattern was flagged, which can come with mucus in the airways. These techniques help loosen and clear it, and easy walking helps move it.",
      exercises: [
        item("acbt", "Airway clearance for a possible crackling pattern."),
        item("huff", "Clears mucus with less strain than coughing."),
        item("chest_expansion", "Helps air reach the lower lungs."),
        item("gentle_walk", "Light activity helps loosen mucus. No jogging until reviewed."),
      ],
    },
    wheezing: {
      reason: "A possible wheezing pattern was flagged, which often means narrowed airways. These techniques ease breathlessness; walking stays easy with a long warm-up, because hard exercise can trigger wheezing.",
      exercises: [
        item("pursed_lip", "Keeps airways open longer while breathing out."),
        item("diaphragmatic", "Slows and relaxes breathing."),
        item("shoulder_rolls", "Warm-up."),
        item("gentle_walk", "Easy pace throughout, which also works as the warm-up the ATS recommends before harder exercise. Keep a reliever inhaler with you if you have one."),
      ],
    },
    wheezing_crackles: {
      reason: "Possible wheezing and crackles were both flagged. These techniques keep the airways open and help clear mucus.",
      exercises: [
        item("pursed_lip", "Keeps airways open longer while breathing out."),
        item("acbt", "Airway clearance."),
        item("chest_expansion", "Helps air reach the lower lungs."),
        item("gentle_walk", "Light activity only until reviewed."),
      ],
    },
    other_abnormal: {
      reason: "An abnormal sound was flagged. Only a breathing technique is suggested until a practitioner has reviewed the recording.",
      exercises: [item("pursed_lip", "Safe breathing technique while awaiting review.")],
    },
  };
  const plan = plans[classification];
  if (!plan) {
    return {
      level: "none",
      recommendation: "Await practitioner review before starting any new exercises.",
      reason: "The AI model could not confidently classify the recording.",
      exercises: [],
    };
  }
  let exercises = plan.exercises;
  let reason = plan.reason;
  if (severe) {
    exercises = exercises.filter((e) => EX[e.key].kind === "breathing");
    reason += " Walking and jogging are left out because the severity was rated high.";
  }
  return {
    level: "lung",
    recommendation: exercises.map((e) => `${e.name} — ${e.description}`).join(". "),
    reason,
    exercises,
  };
}
