# Sprint 2 Research

## Decision: Use a local JSON file for configuration

- Rationale: JSON is supported by the Python standard library, easy for a beginner to read, and avoids adding dependencies.
- Alternatives considered:
  - TOML: readable, but would either require newer-version assumptions or extra explanation beyond the current minimal scope.
  - YAML: flexible, but would require a third-party dependency and more setup complexity.
  - Hardcoded Python constants: rejected because Sprint 2 explicitly requires editing configuration without changing source code.

## Decision: Validate configuration at startup and fail fast on invalid values

- Rationale: Startup validation keeps behavior predictable, gives clear feedback early, and avoids hidden runtime state.
- Alternatives considered:
  - Lazy validation during rendering: rejected because display logic should stay separate from configuration logic.
  - Silent coercion of bad values: rejected because it hides user mistakes and is harder for beginners to debug.

## Decision: Keep a documented safe default file committed in the repository

- Rationale: A checked-in default file gives beginners a concrete example, supports local startup immediately, and keeps the feature small.
- Alternatives considered:
  - Require users to create their own config first: rejected because it adds setup friction.
  - Generate config automatically at runtime: rejected because it adds unnecessary behavior for this sprint.

## Decision: Support only `mock` mode in Sprint 2 even if the file is mode-driven

- Rationale: This preserves Sprint 1 behavior and creates a stable path for future expansion without introducing speculative runtime branches.
- Alternatives considered:
  - Add placeholder live mode handling: rejected because the spec explicitly excludes live ADS-B and hardware setup.
  - Ignore mode entirely: rejected because the feature requires mode to be read from configuration.

## Decision: Add focused automated tests and retain simple manual verification

- Rationale: Small tests cover config parsing and validation reliably, while manual verification keeps the app behavior understandable for a beginner.
- Alternatives considered:
  - Manual checks only: rejected because config validation paths are easy to automate.
  - Broad integration framework: rejected because it would be larger than the feature itself.
