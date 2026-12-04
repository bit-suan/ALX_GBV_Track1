export type SrsStatus = "IMPL" | "SIM" | "FUT" | "PARTNER";

export interface StatusBadgeProps {
  status: SrsStatus;
  label?: string;
}

const DEFAULT_LABELS: Record<SrsStatus, string> = {
  IMPL: "Implemented",
  SIM: "Simulation only",
  FUT: "Planned",
  PARTNER: "Partner-dependent",
};

/**
 * Transparent stage/status indicator (SRS Section 1.4 & 17.5).
 * Always pairs status text with visual distinction (WCAG 1.4.1).
 */
export function StatusBadge({ status, label }: StatusBadgeProps) {
  return (
    <span className={`kelela-badge kelela-badge--${status.toLowerCase()}`}>
      [{status}] {label ?? DEFAULT_LABELS[status]}
    </span>
  );
}
