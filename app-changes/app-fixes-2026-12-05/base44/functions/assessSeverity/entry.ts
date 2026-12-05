import { createClientFromRequest } from 'npm:@base44/sdk@0.8.44';

const CLASSIFICATIONS = ["normal", "crackles", "wheezing", "wheezing_crackles", "other_abnormal", "undetermined"];
const SEVERITIES = ["normal", "mild", "moderate", "severe"];

// Hourly cap per user (28 Nov 2026). Each call uses a paid AI model, so a signed-in
// user may make at most HOURLY_LIMIT calls per clock hour. A full exam is 12-14
// recordings, so the cap is well above normal use. Over the cap the function answers
// 429 and the app falls back to its rule-based severity (SessionDetail.jsx).
const HOURLY_LIMIT = 40;

async function countCall(sr, userId) {
  const key = `${userId}:assessSeverity:${Math.floor(Date.now() / 3600000)}`;
  const rows = await sr.entities.UsageCounter.filter({ key });
  const list = Array.isArray(rows) ? rows : rows?.items || [];
  const row = list[0];
  if (row && (row.count || 0) >= HOURLY_LIMIT) return false;
  if (row) await sr.entities.UsageCounter.update(row.id, { count: (row.count || 0) + 1 });
  else await sr.entities.UsageCounter.create({ key, count: 1 });
  return true;
}

// 5 Dec 2026: the observations are written in screening language. Earlier wording
// let the model describe the patient's lungs ("your lungs sound healthy") and explain
// a "severity" as if it were a clinical grade. The paragraph now reports only what the
// classifier flagged in this one recording and hands the judgement to the practitioner.
export default async function(req) {
  try {
    const base44 = createClientFromRequest(req);
    const user = await base44.auth.me();
    if (!user) return Response.json({ error: 'Unauthorized' }, { status: 401 });

    const body = await req.json();
    const classification = String(body.classification || "");
    const confidence = Number(body.confidence);
    if (!CLASSIFICATIONS.includes(classification) || !Number.isFinite(confidence) || confidence < 0 || confidence > 100) {
      return Response.json({ error: 'Invalid input' }, { status: 400 });
    }

    if (!(await countCall(base44.asServiceRole, user.id))) {
      return Response.json({ error: 'too_many_requests', limit_per_hour: HOURLY_LIMIT }, { status: 429 });
    }

    const symptoms = String(body.symptoms || "").slice(0, 500);
    const age = Number.isFinite(Number(body.age)) ? Number(body.age) : null;
    const sex = String(body.sex || "").slice(0, 30);
    const medicalHistory = String(body.medicalHistory || "").slice(0, 1500);
    const familyHistory = String(body.familyHistory || "").slice(0, 1500);
    const language = body.language === "fil" ? "Filipino" : "English";

    const prompt = `You are a decision-support assistant for a lung-sound screening research platform. A machine-learning lung-sound classifier analysed one recording from one chest site. Its output is not validated for diagnosis. Using the classifier output and patient context below, give a screening flag level and write a short plain-language note for the patient.

Classifier output:
- Detected sound pattern: ${classification}
- Classifier score: ${confidence}%

Patient context:
- Age: ${age ?? "unknown"}
- Sex: ${sex || "unknown"}
- Reported symptoms: ${symptoms || "none reported"}
- Medical history (question: answer pairs): ${medicalHistory || "not provided"}
- Family history (question: answer pairs): ${familyHistory || "not provided"}

Instructions:
1. severity is a screening flag level, one of: normal, mild, moderate, severe. Use "normal" only when the pattern is normal. Weigh the pattern, the score, symptoms and risk factors from history. Be conservative: reserve "severe" for an abnormal pattern combined with concerning symptoms or significant risk factors.
2. observations: 2-3 short sentences in ${language}, plain language a patient can understand, written as a screening result about this recording, never about the patient's body.
   - Say what the classifier flagged, using hedged words such as "may contain" or "flagged". Example: "The classifier flagged a possible wheeze in this recording."
   - For a normal pattern, say only that no abnormal lung sound was flagged in this recording. Never say the lungs are healthy, normal, clear, fine or improving.
   - For an undetermined pattern, say the classifier could not tell which sound pattern this recording has.
   - Never name a disease or condition, never suggest a cause, and never say the patient has, or does not have, anything.
   - You may mention one reported symptom only to say the practitioner will consider it together with the recording.
   - Do not mention percentages or the flag level.
   - End with one sentence saying a practitioner will review this recording.
3. Use only the facts given above. Never mention a medication, treatment, condition, test result, habit or symptom that is not stated in the patient context; if something is not provided, do not guess it or refer to it.`;

    const result = await base44.asServiceRole.integrations.Core.InvokeLLM({
      prompt,
      response_json_schema: {
        type: "object",
        properties: {
          severity: { type: "string", enum: SEVERITIES },
          observations: { type: "string" },
        },
        required: ["severity", "observations"],
      },
    });

    const severity = SEVERITIES.includes(result?.severity) ? result.severity : null;
    const observations = typeof result?.observations === "string" ? result.observations.slice(0, 2000) : null;
    if (!severity || !observations) {
      return Response.json({ error: 'LLM returned invalid result' }, { status: 502 });
    }
    return Response.json({ severity, observations });
  } catch (error) {
    return Response.json({ error: error.message }, { status: 500 });
  }
}
