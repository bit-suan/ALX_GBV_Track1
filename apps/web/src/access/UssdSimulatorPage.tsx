import { useState } from "react";
import { StatusBadge } from "@kelela/ui";

const MENU_RESPONSES: Record<string, string> = {
  "1": "Urgent help: Go to the nearest hospital or police unit, or call 7711 for advice (not an emergency service).",
  "2": "Services: Hospital One-Stop Centres offer medical care, police, legal advice, and counselling together in select hospitals.",
  "3": "Your choices: You do not have to report to police to ask for medical care or information.",
};

export function UssdSimulatorPage() {
  const [selection, setSelection] = useState<string | null>(null);

  return (
    <>
      <h1 id="page-heading" tabIndex={-1}>
        USSD / SMS Menu Simulator
      </h1>
      <section className="kelela-card" aria-labelledby="sim-notice-heading">
        <h2 id="sim-notice-heading">Simulation notice</h2>
        <p>
          <StatusBadge status="SIM" label="Local simulation only — no messages are sent" />
        </p>
        <p>
          Real USSD and SMS require an authorised telecom partner and are logged by telecom
          operators (SRS FR-16, Section 10).
        </p>
      </section>

      <section className="kelela-card" aria-labelledby="sim-menu-heading">
        <h2 id="sim-menu-heading">Sample *XXX# menu</h2>
        <div style={{ display: "flex", flexWrap: "wrap", gap: "0.5rem" }}>
          <button
            type="button"
            className="kelela-btn kelela-btn--secondary"
            onClick={() => setSelection("1")}
          >
            1. Urgent help
          </button>
          <button
            type="button"
            className="kelela-btn kelela-btn--secondary"
            onClick={() => setSelection("2")}
          >
            2. Services
          </button>
          <button
            type="button"
            className="kelela-btn kelela-btn--secondary"
            onClick={() => setSelection("3")}
          >
            3. Know your rights
          </button>
        </div>
        {selection ? (
          <p className="kelela-card" aria-live="polite">
            {MENU_RESPONSES[selection]}
          </p>
        ) : null}
      </section>
    </>
  );
}
