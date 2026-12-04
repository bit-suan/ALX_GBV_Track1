import { BrowserRouter, Route, Routes } from "react-router-dom";
import { AccessLayout } from "./access/AccessLayout";
import { EmergencyPage } from "./access/EmergencyPage";
import { LandingPage } from "./access/LandingPage";
import { UssdSimulatorPage } from "./access/UssdSimulatorPage";
import { ConnectGatePage } from "./connect/ConnectGatePage";
import { ConnectLayout } from "./connect/ConnectLayout";

export function AppRoutes() {
  return (
    <Routes>
      {/* Route Group 1: Kelela Access (anonymous, survivor-facing) */}
      <Route element={<AccessLayout />}>
        <Route path="/" element={<LandingPage />} />
        <Route path="/emergency" element={<EmergencyPage />} />
        <Route path="/ussd-simulator" element={<UssdSimulatorPage />} />
      </Route>

      {/* Route Group 2: Kelela Connect (provider & programme admin boundary) */}
      <Route path="/connect" element={<ConnectLayout />}>
        <Route index element={<ConnectGatePage />} />
      </Route>
    </Routes>
  );
}

export function App() {
  return (
    <BrowserRouter>
      <AppRoutes />
    </BrowserRouter>
  );
}

export default App;
