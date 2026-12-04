import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { StatusBadge } from "@kelela/ui";
import { SUPPORTED_LANGUAGES, type SupportedLanguage } from "../shared/i18n/languages";

export function LandingPage() {
  const [selectedLang, setSelectedLang] = useState<SupportedLanguage>("en");

  useEffect(() => {
    document.documentElement.lang = selectedLang;
  }, [selectedLang]);

  return (
    <>
      <h1 id="page-heading" tabIndex={-1}>
        Information and support on your terms
      </h1>

      <section className="kelela-card" aria-labelledby="stage-heading">
        <h2 id="stage-heading">Prototype status</h2>
        <p>
          <StatusBadge status="SIM" label="Prototype baseline — synthetic data only" />
        </p>
        <p>
          Kelela helps you explore verified support options without creating an account or
          reporting to anyone. Kelela does not guarantee acceptance, rescue, or emergency dispatch.
        </p>
      </section>

      <section className="kelela-card" aria-labelledby="language-heading">
        <h2 id="language-heading">Choose a language (session only)</h2>
        <p>
          Core safety text is marked as reviewed only after native-speaker and GBV-practitioner
          sign-off (SRS FR-01).
        </p>
        <div style={{ display: "flex", flexWrap: "wrap", gap: "0.75rem" }}>
          {SUPPORTED_LANGUAGES.map((lang) => (
            <button
              key={lang.code}
              type="button"
              className={`kelela-btn ${
                selectedLang === lang.code ? "kelela-btn--primary" : "kelela-btn--secondary"
              }`}
              aria-pressed={selectedLang === lang.code}
              onClick={() => setSelectedLang(lang.code)}
            >
              <span lang={lang.code}>{lang.nativeName}</span>
              <span>({lang.reviewStatus})</span>
            </button>
          ))}
        </div>
      </section>

      <section className="kelela-card" aria-labelledby="paths-heading">
        <h2 id="paths-heading">Where to start</h2>
        <ul>
          <li>
            <Link to="/emergency">Get help now</Link> — static emergency options (no login, no
            location, no AI dependency).
          </li>
          <li>
            <Link to="/ussd-simulator">USSD/SMS text menu simulator</Link> — clearly labelled
            offline/low-bandwidth demonstration.
          </li>
        </ul>
      </section>
    </>
  );
}
