# Connect IQ Store Listing — Discovery Vitality Points

Draft refresh of the store listing. Starting point: `store-assets/store-description.md`.
**Nothing here has been published.** Paste into the Connect IQ developer dashboard manually.

- App name: Discovery Vitality Points
- Type: Data Field
- Store (production) app id: `edcf489e-4750-4640-a733-b0cb43ebca50` (the manifest currently holds the BETA id; do not change either)

---

## Short description (≤ 80 characters)

```
Live Discovery Vitality points prediction while you ride or run.
```
(64 characters.) Previous text was also valid; this one names Discovery explicitly for search.

---

## Long description

Know how many Discovery Vitality fitness points your activity will earn — before it ends.

Discovery Vitality Points is a Connect IQ data field that predicts your Vitality points in real time from your heart rate, age and activity duration. It follows Discovery's published heart-rate-zone and time-band rules, so you can see whether you are on track for 100, 200 or 300 points and what it takes to reach the next tier.

**Chart layout (large slots)**
A colour-coded grid of heart-rate zones (Easy / Light / Moderate / Vigorous) against time bands (15 / 30 / 60 / 90 minutes). Your current position is marked with a crosshair, and a trend line traces your average HR through the activity. Works on rectangular Edge screens and on round watches.

**Standard and compact layouts (smaller slots)**
Medium slots show a zoomed view of the zones around your current position. Small slots and half-width tiles show two large numbers (current HR, average HR or points — your choice) plus the guidance line. The layout adapts automatically to the slot size you choose in the activity profile.

**Guidance**
A guidance line shows the minutes needed at your current intensity and the bpm above your current average needed to reach the next tier, e.g. `18m | 6bpm`. Switch to Target Points mode to aim for a specific goal (100 / 200 / 300 / 450 / 600). Optional tier headroom shows how far your average HR can drop before you lose a tier.

**Alerts**
Optional tones and full-screen alerts when your predicted tier goes up or down.

**Endurance / High Performance**
Members of Discovery's Endurance & High Performance programme can enable the extended 450 and 600 point tiers.

**Customisation**
Age from your Garmin profile or entered manually, HR axis labels (off / values / names / both), crosshair colour, per-tier colours, and which values the main display shows.

**Disclaimer**
This data field estimates points using Discovery's published rules. Official Vitality points are awarded by Discovery after your activity syncs, and the final tally may differ. This app is not affiliated with or endorsed by Discovery or Garmin.

**Supported devices**
See the device list in the store dashboard (generated from `manifest.xml`). Large-slot chart layouts need at least roughly 220 × 150 px per field; devices with a 32 KB data-field memory limit are not supported.

---

## What's new

Suggested release notes. `CHANGELOG.md` currently contains only a 2026-08-25 tooling entry (Claude Code hooks/skills) and no user-facing entries, and git history has no further commits, so this is based on `store-assets/store-description.md` (V1.0.0) and the current manifest/resources.

```
Wider device support: now available on the Edge 1030/1040/1050, Edge 530–850,
Forerunner 165–970, Fenix 5X Plus / 7 series, Enduro 3, Venu 2/3 and
Vivoactive 5/6 (see device list for the full set).
- Chart, standard and compact/tile layouts adapt to the slot size
- Guidance line: minutes and bpm to the next tier
- Optional tier headroom, tones and full-screen alerts
- Endurance / High Performance tiers (450 / 600 pts)
- Customisable tier colours, crosshair and HR axis labels
```
Maintainer: confirm the version number and trim the wording to what is actually in the release being submitted. If the store listing's current text lists only 10 devices, "Wider device support" is accurate; otherwise remove it.

---

## Asset checklist

Existing files in `store-assets/` (verified dimensions):

| Asset | Required | File | Status |
|---|---|---|---|
| Cover / app icon image, 500 × 500 | Yes | `store-assets/cover_image_500.png` | Exists (500×500) — review |
| Hero image 1440 × 720 | Yes | `store-assets/hero_1440x720.png` | Exists (1440×720) — review |
| Hero image 1280 × 720 (alt) | Optional | `store-assets/hero_image.png` | Exists |
| Screenshot 1 — 300 pts, chart (rect) | Yes | `store-assets/Screenshots/store-01-hero.png` | Exists (480×800) |
| Screenshot 2 — 200 pts, chart (rect) | Yes | `.../store-02-200pts.png` | Exists (480×800) |
| Screenshot 3 — round watch chart | Yes | `.../store-03-watch.png` | Exists (480×800) |
| Screenshot 4 — 2-field chart | Yes | `.../store-04-2field.png` | Exists (480×800) |
| Screenshot 5 — compact/tile | Yes | `.../store-05-compact.png` | Exists (480×800) |
| Launcher icon | Yes | `resources*/drawables` | Per-device icons present |
| Long/short description, what's new | Yes | this file | Draft |
| Support/contact + privacy info in dashboard | Yes | — | Maintainer to confirm |

Gaps to check before submission:
- [ ] Re-capture or visually confirm screenshots match the current UI (colours, labels, headroom off). `store-assets/screenshot-guide.md` describes the process (Validation Mode OFF).
- [ ] Optional: add a Standard-layout shot (`standard-fr745.png` exists in `store-assets/Screenshots/`, not yet formatted to 480×800).
- [ ] Optional: a screenshot showing Endurance tiers (450/600) and tier headroom.
- [ ] Confirm the hero and cover images do not list stale device names.
- [ ] Upload with the production app id and a production build (the manifest currently has the BETA id active).
- [ ] Do not publish until the maintainer reviews.

---

## Manifest device review

No change was made to `manifest.xml`. The Garmin SDK is not available in this environment, so product ids could not be validated with a compile, and CLAUDE.md requires compiling after changes.

Current manifest covers 41 products: Edge 1030/1030 Bontrager/1030 Plus/1040/1050, 530/540/550/830/840/850, Explore 2, MTB; Fenix 5X Plus, 7, 7S, 7X; Enduro 3; FR 165/165M/255/255M/255S/255SM/265/265S/245M/645M/745/945/945LTE/955/965/970; Venu 2/2S/2 Plus/3/3S; Vivoactive 5/6. Several are intentionally excluded for the 32 KB data-field limit (edge130plus, enduro, fr245, fr55, venu, venud, vivoactive4/4s).

Proposed additions (each needs a compile and a simulator check first):
- `edgeexplore` — a `resources-edgeexplore/` folder already exists but the product is neither listed nor commented as excluded. Likely just missing; check the 32 KB limit.
- Newer Garmin devices that appear to be absent: Fenix 8 family (e.g. `fenix8solar47mm`, `fenix8solar51mm`, `fenix8amoled*`), `fenix7pro`/`fenix7spro`/`fenix7xpro`, `epix2`/`epix2pro*`, `fr570`, `venu4`/`venu4s`. These ids are from memory and unverified; confirm against the SDK 9.1.0 device list.
- Any new product also needs a `resources-<id>/drawables` launcher icon (see `tools/generate_launcher_assets.ps1`).
- Not edited: app id (`b73c377c-…` beta, `edcf489e-…` production).
