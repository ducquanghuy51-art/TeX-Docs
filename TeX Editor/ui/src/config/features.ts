/**
 * UI feature switches. Hidden features keep all their code (UI + backend) and can be
 * re-enabled by flipping the flag.
 */
export const FEATURES = {
  /** Mode 1 "Tệp ngoài": edit .tex files in place on disk (TeXstudio-like). */
  externalMode: false,
} as const;
