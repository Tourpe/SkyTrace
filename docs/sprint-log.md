# Sprint Log

Track outcomes at the end of each sprint.

## Sprint Entry Template

### Sprint ID

Example: Sprint 0

### Sprint Goal

What was this sprint intended to deliver?

### Completed Work

List delivered files, structure, and behavior.

### Acceptance Check Results

Document each acceptance criterion and whether it passed.

### Manual Verification Evidence

List the exact checks performed and what was observed.

### Deferred Items

What was intentionally left out for future sprints?

### Risks and Open Questions

What remains uncertain?

### Next Sprint Focus

What is the highest-priority next increment?

---

## Sprint Entry

### Sprint ID

Sprint 0

### Sprint Goal

Create a beginner-friendly repository baseline with clear rules and documentation,
without requiring connected hardware.

### Completed Work

- Created baseline folder structure for docs, samples, source domains, and tests.
- Added documentation templates for setup notes, hardware log, troubleshooting,
	and sprint outcomes.
- Added placeholder readmes for app/display/adsb/config/hardware boundaries.
- Updated root README with project purpose, Sprint 0 status, out-of-scope list,
	manual verification, and first commit message guidance.
- Added project governance in PROJECT_PRINCIPLES.md.

### Acceptance Check Results

- Folder structure present: PASS
- README explains project and Sprint 0 scope: PASS
- docs/hardware-log.md template usable: PASS
- docs/setup-notes.md template usable: PASS
- docs/sprint-log.md template usable: PASS
- docs/troubleshooting.md exists with starter structure: PASS
- samples/adsb/README.md placeholder exists: PASS
- Project principles file exists with required constraints: PASS
- No hardware required for verification: PASS

### Manual Verification Evidence

1. Opened repository in VS Code.
2. Confirmed existence of docs/, samples/adsb/, src/*, and tests/.
3. Read README and confirmed project purpose and sprint boundaries are clear.
4. Opened docs/hardware-log.md and confirmed test template structure.
5. Opened docs/sprint-log.md and confirmed sprint entry template and completion entry.
6. Confirmed no runtime code path depends on connected hardware.

### Deferred Items

- Aircraft tracking implementation
- ADS-B hardware integration and decoder tooling
- UI implementation
- Configuration loading implementation
- Live API integration
- LED logic
- Deployment and auto-start behavior

### Risks and Open Questions

- Hardware setup details are still unknown and should be logged as experiments
	in later sprints.
- The constitution template under .specify/memory/constitution.md is not yet
	project-specific and may need ratification later.

### Next Sprint Focus

Specify and implement the first mock-mode feature slice that demonstrates
functional behavior without hardware.
