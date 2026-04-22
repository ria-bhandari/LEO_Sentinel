from http.server import BaseHTTPRequestHandler, HTTPServer
import json


SATELLITES = [
    {
        "name": "Astra-7",
        "operator": "Orbital Dynamics",
        "altitude": 545,
        "inclination": 53.0,
        "phase": 0.2,
        "velocity": 7.61,
        "risk": 0.81,
        "target": "Debris Cluster 14",
        "tca_minutes": 22,
        "miss_distance": 0.34,
        "trend": [74, 76, 79, 81, 84, 86, 88],
    },
    {
        "name": "HelioNet-12",
        "operator": "Northstar Telecom",
        "altitude": 590,
        "inclination": 97.4,
        "phase": 1.5,
        "velocity": 7.55,
        "risk": 0.58,
        "target": "Skylink-221",
        "tca_minutes": 47,
        "miss_distance": 0.71,
        "trend": [44, 46, 49, 53, 55, 58, 61],
    },
    {
        "name": "Vector-3",
        "operator": "Defense Space Lab",
        "altitude": 620,
        "inclination": 74.2,
        "phase": 2.4,
        "velocity": 7.49,
        "risk": 0.39,
        "target": "Fragment Set B",
        "tca_minutes": 68,
        "miss_distance": 1.42,
        "trend": [22, 24, 28, 31, 33, 36, 39],
    },
    {
        "name": "Meridian-88",
        "operator": "GeoVista",
        "altitude": 505,
        "inclination": 43.8,
        "phase": 4.1,
        "velocity": 7.66,
        "risk": 0.67,
        "target": "Relay-9",
        "tca_minutes": 31,
        "miss_distance": 0.49,
        "trend": [51, 52, 54, 58, 62, 66, 69],
    },
    {
        "name": "Lattice-204",
        "operator": "Aperture Systems",
        "altitude": 565,
        "inclination": 86.4,
        "phase": 5.2,
        "velocity": 7.58,
        "risk": 0.24,
        "target": "Debris Field 6",
        "tca_minutes": 95,
        "miss_distance": 2.26,
        "trend": [10, 12, 14, 16, 19, 21, 24],
    },
    {
        "name": "Kepler Edge",
        "operator": "Civic Earth Watch",
        "altitude": 530,
        "inclination": 98.1,
        "phase": 3.6,
        "velocity": 7.63,
        "risk": 0.49,
        "target": "Scout-11",
        "tca_minutes": 54,
        "miss_distance": 0.91,
        "trend": [30, 33, 36, 40, 44, 47, 50],
    },
]


HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>LEO Sentinel</title>
  <style>
    :root {
      --bg: #07131d;
      --bg-alt: #0d2230;
      --panel: rgba(7, 19, 29, 0.82);
      --panel-strong: rgba(8, 30, 41, 0.96);
      --panel-soft: rgba(10, 27, 38, 0.78);
      --line: rgba(148, 197, 226, 0.18);
      --text: #f2f5ef;
      --muted: #9cb7c6;
      --aqua: #7ef0db;
      --amber: #ffc367;
      --danger: #ff6f5e;
      --sky: #79b8ff;
      --glow: 0 20px 60px rgba(18, 111, 130, 0.24);
      --radius: 24px;
    }

    * {
      box-sizing: border-box;
    }

    html {
      scroll-behavior: smooth;
    }

    body {
      margin: 0;
      font-family: Georgia, "Times New Roman", serif;
      color: var(--text);
      background:
        radial-gradient(circle at 15% 20%, rgba(80, 178, 192, 0.18), transparent 28%),
        radial-gradient(circle at 85% 10%, rgba(255, 111, 94, 0.15), transparent 24%),
        linear-gradient(180deg, #030a10 0%, #081821 55%, #07131d 100%);
      min-height: 100vh;
      overflow-x: hidden;
    }

    body::before {
      content: "";
      position: fixed;
      inset: 0;
      background-image:
        linear-gradient(rgba(255, 255, 255, 0.04) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255, 255, 255, 0.04) 1px, transparent 1px);
      background-size: 60px 60px;
      mask-image: linear-gradient(180deg, rgba(0, 0, 0, 0.5), transparent 85%);
      pointer-events: none;
    }

    body::after {
      content: "";
      position: fixed;
      inset: 0;
      background:
        radial-gradient(circle at 20% 30%, rgba(255, 255, 255, 0.12) 0 1px, transparent 1.5px),
        radial-gradient(circle at 65% 18%, rgba(255, 255, 255, 0.1) 0 1px, transparent 1.6px),
        radial-gradient(circle at 74% 64%, rgba(255, 255, 255, 0.08) 0 1px, transparent 1.8px),
        radial-gradient(circle at 42% 82%, rgba(255, 255, 255, 0.12) 0 1px, transparent 1.7px);
      background-size: 260px 260px, 340px 340px, 300px 300px, 420px 420px;
      opacity: 0.45;
      pointer-events: none;
    }

    .shell {
      width: min(1240px, calc(100% - 32px));
      margin: 0 auto;
      padding: 24px 0 56px;
      position: relative;
      z-index: 1;
    }

    .hero {
      display: grid;
      grid-template-columns: 1.2fr 0.8fr;
      gap: 24px;
      align-items: stretch;
      padding-top: 12px;
    }

    .card {
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: var(--radius);
      box-shadow: var(--glow);
      backdrop-filter: blur(18px);
      position: relative;
      overflow: hidden;
    }

    .card::before {
      content: "";
      position: absolute;
      inset: 0 0 auto 0;
      height: 1px;
      background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.24), transparent);
      pointer-events: none;
    }

    .hero-copy {
      padding: 28px;
      position: relative;
      overflow: hidden;
      background:
        linear-gradient(135deg, rgba(126, 240, 219, 0.07), transparent 28%),
        linear-gradient(180deg, rgba(255, 255, 255, 0.03), transparent 40%),
        var(--panel);
    }

    .hero-copy::after {
      content: "";
      position: absolute;
      right: -80px;
      top: -80px;
      width: 220px;
      height: 220px;
      border-radius: 50%;
      background: radial-gradient(circle, rgba(126, 240, 219, 0.22), transparent 70%);
    }

    .hero-copy::before {
      content: "";
      position: absolute;
      inset: auto -10% -25% auto;
      width: 340px;
      height: 220px;
      background: radial-gradient(circle, rgba(121, 184, 255, 0.22), transparent 72%);
      transform: rotate(-10deg);
      pointer-events: none;
    }

    .eyebrow {
      display: inline-flex;
      align-items: center;
      gap: 10px;
      font-size: 0.8rem;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      color: var(--aqua);
      margin-bottom: 18px;
    }

    .eyebrow::before {
      content: "";
      width: 44px;
      height: 1px;
      background: linear-gradient(90deg, var(--aqua), transparent);
    }

    h1 {
      font-size: clamp(2.6rem, 6vw, 5.6rem);
      line-height: 0.95;
      margin: 0;
      letter-spacing: -0.04em;
      max-width: 11ch;
    }

    .lede {
      max-width: 58ch;
      font-family: "Avenir Next", "Segoe UI", sans-serif;
      color: var(--muted);
      font-size: 1.05rem;
      line-height: 1.75;
      margin: 22px 0 28px;
    }

    .hero-ribbon {
      display: inline-flex;
      align-items: center;
      gap: 12px;
      margin-bottom: 18px;
      padding: 10px 14px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.05);
      border: 1px solid rgba(255, 255, 255, 0.08);
      font-family: "Avenir Next", "Segoe UI", sans-serif;
      color: #d8ece8;
      font-size: 0.92rem;
    }

    .hero-ribbon strong {
      color: var(--aqua);
      font-size: 0.78rem;
      text-transform: uppercase;
      letter-spacing: 0.12em;
    }

    .cta-row,
    .stat-grid,
    .dashboard,
    .footer-note {
      opacity: 0;
      transform: translateY(18px);
      animation: rise 0.9s ease forwards;
    }

    .cta-row { animation-delay: 0.1s; }
    .stat-grid { animation-delay: 0.2s; }
    .dashboard { animation-delay: 0.3s; }
    .footer-note { animation-delay: 0.4s; }

    .cta-row {
      display: flex;
      flex-wrap: wrap;
      gap: 14px;
      margin-bottom: 30px;
    }

    .btn {
      border: 0;
      cursor: pointer;
      border-radius: 999px;
      padding: 14px 22px;
      font-weight: 700;
      letter-spacing: 0.02em;
      transition: transform 0.18s ease, box-shadow 0.18s ease, background 0.18s ease;
    }

    .btn:hover {
      transform: translateY(-2px);
    }

    .btn-primary {
      background: linear-gradient(135deg, var(--aqua), #9ad8ff);
      color: #08222a;
      box-shadow: 0 12px 28px rgba(121, 184, 255, 0.25);
    }

    .btn-secondary {
      background: rgba(255, 255, 255, 0.03);
      color: var(--text);
      border: 1px solid rgba(126, 240, 219, 0.3);
    }

    .stat-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 16px;
    }

    .stat {
      padding: 18px;
      border-radius: 18px;
      background: linear-gradient(180deg, rgba(255, 255, 255, 0.05), rgba(255, 255, 255, 0.02));
      border: 1px solid rgba(255, 255, 255, 0.06);
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.05);
    }

    .stat strong {
      display: block;
      font-size: clamp(1.6rem, 4vw, 2.5rem);
      margin-bottom: 6px;
    }

    .stat span {
      color: var(--muted);
      font-family: "Trebuchet MS", "Segoe UI", sans-serif;
      font-size: 0.95rem;
    }

    .hero-side {
      padding: 24px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 18px;
      background:
        linear-gradient(180deg, rgba(126, 240, 219, 0.09), transparent 32%),
        var(--panel-strong);
    }

    .pulse-meter {
      padding: 18px;
      border-radius: 20px;
      border: 1px solid rgba(255, 195, 103, 0.22);
      background:
        radial-gradient(circle at top right, rgba(255, 195, 103, 0.16), transparent 34%),
        linear-gradient(180deg, rgba(255, 195, 103, 0.08), rgba(255, 111, 94, 0.04));
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.06);
    }

    .label {
      font-size: 0.82rem;
      text-transform: uppercase;
      letter-spacing: 0.12em;
      color: var(--muted);
      font-family: "Trebuchet MS", "Segoe UI", sans-serif;
    }

    .pulse-meter strong {
      display: block;
      font-size: 3.8rem;
      margin: 8px 0 6px;
      color: #ffe3ad;
    }

    .pulse-bar {
      height: 12px;
      width: 100%;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.08);
      overflow: hidden;
      margin: 16px 0 10px;
    }

    .pulse-bar > div {
      height: 100%;
      width: 72%;
      border-radius: inherit;
      background: linear-gradient(90deg, var(--amber), var(--danger));
      box-shadow: 0 0 18px rgba(255, 111, 94, 0.34);
    }

    .mini-list {
      display: grid;
      gap: 12px;
    }

    .mini-item {
      display: flex;
      justify-content: space-between;
      gap: 16px;
      align-items: center;
      padding: 14px 0;
      border-bottom: 1px solid rgba(255, 255, 255, 0.08);
      font-family: "Trebuchet MS", "Segoe UI", sans-serif;
    }

    .mini-item:last-child {
      border-bottom: 0;
      padding-bottom: 0;
    }

    .dashboard {
      display: grid;
      grid-template-columns: 1.35fr 0.95fr;
      gap: 24px;
      margin-top: 24px;
    }

    .section {
      padding: 22px;
      background:
        linear-gradient(180deg, rgba(255, 255, 255, 0.025), transparent 18%),
        var(--panel-soft);
    }

    .section-title {
      display: flex;
      justify-content: space-between;
      align-items: end;
      gap: 14px;
      margin-bottom: 18px;
    }

    .section-title h2 {
      margin: 0;
      font-size: 1.45rem;
      letter-spacing: -0.03em;
    }

    .section-title p {
      margin: 6px 0 0;
      color: var(--muted);
      font-size: 0.95rem;
      font-family: "Trebuchet MS", "Segoe UI", sans-serif;
    }

    .canvas-wrap {
      border-radius: 22px;
      overflow: hidden;
      border: 1px solid rgba(121, 184, 255, 0.16);
      background:
        linear-gradient(180deg, rgba(126, 240, 219, 0.04), transparent 28%),
        radial-gradient(circle at center, rgba(44, 91, 120, 0.22), rgba(4, 11, 18, 0.94) 66%),
        #03070c;
      box-shadow: inset 0 0 80px rgba(121, 184, 255, 0.08);
    }

    #orbitCanvas {
      width: 100%;
      display: block;
      aspect-ratio: 1.2 / 1;
    }

    .legend {
      display: flex;
      flex-wrap: wrap;
      gap: 10px 18px;
      margin-top: 16px;
      color: var(--muted);
      font-size: 0.92rem;
      font-family: "Trebuchet MS", "Segoe UI", sans-serif;
    }

    .legend span {
      display: inline-flex;
      align-items: center;
      gap: 8px;
    }

    .dot {
      width: 10px;
      height: 10px;
      border-radius: 50%;
      display: inline-block;
    }

    .grid-two {
      display: grid;
      gap: 24px;
    }

    .risk-list {
      display: grid;
      gap: 12px;
    }

    .risk-card {
      padding: 16px;
      border-radius: 18px;
      background:
        linear-gradient(180deg, rgba(255, 255, 255, 0.045), rgba(255, 255, 255, 0.02)),
        rgba(255, 255, 255, 0.03);
      border: 1px solid rgba(255, 255, 255, 0.07);
      font-family: "Avenir Next", "Segoe UI", sans-serif;
      transition: transform 0.18s ease, border-color 0.18s ease, background 0.18s ease, box-shadow 0.18s ease;
      cursor: pointer;
    }

    .risk-card:hover,
    .risk-card.active {
      transform: translateY(-2px);
      border-color: rgba(126, 240, 219, 0.34);
      background: rgba(126, 240, 219, 0.06);
      box-shadow: 0 18px 40px rgba(4, 18, 25, 0.34);
    }

    .risk-top,
    .risk-bottom,
    .slider-row,
    .sim-grid {
      display: flex;
      justify-content: space-between;
      gap: 14px;
      align-items: center;
    }

    .risk-top strong {
      font-size: 1.02rem;
    }

    .badge {
      padding: 6px 10px;
      border-radius: 999px;
      font-size: 0.76rem;
      font-weight: 700;
      letter-spacing: 0.08em;
      text-transform: uppercase;
    }

    .critical { background: rgba(255, 111, 94, 0.14); color: #ffb2a8; }
    .elevated { background: rgba(255, 195, 103, 0.14); color: #ffd79c; }
    .stable { background: rgba(126, 240, 219, 0.14); color: #b7fff3; }

    .risk-bottom {
      margin-top: 10px;
      color: var(--muted);
      font-size: 0.9rem;
    }

    .trendline {
      display: block;
      width: 100%;
      height: 42px;
      margin-top: 14px;
      opacity: 0.9;
    }

    .simulator {
      padding: 18px;
      border-radius: 22px;
      background:
        radial-gradient(circle at top right, rgba(121, 184, 255, 0.14), transparent 35%),
        linear-gradient(180deg, rgba(121, 184, 255, 0.08), rgba(255, 255, 255, 0.02));
      border: 1px solid rgba(121, 184, 255, 0.14);
    }

    .simulator h3,
    .impact h3 {
      margin: 0 0 12px;
      font-size: 1.05rem;
    }

    .simulator p,
    .impact p,
    .slider-row span,
    .slider-row output {
      font-family: "Trebuchet MS", "Segoe UI", sans-serif;
    }

    .control-stack {
      display: grid;
      gap: 14px;
      margin: 18px 0;
    }

    .slider-row {
      align-items: start;
      gap: 18px;
      flex-wrap: wrap;
    }

    .slider-row label {
      flex: 1 1 180px;
    }

    .slider-row span {
      display: block;
      color: var(--muted);
      margin-bottom: 8px;
      font-size: 0.92rem;
    }

    input[type="range"] {
      width: 100%;
      accent-color: var(--aqua);
    }

    .slider-row output {
      min-width: 92px;
      text-align: right;
      font-weight: 700;
      color: var(--aqua);
      padding-top: 26px;
    }

    .sim-grid {
      align-items: stretch;
      gap: 12px;
      flex-wrap: wrap;
      margin-top: 18px;
    }

    .sim-stat {
      flex: 1 1 130px;
      padding: 14px;
      border-radius: 18px;
      background: linear-gradient(180deg, rgba(255, 255, 255, 0.04), rgba(0, 0, 0, 0.12));
      border: 1px solid rgba(255, 255, 255, 0.06);
    }

    .sim-stat strong {
      display: block;
      font-size: 1.5rem;
      margin-top: 6px;
    }

    .impact {
      margin-top: 16px;
      padding: 18px;
      border-radius: 18px;
      background: rgba(255, 111, 94, 0.08);
      border: 1px solid rgba(255, 111, 94, 0.16);
    }

    .footer-note {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 18px;
      margin-top: 24px;
    }

    .footer-card {
      padding: 20px;
      background:
        linear-gradient(180deg, rgba(255, 255, 255, 0.03), transparent 28%),
        var(--panel-soft);
    }

    .footer-card h3 {
      margin: 0 0 10px;
      font-size: 1rem;
    }

    .footer-card p {
      margin: 0;
      color: var(--muted);
      font-family: "Trebuchet MS", "Segoe UI", sans-serif;
      line-height: 1.65;
    }

    @keyframes rise {
      to {
        opacity: 1;
        transform: translateY(0);
      }
    }

    @media (max-width: 1024px) {
      .hero,
      .dashboard,
      .footer-note {
        grid-template-columns: 1fr;
      }

      .stat-grid {
        grid-template-columns: 1fr;
      }
    }

    @media (max-width: 640px) {
      .shell {
        width: min(100% - 18px, 1240px);
        padding-bottom: 32px;
      }

      .hero-copy,
      .hero-side,
      .section {
        padding: 18px;
      }

      h1 {
        max-width: none;
      }

      .section-title {
        flex-direction: column;
        align-items: start;
      }
    }
  </style>
</head>
<body>
  <div class="shell">
    <section class="hero">
      <article class="card hero-copy">
        <div class="eyebrow">Low Earth Orbit Collision Intelligence</div>
        <div class="hero-ribbon">
          <strong>Mission View</strong>
          <span>Predict congestion, prioritize maneuvers, and reduce reactive operations.</span>
        </div>
        <h1>See congestion before it becomes impact.</h1>
        <p class="lede">
          LEO Sentinel is a visual + predictive collision tool for operators managing an orbital environment that is getting crowded fast.
          We map satellites in motion, flag high-risk conjunctions, and simulate “what if we change orbit?” decisions before they become expensive reactive maneuvers.
        </p>
        <div class="cta-row">
          <button class="btn btn-primary" onclick="document.getElementById('dashboard').scrollIntoView()">Open Live Monitor</button>
          <button class="btn btn-secondary" onclick="focusHighestRisk()">Jump To Highest Risk</button>
        </div>
        <div class="stat-grid">
          <div class="stat">
            <strong>34,000+</strong>
            <span>tracked objects create dense operating lanes in LEO</span>
          </div>
          <div class="stat">
            <strong>$150K+</strong>
            <span>typical cost of an unnecessary avoidance maneuver campaign</span>
          </div>
          <div class="stat">
            <strong>Minutes</strong>
            <span>matter when conjunction handling is still mostly reactive</span>
          </div>
        </div>
      </article>

      <aside class="card hero-side">
        <div class="pulse-meter">
          <div class="label">Current Congestion Pulse</div>
          <strong>72%</strong>
          <div>High-density orbital traffic across 500-620 km shells</div>
          <div class="pulse-bar"><div></div></div>
          <div class="label">Why this matters</div>
          <div style="margin-top: 8px; color: var(--muted); font-family: 'Trebuchet MS', 'Segoe UI', sans-serif; line-height: 1.65;">
            Collision avoidance is operationally expensive, safety-critical, and increasingly strategic for governments and commercial constellations alike.
          </div>
        </div>

        <div>
          <div class="label" style="margin-bottom: 10px;">What teams need</div>
          <div class="mini-list">
            <div class="mini-item">
              <span>Continuous tracking</span>
              <strong style="color: var(--sky);">Live map</strong>
            </div>
            <div class="mini-item">
              <span>Decision support</span>
              <strong style="color: var(--amber);">Risk ranking</strong>
            </div>
            <div class="mini-item">
              <span>Maneuver planning</span>
              <strong style="color: var(--aqua);">What-if sim</strong>
            </div>
          </div>
        </div>
      </aside>
    </section>

    <section id="dashboard" class="dashboard">
      <article class="card section">
        <div class="section-title">
          <div>
            <h2>Real-Time Orbit Map</h2>
            <p>Simulated live telemetry of active satellites and conjunction corridors</p>
          </div>
          <div class="label" id="clockLabel">Refreshing now</div>
        </div>
        <div class="canvas-wrap">
          <canvas id="orbitCanvas" width="920" height="760"></canvas>
        </div>
        <div class="legend">
          <span><i class="dot" style="background: var(--aqua);"></i> Active satellites</span>
          <span><i class="dot" style="background: var(--danger);"></i> Elevated conjunction nodes</span>
          <span><i class="dot" style="background: var(--amber);"></i> Predicted close approach arc</span>
        </div>
      </article>

      <aside class="grid-two">
        <section class="card section">
          <div class="section-title">
            <div>
              <h2>High-Risk Conjunctions</h2>
              <p>Sorted by composite risk across miss distance, timing, and shell density</p>
            </div>
          </div>
          <div class="risk-list" id="riskList"></div>
        </section>

        <section class="card section">
          <div class="section-title">
            <div>
              <h2>What If We Change Orbit?</h2>
              <p>Adjust altitude, inclination, and phase to see the maneuver effect instantly</p>
            </div>
          </div>
          <div class="simulator">
            <h3 id="simTarget">Scenario for Astra-7</h3>
            <p id="simDescription" style="color: var(--muted); line-height: 1.7; margin: 0;">
              Evaluate whether a small shell raise reduces conjunction risk without introducing a new crossing.
            </p>
            <div class="control-stack">
              <div class="slider-row">
                <label>
                  <span>Altitude change</span>
                  <input id="altitudeSlider" type="range" min="-40" max="40" value="0" />
                </label>
                <output id="altitudeOutput">+0 km</output>
              </div>
              <div class="slider-row">
                <label>
                  <span>Inclination trim</span>
                  <input id="inclinationSlider" type="range" min="-6" max="6" step="0.1" value="0" />
                </label>
                <output id="inclinationOutput">+0.0 deg</output>
              </div>
              <div class="slider-row">
                <label>
                  <span>Phase offset</span>
                  <input id="phaseSlider" type="range" min="-20" max="20" value="0" />
                </label>
                <output id="phaseOutput">+0 min</output>
              </div>
            </div>

            <div class="sim-grid">
              <div class="sim-stat">
                <div class="label">Projected risk</div>
                <strong id="projectedRisk">81%</strong>
              </div>
              <div class="sim-stat">
                <div class="label">Miss distance</div>
                <strong id="projectedDistance">0.34 km</strong>
              </div>
              <div class="sim-stat">
                <div class="label">Fuel delta</div>
                <strong id="projectedFuel">0.0 m/s</strong>
              </div>
            </div>

            <div class="impact">
              <h3>Decision Insight</h3>
              <p id="impactText" style="margin: 0; line-height: 1.7;">
                This object is inside the urgent review window. A modest altitude raise is likely to reduce risk faster than waiting for another tracking cycle.
              </p>
            </div>
          </div>
        </section>
      </aside>
    </section>

    <section class="footer-note">
      <article class="card footer-card">
        <h3>Operational Cost</h3>
        <p>
          Every unnecessary maneuver consumes propellant, staffing time, and mission margin. Better forecasting cuts false positives before they become budget and scheduling pain.
        </p>
      </article>
      <article class="card footer-card">
        <h3>Safety Pressure</h3>
        <p>
          Thousands of satellites and debris fragments now share the same finite altitude bands. The challenge is no longer just awareness. It is response speed and confidence.
        </p>
      </article>
      <article class="card footer-card">
        <h3>Strategic Relevance</h3>
        <p>
          Government operators, launch providers, and private constellations all need the same thing: a fast, visual way to understand conjunction risk before it turns into a reactive scramble.
        </p>
      </article>
    </section>
  </div>

  <script>
    const satellites = __SATELLITES__;
    let selectedIndex = 0;
    let tick = 0;

    const riskList = document.getElementById("riskList");
    const clockLabel = document.getElementById("clockLabel");
    const simTarget = document.getElementById("simTarget");
    const simDescription = document.getElementById("simDescription");
    const altitudeSlider = document.getElementById("altitudeSlider");
    const inclinationSlider = document.getElementById("inclinationSlider");
    const phaseSlider = document.getElementById("phaseSlider");
    const altitudeOutput = document.getElementById("altitudeOutput");
    const inclinationOutput = document.getElementById("inclinationOutput");
    const phaseOutput = document.getElementById("phaseOutput");
    const projectedRisk = document.getElementById("projectedRisk");
    const projectedDistance = document.getElementById("projectedDistance");
    const projectedFuel = document.getElementById("projectedFuel");
    const impactText = document.getElementById("impactText");

    function riskTier(risk) {
      if (risk >= 0.7) return ["critical", "Critical"];
      if (risk >= 0.45) return ["elevated", "Elevated"];
      return ["stable", "Stable"];
    }

    function makeTrendSVG(values) {
      const width = 220;
      const height = 42;
      const min = Math.min(...values);
      const max = Math.max(...values);
      const span = Math.max(1, max - min);
      const points = values.map((value, index) => {
        const x = (index / (values.length - 1)) * width;
        const y = height - ((value - min) / span) * (height - 8) - 4;
        return `${x.toFixed(1)},${y.toFixed(1)}`;
      }).join(" ");
      const fillPoints = `0,${height} ${points} ${width},${height}`;
      return `
        <svg class="trendline" viewBox="0 0 ${width} ${height}" preserveAspectRatio="none" aria-hidden="true">
          <defs>
            <linearGradient id="trendStroke" x1="0%" x2="100%" y1="0%" y2="0%">
              <stop offset="0%" stop-color="#7ef0db" />
              <stop offset="100%" stop-color="#ffc367" />
            </linearGradient>
            <linearGradient id="trendFill" x1="0%" x2="0%" y1="0%" y2="100%">
              <stop offset="0%" stop-color="rgba(126, 240, 219, 0.35)" />
              <stop offset="100%" stop-color="rgba(126, 240, 219, 0)" />
            </linearGradient>
          </defs>
          <polyline fill="url(#trendFill)" stroke="none" points="${fillPoints}" />
          <polyline fill="none" stroke="url(#trendStroke)" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" points="${points}" />
        </svg>
      `;
    }

    function renderRiskList() {
      const sorted = [...satellites]
        .map((sat, index) => ({ ...sat, index }))
        .sort((a, b) => b.risk - a.risk);

      riskList.innerHTML = sorted
        .map((sat) => {
          const [klass, label] = riskTier(sat.risk);
          return `
            <article class="risk-card ${sat.index === selectedIndex ? "active" : ""}" data-index="${sat.index}">
              <div class="risk-top">
                <div>
                  <strong>${sat.name}</strong>
                  <div style="margin-top: 4px; color: var(--muted);">${sat.operator}</div>
                </div>
                <span class="badge ${klass}">${label}</span>
              </div>
              <div class="risk-bottom">
                <span>TCA ${sat.tca_minutes} min</span>
                <span>${Math.round(sat.risk * 100)}% risk</span>
                <span>${sat.miss_distance.toFixed(2)} km miss</span>
              </div>
              ${makeTrendSVG(sat.trend)}
            </article>
          `;
        })
        .join("");

      document.querySelectorAll(".risk-card").forEach((card) => {
        card.addEventListener("click", () => {
          selectedIndex = Number(card.dataset.index);
          altitudeSlider.value = 0;
          inclinationSlider.value = 0;
          phaseSlider.value = 0;
          renderRiskList();
          updateScenario();
        });
      });
    }

    function updateScenario() {
      const sat = satellites[selectedIndex];
      const altitudeDelta = Number(altitudeSlider.value);
      const inclinationDelta = Number(inclinationSlider.value);
      const phaseDelta = Number(phaseSlider.value);

      altitudeOutput.textContent = `${altitudeDelta >= 0 ? "+" : ""}${altitudeDelta} km`;
      inclinationOutput.textContent = `${inclinationDelta >= 0 ? "+" : ""}${inclinationDelta.toFixed(1)} deg`;
      phaseOutput.textContent = `${phaseDelta >= 0 ? "+" : ""}${phaseDelta} min`;

      const altitudeFactor = Math.abs(altitudeDelta) * 0.009;
      const inclinationFactor = Math.abs(inclinationDelta) * 0.035;
      const phaseFactor = Math.abs(phaseDelta) * 0.012;
      const riskDrop = Math.min(0.52, altitudeFactor + inclinationFactor + phaseFactor);
      const projected = Math.max(0.08, sat.risk - riskDrop);
      const distance = Math.max(0.18, sat.miss_distance + altitudeFactor * 3.4 + inclinationFactor * 2.1 + phaseFactor * 1.4);
      const fuel = Math.abs(altitudeDelta) * 0.09 + Math.abs(inclinationDelta) * 0.75 + Math.abs(phaseDelta) * 0.03;

      simTarget.textContent = `Scenario for ${sat.name}`;
      simDescription.textContent = `${sat.name} from ${sat.operator} is currently tracking toward ${sat.target}. Explore a small maneuver before the next time of closest approach in ${sat.tca_minutes} minutes.`;
      projectedRisk.textContent = `${Math.round(projected * 100)}%`;
      projectedDistance.textContent = `${distance.toFixed(2)} km`;
      projectedFuel.textContent = `${fuel.toFixed(1)} m/s`;

      if (projected <= 0.3) {
        impactText.textContent = "This maneuver meaningfully de-risks the conjunction. It likely buys enough separation to avoid an urgent operator escalation.";
      } else if (projected <= 0.55) {
        impactText.textContent = "The maneuver improves separation, but the event still deserves another tracking update before execution authority is cleared.";
      } else {
        impactText.textContent = "This object remains inside the urgent review window. A larger shell change or coordinated timing adjustment may be needed.";
      }
    }

    altitudeSlider.addEventListener("input", updateScenario);
    inclinationSlider.addEventListener("input", updateScenario);
    phaseSlider.addEventListener("input", updateScenario);

    function focusHighestRisk() {
      const highest = satellites
        .map((sat, index) => ({ risk: sat.risk, index }))
        .sort((a, b) => b.risk - a.risk)[0];
      selectedIndex = highest.index;
      renderRiskList();
      updateScenario();
      document.getElementById("dashboard").scrollIntoView({ behavior: "smooth" });
    }

    window.focusHighestRisk = focusHighestRisk;

    const canvas = document.getElementById("orbitCanvas");
    const ctx = canvas.getContext("2d");

    function drawScene() {
      const width = canvas.width;
      const height = canvas.height;
      ctx.clearRect(0, 0, width, height);

      const cx = width / 2;
      const cy = height / 2;
      const baseRadius = Math.min(width, height) * 0.18;

      const gradient = ctx.createRadialGradient(cx, cy, 20, cx, cy, baseRadius);
      gradient.addColorStop(0, "#2da7c4");
      gradient.addColorStop(0.45, "#0f5378");
      gradient.addColorStop(1, "#072138");
      ctx.fillStyle = gradient;
      ctx.beginPath();
      ctx.arc(cx, cy, baseRadius, 0, Math.PI * 2);
      ctx.fill();

      ctx.strokeStyle = "rgba(255,255,255,0.08)";
      ctx.lineWidth = 1;
      for (let i = 0; i < 4; i += 1) {
        ctx.beginPath();
        ctx.arc(cx, cy, baseRadius + 58 + i * 54, 0, Math.PI * 2);
        ctx.stroke();
      }

      satellites.forEach((sat, index) => {
        const orbitRadius = baseRadius + (sat.altitude - 470) * 0.72;
        const angle = sat.phase + tick * sat.velocity * 0.003;
        const x = cx + Math.cos(angle) * orbitRadius;
        const y = cy + Math.sin(angle) * orbitRadius * (0.62 + sat.inclination / 180);

        ctx.strokeStyle = index === selectedIndex ? "rgba(255, 195, 103, 0.85)" : "rgba(121, 184, 255, 0.22)";
        ctx.lineWidth = index === selectedIndex ? 2 : 1;
        ctx.beginPath();
        ctx.ellipse(cx, cy, orbitRadius, orbitRadius * (0.62 + sat.inclination / 180), 0, 0, Math.PI * 2);
        ctx.stroke();

        if (sat.risk > 0.55) {
          ctx.strokeStyle = "rgba(255, 111, 94, 0.5)";
          ctx.setLineDash([7, 8]);
          ctx.beginPath();
          ctx.arc(cx, cy, orbitRadius, angle - 0.18, angle + 0.18);
          ctx.stroke();
          ctx.setLineDash([]);
        }

        ctx.fillStyle = index === selectedIndex ? "#ffc367" : sat.risk > 0.6 ? "#ff6f5e" : "#7ef0db";
        ctx.beginPath();
        ctx.arc(x, y, index === selectedIndex ? 7 : 5, 0, Math.PI * 2);
        ctx.fill();

        if (index === selectedIndex) {
          ctx.strokeStyle = "rgba(255, 195, 103, 0.45)";
          ctx.beginPath();
          ctx.arc(x, y, 16 + Math.sin(tick * 0.08) * 2, 0, Math.PI * 2);
          ctx.stroke();
        }
      });

      ctx.fillStyle = "rgba(242,245,239,0.72)";
      ctx.font = "16px Trebuchet MS";
      ctx.fillText("Earth", cx - 20, cy + 6);

      tick += 1;
      const now = new Date();
      clockLabel.textContent = `Refreshing ${now.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit", second: "2-digit" })}`;
      requestAnimationFrame(drawScene);
    }

    renderRiskList();
    updateScenario();
    drawScene();
  </script>
</body>
</html>
"""


class Handler(BaseHTTPRequestHandler):
    def _send_html(self, body=True):
        payload = HTML.replace("__SATELLITES__", json.dumps(SATELLITES))
        content = payload.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        if body:
            self.wfile.write(content)

    def do_GET(self):
        if self.path not in ("/", "/index.html"):
            self.send_error(404, "Not Found")
            return

        self._send_html(body=True)

    def do_HEAD(self):
        if self.path not in ("/", "/index.html"):
            self.send_error(404, "Not Found")
            return

        self._send_html(body=False)

    def log_message(self, format, *args):
        return


def run():
    server = HTTPServer(("127.0.0.1", 8000), Handler)
    print("Serving LEO Sentinel at http://127.0.0.1:8000")
    server.serve_forever()


if __name__ == "__main__":
    run()
