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

---

## Sprint Entry

### Sprint ID

Sprint 1

### Sprint Goal

Deliver the first working product slice by rendering one readable aircraft card
from mock data with no hardware or internet dependency.

### Completed Work

- Added startup entrypoint: `src/app/main.py`
- Added local mock data source: `src/app/mock_aircraft_data.py`
- Added display renderer: `src/display/aircraft_card.py`
- Added smoke tests: `tests/test_mock_aircraft_card.py`
- Updated `README.md` with run command, verification checklist, and
	mock-mode boundaries

### Acceptance Check Results

- App starts locally without hardware: PASS
- One aircraft card renders from mock data: PASS
- Card shows required fields and source label: PASS
- No ADS-B hardware integration present: PASS
- No live API usage: PASS
- No internet requirement for verification: PASS
- Display logic separated from hardware logic: PASS
- Documentation explains run and verification: PASS
- Verification path provided (tests + manual): PASS
- Mock mode is explicit and visible: PASS

### Acceptance Criteria Mapping Table

| Spec Criterion | Evidence | Result |
|---|---|---|
| Local start without hardware | `python -m src.app.main` succeeds with no devices connected | PASS |
| One aircraft card displayed | Single card block rendered by `render_aircraft_card()` | PASS |
| Required fields visible | Card output includes callsign, altitude, speed, heading, distance, last updated, source | PASS |
| No ADS-B hardware access | Startup path uses only `src/app/mock_aircraft_data.py` | PASS |
| No live APIs | No network/API calls in Sprint 1 startup/display modules | PASS |
| No internet required | Output unchanged when offline | PASS |
| Display logic separated | Startup in `src/app/`, rendering in `src/display/` | PASS |
| Docs updated | `README.md` and sprint log updated with run/verify guidance | PASS |
| Verification provided | Smoke tests + manual verification checklist | PASS |
| Mock mode explicit | Output includes `Mode: mock data` and card source `mock data` | PASS |

### Manual Verification Evidence

1. Ran `python -m src.app.main` from repository root.
2. Confirmed one aircraft card rendered with all required fields.
3. Confirmed output shows `Mode: mock data` and card source `mock data`.
4. Confirmed feature behavior does not require connected hardware.
5. Confirmed run instructions in `README.md` are sufficient to repeat the test.

### Deferred Items

- Live ADS-B reception and USB receiver integration
- External APIs and internet-backed data
- Maps and nearest-aircraft logic
- Configuration loading system
- Raspberry Pi auto-start and deployment automation
- LED strip/ring behavior

### Risks and Open Questions

- Future transition from static mock values to dynamic sample streams should keep
	the same display contract.
- Hardware integration sprint must preserve mock-mode fallback behavior.

### Next Sprint Focus

Add a small next-step enhancement while preserving mock mode and strict
hardware-isolation boundaries.
