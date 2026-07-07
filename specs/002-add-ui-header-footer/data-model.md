# Data Model: Header Footer UI Refresh

This feature is presentation-focused and does not introduce backend data entities. The data model below defines UI domain objects used for design and acceptance clarity.

## Entities

### Header Section
Represents the top page frame area shown on initial page load.

Fields:
- id (string): stable identifier for header landmark.
- brandTitle (string): primary page identity text.
- subtitle (string): concise statement of page purpose.
- utilityLinks (array, optional): lightweight top-level links if present.

Validation Rules:
- brandTitle must be non-empty and readable at mobile widths.
- subtitle should remain concise and not obscure primary content.

### Footer Section
Represents the bottom page frame area providing supporting context.

Fields:
- id (string): stable identifier for footer landmark.
- supportText (string): contextual helper or ownership statement.
- infoLinks (array, optional): non-critical informational links.

Validation Rules:
- footer content must remain readable without horizontal scrolling.
- footer must not block interaction with main page controls.

### Page Visual Theme
Represents cohesive visual rules shared across page sections.

Fields:
- spacingScale (set): shared section spacing rules.
- typographyRoles (set): heading/body/supporting text hierarchy.
- colorRoles (set): frame, surface, text, accent, and focus colors.

Validation Rules:
- contrast must meet accessibility baseline for text and focus states.
- visual separation between header, main, and footer must be clear.

## Relationships
- Header Section and Footer Section frame one Main Content region.
- Page Visual Theme applies consistently to Header Section, Main Content, and Footer Section.

## State / Behavior Notes
- Existing suggestion interactions (input parsing, submit, loading, result display) are unchanged.
- Header and footer render in default page state, result state, and error/no-match states.
