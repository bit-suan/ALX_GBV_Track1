export type SupportedLanguage = "en" | "am" | "om" | "ti";

export interface LanguageOption {
  code: SupportedLanguage;
  nativeName: string;
  reviewStatus: "reviewed" | "draft translation";
}

/**
 * SRS FR-01: Languages presented using each language's own name.
 * Only languages passing native-speaker + GBV practitioner review are marked "reviewed".
 */
export const SUPPORTED_LANGUAGES: readonly LanguageOption[] = [
  { code: "en", nativeName: "English", reviewStatus: "reviewed" },
  { code: "am", nativeName: "አማርኛ", reviewStatus: "draft translation" },
  { code: "om", nativeName: "Afaan Oromoo", reviewStatus: "draft translation" },
  { code: "ti", nativeName: "ትግርኛ", reviewStatus: "draft translation" },
] as const;
