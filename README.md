<div align="center">
  <img src="assets/profile-banner.png" alt="Mohd Nabil — Cybersecurity Student · Systems & Security Tooling · Chrome Extension Dev" width="100%" />

  <br /><br />

  <h3>Building software, exploring systems, and developing practical security tools.</h3>
  <p>Cybersecurity student interested in systems engineering, reverse engineering, digital forensics, browser technologies, and software development.</p>

  <p>
    <a href="https://nabvbl.my">
      <img src="assets/btn-portfolio.svg" alt="EXPLORE MY PORTFOLIO ↗" height="40" />
    </a>
  </p>

  <p>
    <a href="https://www.linkedin.com/in/mohd-nabil-bin-arjuna-68224726b">
      <img src="assets/btn-linkedin.svg" alt="LinkedIn" height="36" />
    </a>
    &nbsp;
    <a href="mailto:mohdnabil805@gmail.com">
      <img src="assets/btn-email.svg" alt="Email" height="36" />
    </a>
    &nbsp;
    <a href="https://nabvbl.my">
      <img src="assets/btn-website.svg" alt="Personal Portfolio — nabvbl.my" height="36" />
    </a>
    &nbsp;
    <a href="https://github.com/nabvbl/kestrel">
      <img src="assets/btn-kestrel.svg" alt="Featured Project — Kestrel (x64)" height="36" />
    </a>
  </p>
</div>

---

## About Me

- **Education:** Diploma in Computer Science (Cyber Security) at **UNIMY** — **Dean's List**, **CGPA 3.49**
- **Leadership:** **Vice President**, UNIMY Cybersecurity Club · **Student Representative Council (SRC) Representative**
- **Technical Focus:** Cybersecurity · Digital Forensics · Reverse Engineering · Systems & Security Tooling · Browser Extension Development
- **Core Interests:** Win32 process internals and memory analysis, privacy-first local tooling, automated reconnaissance, and practical security engineering

---

## Featured Engineering Projects

### <img src="assets/kestrel-mark.svg" alt="Kestrel emblem" width="24" height="24" align="absmiddle" /> &nbsp;[Kestrel](https://github.com/nabvbl/kestrel) — Flagship Systems Tool

> A 64-bit Windows process memory scanner, live struct dissector, and reverse-engineering workstation.

<a href="https://github.com/nabvbl/kestrel">
  <img src="assets/project-kestrel.png" alt="Kestrel — 64-bit Windows process memory scanner, live struct dissector, and ASLR pointer workstation" width="100%" />
</a>

- **Stack:** `Rust` · `Tauri v2` · `Win32 API` · `React 19` · `TypeScript` · `Tailwind CSS v4`
- **Memory Engine:** Parallel `rayon` chunked scanning across `MEM_COMMIT` regions (`All Types`, `Int32`, `Int64`, `Float`, `Double`) with paginated IPC (`get_scan_page`).
- **Inspection & Dissection:** Live `-0x40` to `+0x100` **Struct Peeker**, Hex + ASCII viewer (`read_memory_chunk`), and Loaded Modules browser.
- **ASLR & Workspaces:** Reverse-BFS pointer scanner resolving `"module.exe"+base_offset -> [offsets...]` chains, configurable `25ms` freeze loop, `SeDebugPrivilege` elevation, `EnumWindows` / `ExtractIconExW` process discovery, and `.kestrel` JSON profiles.
- **Repository:** [`github.com/nabvbl/kestrel`](https://github.com/nabvbl/kestrel)

<br />

### [SnapNotes](https://github.com/nabvbl/snapnotes) — Chrome Extension · [Chrome Web Store ↗](https://chromewebstore.google.com/detail/beeecpdopcpnffelegcphkgficlclcjm)

> Privacy-first Chrome extension for drag-select screenshot OCR, translation, and searchable local study notes. **Published on the Chrome Web Store** — 100% on-device with zero telemetry.

<a href="https://chromewebstore.google.com/detail/beeecpdopcpnffelegcphkgficlclcjm">
  <img src="assets/project-snapnotes.png" alt="SnapNotes — Privacy-first Chrome extension for offline screenshot OCR" width="100%" />
</a>

- **Stack:** `Chrome Extension (Manifest V3)` · `JavaScript` · `Tesseract.js (WASM)` · `IndexedDB`
- **Capabilities:** Drag-select OCR (`Alt+Shift+S`) with live overlay and PDF fallback panel modes, bundled offline Tesseract.js engine (no remote uploads), `IndexedDB` full-text note search, auto subject tagging, Smart Format, and Google Translate shortcut.
- **Links:** [`github.com/nabvbl/snapnotes`](https://github.com/nabvbl/snapnotes) · [`Chrome Web Store`](https://chromewebstore.google.com/detail/beeecpdopcpnffelegcphkgficlclcjm)

<br />

### Skyra — Bug Bounty Reconnaissance Pipeline (`Private Repository`)

> Automated subdomain enumeration and vulnerability scanning pipeline tested against authorized HackerOne scope targets.

<img src="assets/project-skyra.png" alt="Skyra — Automated bug bounty reconnaissance pipeline terminal output" width="100%" />

- **Stack:** `Bash` · `Linux` · `subfinder` · `httpx` · `waybackurls` · `nuclei`
- **Architecture:** Modular CLI workflow chaining `subfinder → httpx → waybackurls → nuclei` for rapid attack-surface discovery and repeatable reconnaissance.

<br />

### pwguard — Local Credential Audit Utility (`Private Repository`)

> Local-only password manager audit and rotation tracker built to identify compromised, weak, and reused credentials without exposing plaintext passwords.

<img src="assets/project-pwguard.png" alt="pwguard — Local Flask and SQLite password audit dashboard" width="100%" />

- **Stack:** `Python` · `Flask` · `SQLite` · `HIBP k-Anonymity API`
- **Implementation:** Binds strictly to `127.0.0.1`, imports Google Password Manager CSV exports, queries Have I Been Pwned using 5-character SHA-1 k-anonymity prefixes, tracks password rotation status, and includes a client-side crypto password generator.

---

## More Projects

- **[Visual Cryptography](https://github.com/nabvbl/visual-cryptography-python)** · `Python` `Pillow` `NumPy` `Tkinter` — Encrypts and reconstructs black-and-white images using two visual cryptography shares.
- **Boss Tracker** *(Private Repository)* · `Python` `Flask` `SQLite` `MT5` — Real-time trading operations dashboard with automated MetaTrader 5 balance import, equity curve, win-rate, and deposit-aware P&L analytics.
- **Mailbox / MailVault** *(Private Repository)* · `Flask` `SQLite` `IMAP` / `Next.js` `Fastify` `PostgreSQL` — Multi-account Gmail and OTP hub with automatic OTP extraction and encrypted credential management.

---

## Technical Arsenal

**Systems & Security**
`Rust` · `Tauri v2` · `Win32 API` · `Python` · `Bash` · `Linux` · `Digital Forensics` · `Reverse Engineering` · `subfinder` · `httpx` · `nuclei` · `HIBP k-Anonymity`

**Web & Extension Engineering**
`TypeScript` · `JavaScript` · `React 19` · `Tailwind CSS` · `HTML / CSS` · `Chrome Extensions (MV3)` · `Tesseract.js (WASM)` · `IndexedDB`

**Backend & Infrastructure**
`Flask` · `SQLite` · `PostgreSQL` · `IMAP` · `REST APIs` · `Git` · `Docker` · `Tailscale`

---

## GitHub Activity & Telemetry

<div align="center">
  <img src="https://github-readme-activity-graph.vercel.app/graph?username=nabvbl&bg_color=0D1117&color=8B949E&line=06B6D4&point=38BDF8&area=true&area_color=06B6D4&hide_border=false&border_color=212936" alt="Mohd Nabil GitHub Contribution Graph" width="100%" />
  <br /><br />
  <img height="165" src="https://github-readme-stats.vercel.app/api?username=nabvbl&show_icons=true&bg_color=0D1117&border_color=212936&title_color=06B6D4&icon_color=38BDF8&text_color=E6EDF3&hide_border=false" alt="Mohd Nabil GitHub Stats" />
  <img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=nabvbl&layout=compact&bg_color=0D1117&border_color=212936&title_color=06B6D4&text_color=E6EDF3&hide_border=false" alt="Top Languages" />
</div>

---

## Education & Certifications

**Academic & Campus Recognition**
- **Diploma in Computer Science (Cyber Security)** — UNIMY *(Dean's List · CGPA 3.49)*
- **Top 1 Best Poster** — Faculty Defense Showcase *(Web-Based Vulnerability Scanner, final-year project)*
- **Leadership** — Vice President, UNIMY Cybersecurity Club · Student Representative Council (SRC) Representative

<details open>
<summary><strong>6 Verified Security &amp; Computing Certifications</strong></summary>

| Certification | Issuer | Date |
| :--- | :--- | :--- |
| **Microsoft SC-900** — Security, Compliance &amp; Identity Fundamentals | Microsoft | May 2025 |
| **Ethical Hacking Fundamentals** | LearnKartS | May 2025 |
| **Introduction to Cryptography** | University of Leeds | May 2025 |
| **Introduction to Databases** | Meta | Dec 2024 |
| **IoT Devices (with Honors)** | University of Illinois | Jul 2024 |
| **Security Governance &amp; Compliance** | UC Irvine | Jan 2024 |

</details>

---

<div align="center">
  <p><strong>Full Personal Portfolio &amp; Work Log</strong></p>
  <p>
    <a href="https://nabvbl.my">
      <img src="assets/btn-portfolio.svg" alt="EXPLORE MY PORTFOLIO ↗" height="38" />
    </a>
  </p>
  <sub>Mohd Nabil · <a href="https://nabvbl.my">nabvbl.my</a> · <a href="mailto:mohdnabil805@gmail.com">mohdnabil805@gmail.com</a></sub>
</div>
