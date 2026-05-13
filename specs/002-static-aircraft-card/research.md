# Phase 0 Research: Sprint 1 Static Aircraft Card Using Mock Data

## Decision 1: Keep the feature as a minimal local app slice
- Decision: Build only one visible aircraft card using static local mock data.
- Rationale: This is the smallest functional increment that validates display direction.
- Alternatives considered: Multiple cards or dynamic mock streams. Rejected to keep Sprint 1 small.

## Decision 2: Use a simple runtime with no external dependencies
- Decision: Use Python 3.11+ and standard library only for Sprint 1 implementation.
- Rationale: Keeps setup beginner-friendly and avoids introducing dependency management complexity in the first functional slice.
- Alternatives considered: Web framework setup or frontend build toolchain. Rejected as unnecessary for one static card.

## Decision 3: Keep startup and display responsibilities separated
- Decision: Place startup logic in `src/app/` and card rendering in `src/display/`.
- Rationale: Preserves architecture boundary needed for future hardware integration.
- Alternatives considered: Single-file implementation in one directory. Rejected because it weakens separation-of-concerns guidance.

## Decision 4: Keep mock mode explicit and always visible
- Decision: Include a fixed data-source label with value `mock data` on the card.
- Rationale: Prevents confusion about live data and reinforces offline-safe behavior.
- Alternatives considered: Implicit mock behavior without visual label. Rejected due to ambiguity.

## Decision 5: Use manual verification as the primary test approach
- Decision: Provide clear manual verification steps in README and sprint log; optionally add one smoke test only if trivial.
- Rationale: Sprint 1 scope is small and visual; manual checks are sufficient and low-friction.
- Alternatives considered: Full automated UI test suite. Rejected as too heavy for this sprint.

## Decision 6: Enforce strict out-of-scope boundaries
- Decision: Exclude all live ADS-B, hardware setup, maps, APIs, and advanced calculations from implementation.
- Rationale: Reduces risk and keeps development aligned with Sprint 1 acceptance criteria.
- Alternatives considered: Partial live-data hooks for future-proofing. Rejected as speculative and out of scope.
