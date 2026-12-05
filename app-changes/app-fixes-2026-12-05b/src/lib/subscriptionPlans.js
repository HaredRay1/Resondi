export const ANNUAL_MULTIPLIER = 11;

export const PLANS = [
  {
    tier: "essential",
    name: "Essential",
    tagline: "Personal monitoring",
    monthly: 1500,
    features: [
      "Guided lung & heart recordings",
      "AI sound classification",
      "Recording history and trends",
      "Export your health history as PDF",
      // 5 Dec 2026 (user decision of 2 Nov, confirmed 5 Dec): same-site comparison belongs in Essential.
      "Site-by-site comparison over time",
    ],
  },
  {
    tier: "plus",
    name: "Plus",
    tagline: "Adds practitioner review",
    monthly: 2500,
    features: [
      "Everything in Essential",
      "Share recordings with 1 practitioner",
      "Practitioner-approved exercise plans",
      "Follow-up appointment requests",
    ],
  },
  {
    tier: "pro",
    name: "Pro",
    tagline: "Faster specialist access",
    monthly: 3500,
    features: [
      "Everything in Plus",
      "Share with up to 3 practitioners",
      "Priority review queue",
    ],
  },
  {
    tier: "clinic",
    name: "Clinic",
    tagline: "For families and clinics",
    monthly: 5000,
    features: [
      "Everything in Pro",
      "Unlimited practitioner collaboration",
      "Family profiles and caregiver access",
      "Clinic-wide trend reporting",
    ],
  },
];

export const STATUS_LABELS = {
  pending: "Checkout pending",
  active: "Active",
  trialing: "Trial",
  past_due: "Payment past due",
  unpaid: "Payment required",
  canceled: "Canceled",
  incomplete: "Incomplete",
  incomplete_expired: "Expired",
  paused: "Paused",
};

export function findPlan(tier) {
  return PLANS.find((p) => p.tier === tier) || null;
}

export function priceFor(plan, period) {
  return period === "annual" ? plan.monthly * ANNUAL_MULTIPLIER : plan.monthly;
}

export function formatPeso(amount) {
  return `₱${Number(amount).toLocaleString("en-PH")}`;
}