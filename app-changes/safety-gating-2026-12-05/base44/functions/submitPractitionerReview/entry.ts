import { createClientFromRequest } from 'npm:@base44/sdk@0.8.52';

const ALLOWED_DECISIONS = ["approved", "disapproved", "needs_review"];

function combinedStatus(exercises) {
  if (!exercises || exercises.length === 0) return "pending_review";
  const statuses = exercises.map((e) => e.status);
  if (statuses.every((s) => s === "approved")) return "approved";
  if (statuses.every((s) => s === "disapproved")) return "disapproved";
  if (statuses.every((s) => s === "pending_review")) return "pending_review";
  return "needs_review";
}

/**
 * Records a practitioner's review of a patient's recommended exercises.
 *
 * This is the only path that writes a review: PractitionerReview cannot be
 * created from the browser, so the review is written here with the service
 * role, after these checks:
 *   - the caller is a verified practitioner;
 *   - the recording was actually sent to the caller: a submission names them
 *     and the recording is assigned to them, and the caller is not reviewing
 *     a recording of their own;
 *   - the recording's auscultation mode is inside the specializations they are
 *     authorized for, so a cardiac practitioner cannot approve a respiratory
 *     plan (or vice versa) by tampering with the frontend.
 *
 * 5 Dec 2026 safety gating: patients see AI results and plans only after a
 * review. A recording with no exercises to decide (a flagged murmur gets no
 * automatic plan; an undetermined lung result; or no plan record at all) is
 * reviewed with `markReviewed: true` and no decisions: one review record
 * (exercise_index -1) carries the practitioner's note, and the case counts as
 * reviewed. Requests without markReviewed behave exactly as before.
 */
export default async function(req: Request): Promise<Response> {
  try {
    const base44 = createClientFromRequest(req);
    const user = await base44.auth.me();
    if (!user) return Response.json({ error: 'Unauthorized' }, { status: 401 });

    const body = await req.json().catch(() => ({}));
    const sessionId = body?.sessionId;
    const exerciseDecisions = Array.isArray(body?.exerciseDecisions) ? body.exerciseDecisions : [];
    const updatedExercises = Array.isArray(body?.updatedExercises) ? body.updatedExercises : [];
    const overallComment = typeof body?.overallComment === 'string' ? body.overallComment : '';
    const markReviewed = body?.markReviewed === true && exerciseDecisions.length === 0;

    if (!sessionId || (!markReviewed && exerciseDecisions.length === 0)) {
      return Response.json({ error: 'sessionId and exerciseDecisions are required' }, { status: 400 });
    }
    if (!exerciseDecisions.every((d) => ALLOWED_DECISIONS.includes(d?.decision))) {
      return Response.json({ error: 'Invalid decision value' }, { status: 400 });
    }

    const myProfiles = await base44.entities.PractitionerProfile.filter({ created_by_id: user.id });
    const myProfile = myProfiles[0];
    if (!myProfile) {
      return Response.json({ error: 'Practitioner profile not found' }, { status: 403 });
    }
    if (myProfile.verification_status !== 'verified') {
      return Response.json({ error: 'Practitioner is not verified' }, { status: 403 });
    }

    const session = await base44.entities.AuscultationSession.get(sessionId);
    if (!session) return Response.json({ error: 'Session not found' }, { status: 404 });

    // The recording must have been sent to this practitioner.
    const subs = await base44.entities.SessionSubmission.filter({
      session_id: sessionId,
      practitioner_id: user.id,
    });
    const assigned = Array.isArray(session.practitioner_ids) && session.practitioner_ids.includes(user.id);
    if (!subs[0] || !assigned) {
      return Response.json({ error: 'This recording was not sent to you for review' }, { status: 403 });
    }
    if (session.created_by_id === user.id) {
      return Response.json({ error: 'You cannot review your own recording' }, { status: 403 });
    }

    const mode = session.mode === 'heart' ? 'heart' : 'lung';
    const required = mode === 'heart' ? 'cardiac' : 'respiratory';
    const authorized = Array.isArray(myProfile.specialization_types) ? myProfile.specialization_types : [];
    if (authorized.length > 0 && !authorized.includes(required)) {
      return Response.json(
        { error: `Not authorized to review ${required} cases` },
        { status: 403 }
      );
    }

    const recs = await base44.entities.AIRecommendation.filter({ session_id: sessionId });
    const rec = recs[0];
    if (!rec && !markReviewed) return Response.json({ error: 'No recommendation found for this session' }, { status: 404 });

    const now = new Date().toISOString();
    // The name the admin verified (28 Nov 2026): reviews were signed with the
    // account's username, which is often an e-mail handle.
    const practitionerName = myProfile.full_name || user.full_name || user.email;

    let combined;
    if (markReviewed) {
      // Only when there is nothing to decide: a plan with exercises needs a
      // decision on each one.
      if (rec && Array.isArray(rec.exercises) && rec.exercises.length > 0) {
        return Response.json({ error: 'This plan has exercises: decide each one' }, { status: 400 });
      }
      await base44.asServiceRole.entities.PractitionerReview.create({
        recommendation_id: rec ? rec.id : sessionId,
        session_id: sessionId,
        patient_id: session.patient_id,
        practitioner_id: user.id,
        practitioner_name: practitionerName,
        decision: 'approved',
        comment: '',
        exercise_index: -1,
        review_comment: overallComment,
        reviewed_at: now,
      });
      combined = 'approved';
    } else {
      // Written with the service role: the browser is not allowed to create
      // reviews, so an approval can only come from this checked path.
      await base44.asServiceRole.entities.PractitionerReview.bulkCreate(
        exerciseDecisions.map((dec) => ({
          recommendation_id: rec.id,
          session_id: sessionId,
          patient_id: session.patient_id,
          practitioner_id: user.id,
          practitioner_name: practitionerName,
          decision: dec.decision,
          comment: dec.comment || '',
          exercise_index: dec.index ?? 0,
          review_comment: overallComment,
          reviewed_at: now,
        }))
      );

      // Only the statuses change here. Each exercise keeps its other fields, such
      // as its exercise-library key and the rule that chose it (30 Nov 2026).
      const current = Array.isArray(rec.exercises) ? rec.exercises : [];
      const merged = updatedExercises.map((ex, i) => ({ ...(current[i] || {}), ...(ex || {}) }));
      combined = combinedStatus(merged);
      if (merged.length > 0) {
        await base44.entities.AIRecommendation.update(rec.id, { exercises: merged });
      }
    }

    await base44.entities.SessionSubmission.update(subs[0].id, { submission_status: combined });

    // Keep a patient-facing overall status on the session (first review wins).
    if (session.submission_status === 'pending_review') {
      await base44.entities.AuscultationSession.update(sessionId, {
        submission_status: combined,
        status: 'reviewed',
      });
    }

    // The patient's alert stores the recording's mode and the outcome instead of
    // fixed wording, so it reads in whichever language the patient is using.
    await base44.entities.Notification.create({
      user_id: session.patient_id,
      type: 'review',
      mode,
      decision: combined === 'pending_review' ? 'needs_review' : combined,
      title: 'Recommendation reviewed',
      message: mode === 'heart'
        ? 'Your practitioner has reviewed your heart sound recording.'
        : markReviewed
          ? 'Your practitioner has reviewed your lung sound recording.'
          : 'Your practitioner has reviewed your respiratory exercises.',
      related_id: sessionId,
    });

    return Response.json({ ok: true, status: combined });
  } catch (error) {
    return Response.json({ error: error.message }, { status: 500 });
  }
}
