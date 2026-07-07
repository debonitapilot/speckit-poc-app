/**
 * Parse and normalize technology input
 * Supports comma-separated and newline-separated input
 * Trims whitespace, removes empty entries, case-normalizes, and de-duplicates
 */
export function parseTechnologies(input) {
  if (!input || typeof input !== 'string') {
    return [];
  }

  // Split by commas and newlines
  const techs = input
    .split(/[,\n]+/)
    .map(tech => tech.trim())
    .filter(tech => tech.length > 0);

  // De-duplicate (case-insensitive)
  const seen = new Set();
  const unique = [];

  for (const tech of techs) {
    const normalized = tech.toLowerCase();
    if (!seen.has(normalized)) {
      seen.add(normalized);
      unique.push(tech);
    }
  }

  return unique;
}
