import { StatusBadge } from "@kelela/ui";
import {
  STATIC_EMERGENCY_FALLBACK,
  STATIC_EMERGENCY_NOTICE,
  getVisibleEmergencyContacts,
} from "../shared/emergency/staticEmergencyData";

export function EmergencyPage() {
  const visibleContacts = getVisibleEmergencyContacts();
  const dangerContacts = visibleContacts.filter((c) => c.group === "danger_now");
  const medicalContacts = visibleContacts.filter((c) => c.group === "medical_help");
  const talkContacts = visibleContacts.filter((c) => c.group === "talk_to_person");

  return (
    <>
      <h1 id="page-heading" tabIndex={-1}>
        Get help now
      </h1>

      <div className="kelela-card" role="note">
        <p>
          <StatusBadge status="IMPL" label="Static page — works without AI or database" />
        </p>
        <p>{STATIC_EMERGENCY_NOTICE}</p>
      </div>

      <section className="kelela-card" aria-labelledby="danger-heading">
        <h2 id="danger-heading">1. If you are in danger right now</h2>
        {dangerContacts.length > 0 ? (
          <ul>
            {dangerContacts.map((c) => (
              <li key={c.id}>
                <strong>{c.label}:</strong> {c.number} — {c.notes} (Verified{" "}
                {c.lastVerifiedDate})
              </li>
            ))}
          </ul>
        ) : (
          <p>{STATIC_EMERGENCY_FALLBACK}</p>
        )}
      </section>

      <section className="kelela-card" aria-labelledby="medical-heading">
        <h2 id="medical-heading">2. Medical help</h2>
        <p>
          If there has been sexual violence, go to a hospital One-Stop Centre or health facility as
          soon as you can — and it is still worth going later.
        </p>
        {medicalContacts.length > 0 ? (
          <ul>
            {medicalContacts.map((c) => (
              <li key={c.id}>
                <strong>{c.label}:</strong> {c.number} — {c.notes}
              </li>
            ))}
          </ul>
        ) : (
          <p>{STATIC_EMERGENCY_FALLBACK}</p>
        )}
      </section>

      <section className="kelela-card" aria-labelledby="talk-heading">
        <h2 id="talk-heading">3. Talk to a person</h2>
        {talkContacts.length > 0 ? (
          <ul>
            {talkContacts.map((c) => (
              <li key={c.id}>
                <strong>{c.label}:</strong> <a href={`tel:${c.number}`}>{c.number}</a> — {c.notes}{" "}
                <span>
                  (Verified by {c.verifier} on {c.lastVerifiedDate})
                </span>
              </li>
            ))}
          </ul>
        ) : (
          <p>{STATIC_EMERGENCY_FALLBACK}</p>
        )}
      </section>

      <section className="kelela-card" aria-labelledby="no-phone-heading">
        <h2 id="no-phone-heading">If you cannot phone</h2>
        <ul>
          <li>Go to the nearest hospital or police unit when it is safe to do so.</li>
          <li>Tell a trusted person in words you choose.</li>
        </ul>
      </section>
    </>
  );
}
