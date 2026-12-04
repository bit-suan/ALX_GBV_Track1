export interface StaticEmergencyContact {
  id: string;
  group: "danger_now" | "medical_help" | "talk_to_person";
  label: string;
  number: string;
  notes: string;
  verified: boolean;
  verifier: string | null;
  lastVerifiedDate: string | null;
}

export const STATIC_EMERGENCY_NOTICE =
  "Kelela does not monitor, track, dispatch, or contact anyone on your behalf. " +
  "No location or login is needed here.";

export const STATIC_EMERGENCY_FALLBACK =
  "Go to the nearest hospital or police unit, or tell a trusted person in words you choose.";

const RAW_STATIC_CONTACTS: readonly StaticEmergencyContact[] = [
  {
    id: "et-police-991",
    group: "danger_now",
    label: "Police (Pending Federal Police verification)",
    number: "991",
    notes: "Conflicting source numbers; hidden until verified.",
    verified: false,
    verifier: null,
    lastVerifiedDate: null,
  },
  {
    id: "et-ambulance-907",
    group: "medical_help",
    label: "Ambulance (Pending verification)",
    number: "907",
    notes: "Pending direct verification.",
    verified: false,
    verifier: null,
    lastVerifiedDate: null,
  },
  {
    id: "et-hotline-7711",
    group: "talk_to_person",
    label: "National GBV Hotline (EWLA — verify operating hours)",
    number: "7711",
    notes: "Confidential advice in Amharic, Afaan Oromoo, and Tigrinya. Not an emergency dispatch service.",
    verified: true,
    verifier: "SRS v3.0 Baseline (UNFPA Ethiopia R1-R4)",
    lastVerifiedDate: "2026-12-01",
  },
];

/**
 * SRS FR-31: Never display unverified or expired numbers.
 */
export function getVisibleEmergencyContacts(
  referenceDate: Date = new Date("2026-12-04T00:00:00Z"),
  maxAgeDays = 90,
): StaticEmergencyContact[] {
  return RAW_STATIC_CONTACTS.filter((entry) => {
    if (!entry.verified || !entry.verifier || !entry.lastVerifiedDate) {
      return false;
    }
    const verifiedAt = new Date(entry.lastVerifiedDate);
    const ageDays = (referenceDate.getTime() - verifiedAt.getTime()) / (1000 * 60 * 60 * 24);
    return ageDays >= 0 && ageDays <= maxAgeDays;
  });
}
