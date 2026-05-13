# Data Model: Sprint 0 Repository Setup and Project Baseline

Sprint 0 does not introduce runtime application data models. This model defines planning and documentation entities only.

## Entity: BaselineArtifact
- Purpose: Represents a required folder or file that must exist after Sprint 0.
- Fields:
  - `path` (string, required): Repository-relative path.
  - `type` (enum, required): `file` or `directory`.
  - `required` (boolean, required): Whether Sprint 0 acceptance depends on it.
  - `purpose` (string, required): Beginner-friendly explanation of why it exists.
  - `status` (enum, required): `planned`, `created`, `verified`.
- Validation Rules:
  - `path` must be unique.
  - `purpose` must be non-empty and understandable without hardware knowledge.

## Entity: ProjectPrinciple
- Purpose: Non-negotiable governance rule for future AI-assisted development.
- Fields:
  - `id` (string, required): Stable identifier such as `PP-001`.
  - `statement` (string, required): Principle text.
  - `category` (enum, required): `specification`, `testing`, `hardware-safety`, `architecture`, `readability`, `documentation`, `onboarding`.
  - `mandatory` (boolean, required): Always `true` for Sprint 0 principles.
- Validation Rules:
  - All required principle topics from the spec must be represented.
  - Statements must avoid implementation-specific commitments not in scope.

## Entity: DocumentationTemplate
- Purpose: Defines expected structure for recurring project notes.
- Fields:
  - `file` (string, required): One of setup, hardware log, troubleshooting, sprint log docs.
  - `sections` (array<string>, required): Expected headings.
  - `audience` (string, required): Beginner-friendly owner/contributor audience.
  - `last_updated` (date, optional): Date of most recent template update.
- Validation Rules:
  - Each template must include context, actions, outcomes, and follow-up sections.

## Entity: ManualVerificationStep
- Purpose: A single human-executable check for Sprint 0 acceptance.
- Fields:
  - `id` (string, required): Stable step identifier.
  - `action` (string, required): What to do in VS Code.
  - `expected_result` (string, required): Observable pass condition.
  - `requires_hardware` (boolean, required): Must be `false` in Sprint 0.
- Validation Rules:
  - Every acceptance criterion must map to at least one verification step.
  - No step may require connected or configured hardware.

## Relationships
- A `BaselineArtifact` can be referenced by multiple `ManualVerificationStep` records.
- `DocumentationTemplate` records are implemented as `BaselineArtifact` files.
- `ProjectPrinciple` records constrain how future `BaselineArtifact` and code artifacts are introduced.
