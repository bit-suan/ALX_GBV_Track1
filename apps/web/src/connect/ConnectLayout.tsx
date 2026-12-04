import { Link, Outlet } from "react-router-dom";

export function ConnectLayout() {
  return (
    <>
      <header className="kelal-header">
        <a href="#connect-main" className="skip-link visually-hidden">
          Skip to workspace content
        </a>
        <div className="kelal-header__inner">
          <div>
            <strong>Kelal Connect — Provider &amp; Programme Admin Boundary</strong>
          </div>
          <nav aria-label="Connect">
            <ul className="kelal-nav-list">
              <li>
                <Link to="/">Return to Kelal Access</Link>
              </li>
            </ul>
          </nav>
        </div>
      </header>
      <main id="connect-main" className="kelal-shell">
        <Outlet />
      </main>
    </>
  );
}
