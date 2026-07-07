# UI Contract: Header Footer Page Frame

## Scope

Defines the presentation contract for the landing page frame after enhancement. Backend API contracts remain unchanged.

## Required Landmarks

- One top-level header landmark must be present before main content.
- One main content landmark must contain the existing suggestion form and results.
- One footer landmark must be present after main content.

## Header Contract

- Must display clear product/page identity (title).
- Must display a concise purpose statement.
- Must remain readable across mobile and desktop widths.
- Must not consume so much vertical space that the primary form is hidden on first view for typical viewport sizes.

## Footer Contract

- Must display contextual supporting information relevant to the app.
- Must remain visually distinct from main content.
- Must remain readable and non-overlapping at narrow widths and at increased zoom.

## Main Content Preservation Contract

- Existing technology input, validation, submit action, and results rendering behavior must remain unchanged.
- Header/footer additions must not obscure or displace critical feedback states (error, loading, no-match).
- Keyboard navigation order must include header content (if interactive), form controls, result interactions, and footer links in a logical sequence.

## Responsive Contract

- No horizontal scrolling at common mobile viewport widths due to frame content.
- Frame spacing and typography must scale to maintain readability.
- Visual hierarchy should remain clear between frame elements and suggestion results.

## Accessibility Contract

- Landmark semantics must be preserved and screen-reader discoverable.
- Focus indicators must remain visible for interactive elements.
- Color contrast for text and controls should meet baseline WCAG AA expectations.
