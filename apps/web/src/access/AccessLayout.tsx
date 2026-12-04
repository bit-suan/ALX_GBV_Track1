import { Link, Outlet } from "react-router-dom";
import { AccessibleButton } from "@kelela/ui";

export interface AccessLayoutProps {
  onQuickExit?: () => void;
}

export function performQuickExit(redirectFn?: (url: string) => void): void {
  try {
    sessionStorage.clear();
  } catch {
    // Ignore storage access errors in restricted contexts
  }
  const replace = redirectFn ?? ((url: string) => window.location.replace(url));
  replace("https://www.google.com");
}

export function AccessLayout({ onQuickExit }: AccessLayoutProps) {
  return (
    <>
      <header className="kelela-header">
        <a href="#main-content" className="skip-link visually-hidden">
          Skip to main content
        </a>
        <div className="kelela-header__inner">
          <div>
            <strong>Kelela Access</strong>
          </div>
          <div style={{ display: "flex", flexWrap: "wrap", gap: "0.5rem" }}>
            {/* FR-25: Consistent Help in the exact same position on every screen */}
            <Link to="/emergency" className="kelela-btn kelela-btn--emergency">
              Get help now
            </Link>
            {/* FR-02: Discreet quick exit */}
            <AccessibleButton
              variant="exit"
              onClick={() => (onQuickExit ? onQuickExit() : performQuickExit())}
            >
              Leave this page quickly
            </AccessibleButton>
          </div>
        </div>
        <div className="kelela-header__inner">
          <nav aria-label="Primary">
            <ul className="kelela-nav-list">
              <li>
                <Link to="/">Home</Link>
              </li>
              <li>
                <Link to="/ussd-simulator">USSD/SMS simulator</Link>
              </li>
              <li>
                <Link to="/connect">Provider workspace</Link>
              </li>
            </ul>
          </nav>
        </div>
      </header>

      <main id="main-content" className="kelela-shell">
        <Outlet />
      </main>

      <footer className="kelela-shell" style={{ borderTop: "1px solid var(--border)" }}>
        <p>
          <strong>Device privacy note:</strong> Leaving quickly clears session data and replaces
          this tab, but it does not erase browser history, screenshots, network records, or
          telecom logs.
        </p>
      </footer>
    </>
  );
}
