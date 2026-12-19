![Mohd Nabil — Software. Systems. Security. The cobalt NABVBL mark sits within sculpted obsidian surfaces.](assets/hero/sculptural-engineering.webp)

I’m **Mohd Nabil**. I write tools for inspecting Windows processes, turning screenshots into searchable notes, and automating day-to-day operations.

[Portfolio](https://nabvbl.my/) · [LinkedIn](https://www.linkedin.com/in/nabvbl/)

## Selected work

### Kestrel

Windows x64 · [v1.0.0 release](https://github.com/nabvbl/kestrel/releases/tag/v1.0.0)

Kestrel brings live memory scans and structure inspection into one desktop workspace. Its Rust backend scans in parallel through Win32 APIs. The Tauri v2 interface lets you compare typed values, view raw bytes, and inspect loaded modules.

![Kestrel’s cyan-accented interface showing memory scan results beside the live structure inspector.](assets/projects/kestrel-structure.webp)

[Source](https://github.com/nabvbl/kestrel) · [Security policy](https://github.com/nabvbl/kestrel/security/policy)

### NexusADB

Windows x64 · [v1.0.0 release](https://github.com/nabvbl/nexusadb/releases/tag/v1.0.0)

NexusADB brings Android device management into one desktop workspace. Its Electron and TypeScript interface uses ADB for device telemetry, package management, debloating, file transfers, and diagnostics, with optional scrcpy screen mirroring.

![NexusADB’s crimson-accented dashboard showing a connected Redmi 7, live battery and memory readings, and device controls.](assets/projects/nexusadb-dashboard.webp)

[Source](https://github.com/nabvbl/nexusadb) · [Security policy](https://github.com/nabvbl/nexusadb/security/policy)

### SnapNotes

Chrome extension · [Chrome Web Store](https://chromewebstore.google.com/detail/beeecpdopcpnffelegcphkgficlclcjm)

Select text in a slide, PDF, or video frame and save it as a searchable note. The Manifest V3 extension runs bundled Tesseract.js on-device and stores notes in IndexedDB. It also offers a separate Google Translate shortcut.

<img src="assets/projects/snapnotes-capture.webp" width="480" alt="SnapNotes’ lime-accented interface with a selected area above the extracted text and Save Note button." />

[Source](https://github.com/nabvbl/snapnotes) · [Privacy policy](https://nabvbl.github.io/snapnotes-privacy/)

### Visual Cryptography

A Python desktop prototype for visual secret sharing. Pillow and NumPy split a black-and-white image into two shares that reconstruct it when combined. Tkinter provides the image-selection and preview interface.

[Source and example output](https://github.com/nabvbl/visual-cryptography-python)

<details>
<summary>More projects</summary>

- [pwguard](https://nabvbl.my/#pwguard) · A local password audit and rotation tracker that checks breach exposure with HIBP’s k-anonymity API.
- [MailVault](https://nabvbl.my/#mailvault) · A self-hosted inbox for multiple Gmail accounts.
- [Boss Tracker](https://nabvbl.my/#boss-tracker) · A trading operations dashboard with MT5 balance imports.

</details>

## Engineering capabilities

**Systems software** · Windows process inspection with Rust and Win32, plus desktop UI work in Tauri, React, and TypeScript.

**Browser extensions and local data** · Manifest V3, JavaScript, local OCR with WebAssembly, and IndexedDB.

**Application security and delivery** · Audited an internal PHP/MySQL CRM for broken access control and implemented role-based permissions. Published a [reusable CI security baseline](https://github.com/nabvbl/devsecops-toolkit/blob/main/docs/baseline.md).

**Workflow automation** · Built AI-assisted messaging workflows, order reconciliation in Google Apps Script, and scheduled publishing with Python and Linux cron.

<details>
<summary>Experience, education, and certifications</summary>

**IT & AI Operations Intern** · AdDar Global Sdn. Bhd. (Addar Beauty), Kuala Lumpur · Sep–Dec 2026

- Implemented role-based permissions for sales agents and administrators in the internal CRM.
- Built customer service workflows and comment triage with keyword and negation filters and a deduplication window.
- Automated order reconciliation, scheduled publishing across 10 brand pages, and wrote system procedures and handover documentation.
- Helped assess prospective IT interns.

**Diploma studies in Computer Science (Cyber Security)** · UNIMY

- Dean’s List recognition with a 3.49 CGPA and Best Poster recognition for a final-year security auditing prototype.
- Served as Vice President of the UNIMY Cybersecurity Club and represented the school on the Student Representative Council.
- [Certification records](https://nabvbl.my/#certifications) cover Microsoft SC-900, ethical hacking, cryptography, databases, IoT, and security governance.

</details>

## Security work and research interests

My current interests are Windows internals, reverse engineering, and digital forensics. My public projects include [Kestrel](https://github.com/nabvbl/kestrel) for hands-on memory inspection and [Visual Cryptography](https://github.com/nabvbl/visual-cryptography-python) for experimenting with visual secret sharing. My [final-year security auditing prototype](https://nabvbl.my/#vulnerability-scanner) is documented in the portfolio and has been archived.

## Engineering activity

- **7 Dec 2026** · [Kestrel v1.0.0](https://github.com/nabvbl/kestrel/releases/tag/v1.0.0) shipped for Windows x64.
- **15 Dec 2026 snapshot** · [8 public repositories](https://github.com/nabvbl?tab=repositories). GitHub shows the [live contribution history](https://github.com/nabvbl).

## Contact

[Email me](mailto:mohdnabil805@gmail.com) about software, security tooling, or workflow automation. The [work log](https://nabvbl.my/diary) has longer notes on what I’m building.
