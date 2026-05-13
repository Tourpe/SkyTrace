# Phase 0 Research: Sprint 0 Repository Setup and Project Baseline

## Decision 1: Keep Sprint 0 documentation-first with no executable feature code
- Decision: Implement Sprint 0 as repository scaffolding and Markdown documentation only.
- Rationale: The sprint goal is a safe baseline for iterative development, not runtime functionality.
- Alternatives considered: Creating starter app code or CLI entrypoint now. Rejected because it introduces speculative implementation outside Sprint 0 scope.

## Decision 2: Use a single-project, folder-based structure with isolated hardware boundaries
- Decision: Create `src/app/`, `src/display/`, `src/adsb/`, `src/config/`, and `src/hardware/` as empty placeholders.
- Rationale: This preserves architectural boundaries early while keeping implementation deferred.
- Alternatives considered: A monolithic `src/` folder with no separation. Rejected because it weakens the required hardware isolation principle.

## Decision 3: Capture project governance in a dedicated root principles file
- Decision: Create `PROJECT_PRINCIPLES.md` at repository root with explicit non-negotiable rules.
- Rationale: A standalone principles file is easy for contributors and AI tools to discover and follow.
- Alternatives considered: Embedding principles only in `README.md`. Rejected because rules become less visible and easier to drift from.

## Decision 4: Use reusable templates for setup, hardware tests, troubleshooting, and sprint outcomes
- Decision: Create structured templates in `docs/` for repeatable learning capture.
- Rationale: The owner is learning hardware and workflow incrementally; templates reduce inconsistency and lost context.
- Alternatives considered: Free-form note files. Rejected because they are harder to review and compare over time.

## Decision 5: Define verification as manual repository checks only
- Decision: Validation for Sprint 0 uses folder/file presence and document readability checks in VS Code.
- Rationale: No hardware should be required and no runtime features exist yet.
- Alternatives considered: Adding test tooling in Sprint 0. Rejected to avoid unnecessary dependencies and complexity.

## Decision 6: Include a practical first commit suggestion
- Decision: Recommend `chore: establish sprint 0 repository baseline and project principles` as first commit message.
- Rationale: The message is clear, scoped, and aligns with conventional commit style.
- Alternatives considered: Multiple small commits in Sprint 0. Rejected for initial baseline simplicity.
