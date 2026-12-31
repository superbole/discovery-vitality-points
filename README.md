# Discovery Vitality Points

A Garmin Connect IQ **data field** that estimates your Discovery Vitality fitness points **in real time**, while your activity is still in progress.

> **Disclaimer:** this is an estimate. It is not affiliated with or endorsed by Discovery or Garmin, and Discovery's own calculation is always the source of truth for points actually awarded.

## Overview

During an activity the data field shows:

- **Predicted points** – the tier (100 / 200 / 300, plus 450 / 600 for Endurance members) you currently qualify for, based on elapsed time and average heart rate.
- **Guidance** – what is needed to reach the next tier (or your chosen target): more minutes at the current intensity, and/or how many bpm above your current average.
- **Heart rate** – current HR and session average, plus an optional HR zone label.
- **Tier-change alerts** – optional tones and a full-screen notice when your points change.

The layout adapts to the slot size the activity profile gives the field:

| Layout | Used for | Content |
|--------|----------|---------|
| Chart (rect / round) | Large slots (rect ≥ 220×150, round ≥ 200×150) | Points-vs-time matrix with trend and crosshairs, HR header, guidance |
| Standard | Medium slots (≥ 200×100) | HR / guidance / average header row with a zoomed matrix |
| Compact / tile | Small slots | Two configurable values plus a guidance line |

See the [user manual](docs/index.html) for annotated screenshots and details, and `AGENTS.md` / `docs/design-spec.md` for the layout design.

## Supported devices

Taken from `manifest.xml` (minimum Connect IQ API level 3.2.0):

- **Edge:** 530, 540, 550, 830, 840, 850, 1030, 1030 Bontrager, 1030 Plus, 1040, 1050, Explore 2, MTB
- **Forerunner:** 165, 165 Music, 245 Music, 255, 255 Music, 255S, 255S Music, 265, 265S, 645 Music, 745, 945, 945 LTE, 955, 965, 970
- **fenix:** 5X Plus, 7, 7S, 7X
- **Enduro:** 3
- **Venu:** 2, 2 Plus, 2S, 3, 3S
- **vívoactive:** 5, 6

Devices with a 32 KB data-field memory limit (e.g. Edge 130 Plus, Enduro gen 1, Forerunner 55/245, Venu gen 1, vívoactive 4/4S) are not supported.

Required permissions: `UserProfile` (age), `FitContributor`, `DataFieldAlert`.

## Installation

1. Install **Discovery Vitality Points** from the Connect IQ Store: **[STORE LINK PLACEHOLDER – add the Connect IQ Store URL here]** *(no store link exists in this repository or its history; the manual only says to search for the app name in the Connect IQ app or at apps.garmin.com)*.
2. In Garmin Connect (phone): **Activities & Apps → *your activity profile* → Data Screens**, then add *Discovery Vitality Points* to a data field slot.
3. Use a larger slot (1–2 fields per screen) for the full chart layout.

A heart rate source (wrist or chest strap) is needed for the main calculation.

## Settings

Settings are available in Garmin Connect / Garmin Express (and a reduced on-device menu). Defaults are from `resources/settings/properties.xml`.

| Group | Setting | Default | Notes |
|-------|---------|---------|-------|
| Display | Primary Display | Points | Points, Average HR or Current HR |
| Display | Compact / tile: left & right value | Current HR / Average HR | Current HR, Average HR or Points (the two cannot be the same) |
| Display | Show Zone Label | On | VIGOROUS / MODERATE / etc. |
| Age | Age Source | User Profile | Garmin profile date of birth, or the manual date of birth below |
| Age | Birth Year / Month / Day | 1980-01-01 | Used when Age Source is Manual, or as a fallback when the profile has no date of birth |
| Age | Manual Age (years) | 49 | Last-resort fallback |
| Points | Endurance Athlete | Off | Enables 450 / 600 tiers. Requires [Discovery Endurance & High Performance registration](https://discovery.co.za/vitality/endurance-high-performance-events) |
| Points | Guidance Mode | Next Tier | Next Tier, or a fixed Target Points |
| Points | Target Points | 300 | Used in Target Points mode (capped at 300 unless Endurance is on) |
| Points | Show HR Guidance | On | Show bpm targets in guidance lines |
| Points | Show tier headroom | Off | Also show how many bpm the average can drop before the current tier slips |
| Chart | HR Axis Labels | – | Axis label style |
| Chart | Points number glow | On | Halo behind the points number |
| Chart | Crosshair, tier colours (100/200/300/450/600) | – | Colour pickers |
| Alerts | Point change tones | On | Beeps when points change |
| Alerts | Point change alerts | On | Full-screen tier-change notice |
| Developer | Validation Mode | Off | Debug overlay and layout-tier tag; leave off for normal use |

## How Vitality points are calculated

The logic lives in `source/VitalityPointsCalculator.mc`.

**Max HR** = 220 − age. Age is calculated from your date of birth. Points use your **average** heart rate for the session against these zones:

| Zone | Average HR |
|------|-----------|
| Vigorous | ≥ 80% of max HR |
| Moderate | 70–79% |
| Light | 60–69% |
| Below | < 60% (no points) |

**Points by minutes (under 65):**

| Zone | 15 min | 30 min | 60 min | 90 min |
|------|--------|--------|--------|--------|
| Vigorous | 100 | 300 | 300 | 300 |
| Moderate | 100 | 200 | 300 | 300 |
| Light | – | 100 | 200 | 300 |

**Age 65+:** Light zone is as above; Moderate/Vigorous (70%+) earns 300 points from 30 min, and 0 below that.

**Endurance Athlete (optional):** the highest of the standard and endurance results applies.

| Zone | 90 min | 120 min | 180 min |
|------|--------|---------|---------|
| Light | 300 | 450 | 600 |
| Moderate / Vigorous | 450 | 600 | 600 |

**No heart rate available:** points fall back to a speed-based rule (100 points for 30+ min at an average speed in range for running/walking/hiking 5.5–25 km/h, cycling 10–60 km/h, swimming 1.5–6 km/h), then to steps (under 65: 10,000 steps = 100, 5,000 = 50; 65+: 7,500 = 100, 5,000 = 50).

> The manual (`docs/index.html`) currently lists different zone thresholds (50/60/70%); this README follows the code.

## Build

Requirements: Connect IQ SDK **9.1.0** (do not upgrade without a reason) and a developer key (`developer_key.der`, not committed) in the project root.

```powershell
.\build.ps1 -Device edge840 -KeyPath .\developer_key.der
```

`build.ps1` finds the SDK via `CIQ_SDK_9` or the SDK Manager folder, then runs `monkeyc`. Output defaults to `bin\DiscoveryVitalityPoints.prg`. Verified build targets: `edge840`, `edge530`, `fr745`, `fenix5xplus`. Equivalent direct command:

```
monkeyc -o bin/DiscoveryVitalityPoints.prg -f monkey.jungle -d edge840 -y developer_key.der
```

Notes: FR745 / fenix 5X+ have ~8 KB stack, so avoid dynamic allocation and deep call chains in draw paths. `manifest.xml` currently carries the **beta** app ID (the production ID is commented out).

## Documentation

- [User manual](docs/index.html)
- [Design spec](docs/design-spec.md), [device layout reference](docs/DEVICE_LAYOUT_REFERENCE.md), [device specs](docs/device-specs.md)
- [Changelog](CHANGELOG.md)
