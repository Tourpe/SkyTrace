# Project principles

These rules are non-negotiable for all future AI-assisted development in this repository.

## specification and scope rules

1. Every feature must have a written specification before implementation begins.
2. Every feature must include explicit acceptance criteria.
3. No feature should assume connected hardware unless the active specification explicitly says so.
4. Mock mode must remain available throughout the project.
5. After hardware integration begins, the application must still be able to run without connected hardware by using mock or sample data.
6. Each sprint should deliver a small, functional, testable increment.

## verification rules

1. Every feature must include either:
   - automated tests, or
   - clear manual verification steps.
2. Verification steps must be specific enough for another person to repeat.
3. A feature is not complete until its acceptance criteria have been checked.
4. Hardware-related features must include fallback behavior when hardware is missing, disconnected, or not producing data.

## architecture rules

1. Hardware-specific code must remain isolated from display and application logic.
2. Display logic must remain separate from ADS-B data acquisition logic.
3. Configuration logic must remain separate from hardcoded values.
4. The project should favor simple, readable code over clever abstractions.
5. Avoid speculative architecture beyond current sprint requirements.
6. AI-generated changes should be small, reviewable, and limited to the active task.

## documentation rules

1. Documentation must be updated when setup, hardware, or behavior changes.
2. Sprint outcomes must be recorded in `docs/sprint-log.md`.
3. Hardware experiments must be recorded in `docs/hardware-log.md`.
4. Setup discoveries, commands, and problems must be recorded in `docs/setup-notes.md` or `docs/troubleshooting.md`.
5. Documentation should explain what was verified, not only what was intended.

## beginner accessibility rule

The repository should remain runnable and understandable by a beginner.

This means:
1. Commands should be documented.
2. Setup steps should be explained in plain language.
3. Hardware assumptions should be stated explicitly.
4. New terminology should be briefly explained when first introduced.