# LEO Sentinel

Note: Built with Codex

LEO Sentinel is a lightweight visual concept for monitoring collision risk in Low Earth Orbit.

It presents a polished, interactive dashboard that helps explain three core ideas:

- map satellites in motion
- flag high-risk conjunctions
- simulate "what if we change orbit?" maneuvers

The project is designed as a simple single-file Python app that serves an HTML/CSS/JavaScript interface with no external dependencies.

## Why It Matters

Low Earth Orbit is getting crowded fast.

Thousands of active satellites and debris objects share a limited set of orbital shells, and conjunction management is often expensive, reactive, and operationally complex. LEO Sentinel is meant to communicate that problem in a more visual, accessible, and decision-oriented way.

This concept is relevant to:

- commercial satellite operators
- launch and mission planning teams
- government and defense space programs
- anyone exploring space traffic management UX

## Features

- Animated orbit visualization for active satellites
- Ranked high-risk conjunction list
- Interactive "what-if" maneuver simulator
- Responsive, presentation-friendly interface
- Zero-dependency Python server

## Tech Stack

- Python 3
- Built-in `http.server`
- Vanilla HTML, CSS, and JavaScript

## Project Structure

```text
.
├── main.py
├── README.md
├── LICENSE
└── .gitignore
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/leo-sentinel.git
cd leo-sentinel
```

### 2. Run the app

```bash
python3 main.py
```

### 3. Open it in your browser

Visit:

```text
http://127.0.0.1:8000
```

## Notes

- The orbital activity shown in the app is simulated demo data.
- This repo currently focuses on product storytelling and interface design, not production-grade orbital mechanics.
- The current implementation is intentionally lightweight so it is easy to demo, share, and extend.

## Future Ideas

- Connect to live TLE or conjunction data sources
- Add filtering by operator, altitude band, or risk tier
- Support multiple scenario comparisons
- Export reports for mission planning reviews
- Convert the app into a static deployable site

## GitHub Tips

If you plan to publish this repo, consider updating:

- the clone URL in this README
- the repository name
- the screenshot/demo section once you have hosted it publicly

## License

This project is available under the MIT License. See [LICENSE](LICENSE).
