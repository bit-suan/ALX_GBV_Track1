import type { ButtonHTMLAttributes, ReactNode } from "react";

export type ButtonVariant = "primary" | "secondary" | "emergency" | "exit";

export interface AccessibleButtonProps extends ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: ButtonVariant;
  children: ReactNode;
}

/**
 * Native <button> enforcing >= 44px touch target height and visible focus (NFR-07).
 */
export function AccessibleButton({
  variant = "primary",
  className = "",
  type = "button",
  children,
  ...rest
}: AccessibleButtonProps) {
  return (
    <button
      type={type}
      className={`kelela-btn kelela-btn--${variant} ${className}`.trim()}
      {...rest}
    >
      {children}
    </button>
  );
}
