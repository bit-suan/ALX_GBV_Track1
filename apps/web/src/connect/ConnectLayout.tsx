import { Link, Outlet } from "react-router-dom";

export function ConnectLayout() {
  return (
    <>
      <header className="kelela-header">
        <a href="#connect-main" className="skip-link visually-hidden">
          Skip to workspace content
        </a>
        <div className="kelela-header__inner">
          <div>
            <strong>Kelela Connect — Provider &amp; Programme Admin Boundary</strong>
          </div>
          <nav aria-label="Connect">
            <ul className="kelela-nav-list">
              <li>
                <Link to="/">Return to Kelela Access</Link>
              </li>
            </ul>
          </nav>
        </div>
      </header>
      <main id="connect-main" className="kelela-shell">
        <Outlet />
      </main>
    </>
  );
}
