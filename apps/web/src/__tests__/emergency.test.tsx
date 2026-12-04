import { fireEvent, render, screen, within } from "@testing-library/react";
import { MemoryRouter, Route, Routes } from "react-router-dom";
import { describe, expect, it, vi } from "vitest";
import { AccessLayout, performQuickExit } from "../access/AccessLayout";
import { EmergencyPage } from "../access/EmergencyPage";
import { LandingPage } from "../access/LandingPage";
import { getVisibleEmergencyContacts } from "../shared/emergency/staticEmergencyData";

describe("Kelela Access — Emergency & Safety Controls", () => {
  it("renders persistent Get help now and Leave this page quickly controls on landing", () => {
    render(
      <MemoryRouter initialEntries={["/"]}>
        <Routes>
          <Route element={<AccessLayout />}>
            <Route path="/" element={<LandingPage />} />
          </Route>
        </Routes>
      </MemoryRouter>,
    );

    const header = screen.getByRole("banner");
    expect(within(header).getByRole("link", { name: /get help now/i })).toBeInTheDocument();
    expect(within(header).getByRole("button", { name: /leave this page quickly/i })).toBeInTheDocument();
    expect(screen.getByText(/english/i)).toBeInTheDocument();
    expect(screen.getByText("አማርኛ")).toBeInTheDocument();
  });

  it("hides unverified numbers and shows non-monitoring disclaimer on EmergencyPage (FR-30, FR-31)", () => {
    render(
      <MemoryRouter initialEntries={["/emergency"]}>
        <Routes>
          <Route element={<AccessLayout />}>
            <Route path="/emergency" element={<EmergencyPage />} />
          </Route>
        </Routes>
      </MemoryRouter>,
    );

    expect(screen.getByText(/does not monitor, track, dispatch/i)).toBeInTheDocument();
    expect(screen.queryByText("991")).not.toBeInTheDocument();
    expect(screen.queryByText("907")).not.toBeInTheDocument();
    expect(screen.getByRole("link", { name: "7711" })).toBeInTheDocument();
  });

  it("hides expired verified numbers automatically (FR-31)", () => {
    const expiredCheck = getVisibleEmergencyContacts(new Date("2027-06-01T00:00:00Z"), 90);
    expect(expiredCheck).toHaveLength(0);
  });

  it("clears sessionStorage and replaces location on quick exit (FR-02)", () => {
    sessionStorage.setItem("kelela_lang", "en");
    const replaceSpy = vi.fn();

    performQuickExit(replaceSpy);

    expect(sessionStorage.getItem("kelela_lang")).toBeNull();
    expect(replaceSpy).toHaveBeenCalledWith("https://www.google.com");

    const layoutExitSpy = vi.fn();
    render(
      <MemoryRouter initialEntries={["/"]}>
        <Routes>
          <Route element={<AccessLayout onQuickExit={layoutExitSpy} />}>
            <Route path="/" element={<LandingPage />} />
          </Route>
        </Routes>
      </MemoryRouter>,
    );

    fireEvent.click(screen.getByRole("button", { name: /leave this page quickly/i }));
    expect(layoutExitSpy).toHaveBeenCalledTimes(1);
  });
});
