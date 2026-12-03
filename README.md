# PinSight — Shared Spatial Vision

PinSight is a software-first engineering exploration of how two observers could share a selected landmark and understand the same point in their own view. The project combines an interactive 3D prototype, optional realtime collaboration, a repeatable synthetic geometry lab, camera-assisted orientation experiments, and research exports.

> **Scope and honesty:** PinSight is an educational civilian-observation prototype. It is not a calibrated binocular, surveying instrument, safety-critical navigation system, or field-validated AR product. 3D coordinates and Monte Carlo results are synthetic. The camera reticle is illustrative; it is not world-locked to a geographic point.

## Website structure

The public website is a single-page experience with eight anchored sections:

1. **Overview** — purpose, product concept and status.
2. **Live Demo** — embeds the interactive workbench in `prototype.html`.
3. **Multiplayer** — explains local and cross-device transports.
4. **Simulation Lab** — runs a seeded Monte Carlo geometry experiment and exports CSV/JSON.
5. **AR Lab** — user-initiated local camera preview and device-orientation readout.
6. **Research & Results** — project timeline, assumptions and downloadable sample reports.
7. **Hardware Lab** — a future civilian hardware architecture, clearly labelled as conceptual.
8. **Documentation** — setup, references, reports and development guidance.

## Run locally

Requires Python 3 or another static HTTP server. From the repository root:

```bash
python -m http.server 8000
```

Open <http://localhost:8000>. The 3D workbench loads Three.js from a CDN, so an internet connection is needed for that component. Camera APIs require HTTPS or localhost and explicit permission.

## Interactive workbench

Open **Live Demo** or visit `prototype.html` directly. The workbench includes:

- Synthetic 3D terrain and two observer scope mock-ups.
- Pin selection, receiver alignment and error injection.
- Same-browser `BroadcastChannel` room tests.
- Optional Supabase Realtime Broadcast/Presence connection for separate devices.
- Seeded Monte Carlo experiments, distance suite and CSV/JSON/technical report exports.
- A permission-based camera/orientation experiment and browser capability checks.

### Cross-device multiplayer

1. Create a Supabase project and ensure Realtime is enabled.
2. Open `prototype.html` on both devices over HTTPS (GitHub Pages is suitable).
3. On both devices choose **Online · Supabase**, enter the same room code, and choose different observer roles.
4. Enter the Supabase project URL and public/publishable key on each device. Never use a service-role or secret key in browser code.
5. Connect both observers and send a synthetic pin from Observer A.

The room code is not an authentication system. This demo uses a public Realtime channel and sends synthetic scene coordinates, room/role metadata and status events. Do not use it to share sensitive real-world location data.

## Research and reports

The standalone website's Simulation Lab runs a simplified two-axis error model:

- `dx = distance × tan(yaw_error) + position_x_error`
- `dy = distance × tan(pitch_error) + position_y_error`
- `radial_error = hypot(dx, dy)`

Yaw, pitch and position errors are independently sampled from symmetric uniform distributions. Each run records its seed, sample count, assumptions, mean radial error, RMSE, median, 95th percentile and maximum error. The report is synthetic and should not be represented as observed sensor performance.

Sample exports are available in `reports/`:

- `sample-run.json`
- `sample-run.csv`

Fresh reports can be generated from the Simulation Lab in the website.

## Privacy and device behaviour

- The website does not request camera access until the visitor presses **Start camera preview**.
- Camera video stays in the browser; this site does not upload it.
- The camera is stopped when the visitor presses Stop or leaves the page.
- Device orientation is read only after the visitor requests it. Support and permission flows vary by browser/device.
- Online multiplayer requires the visitor's own Supabase project credentials. The website does not bundle credentials.
- Avoid sharing precise or sensitive locations. The current demo transmits synthetic scene coordinates only.

## GitHub Pages deployment

A GitHub Actions workflow is included at `.github/workflows/pages.yml`.

1. Push the repository to GitHub with the default branch named `main`.
2. In the repository, open **Settings → Pages**.
3. Under **Build and deployment**, choose **GitHub Actions** as the source.
4. The workflow publishes the repository root on pushes to `main` and via manual dispatch.
5. After the first successful workflow run, GitHub Pages will show the deployed URL in Settings → Pages.

No build step or package manager is required: this is a static HTML/CSS/JavaScript project.

## Technology

- HTML, CSS and vanilla JavaScript for the single-page site.
- Three.js in the existing workbench for the synthetic 3D terrain.
- Supabase Realtime (optional, user-configured) for cross-device broadcast/presence.
- `BroadcastChannel` for same-browser multi-tab tests.
- Browser MediaDevices and Device Orientation APIs for local experiments.
- GitHub Actions for static GitHub Pages deployment.

## Development roadmap

| Phase | Focus | Current state |
|---|---|---|
| 1 | Multiplayer foundation | Local multi-tab mode available; online mode requires user-configured Supabase |
| 2 | Scientific simulation | Synthetic Monte Carlo model and report export available |
| 3 | Camera / AR experiments | Local camera preview and approximate orientation readout; no world anchor |
| 4 | Research and hardware validation | Research documentation started; calibrated hardware and field validation are future work |

## Technical references

- [Supabase Realtime](https://supabase.com/docs/guides/realtime)
- [MDN: `getUserMedia`](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getUserMedia)
- [MDN: Device Orientation Events](https://developer.mozilla.org/en-US/docs/Web/API/Device_orientation_events)
- [MDN: WebXR Device API](https://developer.mozilla.org/en-US/docs/Web/API/WebXR_Device_API)
- [GitHub Pages with Actions](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)

## Contribution notes

Keep generated/simulated data clearly separated from field observations. Document experiment settings and seeds, do not commit private service credentials, and describe unsupported browser/device features honestly.
