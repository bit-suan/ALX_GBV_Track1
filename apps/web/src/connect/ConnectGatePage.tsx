import { StatusBadge } from "@kelal/ui";

export function ConnectGatePage() {
  return (
    <>
      <h1 id="page-heading" tabIndex={-1}>
        Kelal Connect Workspace
      </h1>
      <section className="kelal-card" aria-labelledby="connect-boundary-heading">
        <h2 id="connect-boundary-heading">Isolated provider and administrator boundary</h2>
        <p>
          <StatusBadge status="FUT" label="Authentication & inbox workflows scheduled next" />
        </p>
        <p>
          Provider staff, organisation administrators, and programme administrators authenticate
          behind a separate access boundary with Argon2id, HttpOnly cookies, CSRF protection, MFA
          (P1), and server-enforced organisation isolation (SRS NFR-04, NFR-15).
        </p>
      </section>
    </>
  );
}
