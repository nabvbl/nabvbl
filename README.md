<div align="center">
  <img src="assets/profile-banner.png" alt="Mohd Nabil — Cybersecurity & Systems Tooling" width="100%" />

  <br />
  <br />

  <a href="https://git.io/typing-svg">
    <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=18&duration=2800&pause=900&color=38BDF8&center=true&vCenter=true&width=720&lines=Cybersecurity+Diploma+Student+%40+UNIMY+(CGPA+3.49);Building+Kestrel+%E2%80%94+64-Bit+Windows+Memory+Analyzer;Published+Chrome+Extension+Dev+(SnapNotes);Digital+Forensics+%C2%B7+Reverse+Engineering+%C2%B7+Recon+Tooling" alt="Typing SVG" />
  </a>

  <p>
    <a href="https://www.linkedin.com/in/mohd-nabil-bin-arjuna-68224726b">
      <img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" />
    </a>
    <a href="mailto:mohdnabil805@gmail.com">
      <img src="https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" />
    </a>
    <a href="https://github.com/nabvbl/kestrel">
      <img src="https://img.shields.io/badge/Featured-Kestrel_x64-06B6D4?style=for-the-badge&logo=rust&logoColor=white" alt="Kestrel" />
    </a>
    <a href="https://github.com/nabvbl/snapnotes">
      <img src="https://img.shields.io/badge/Chrome_Web_Store-SnapNotes-4285F4?style=for-the-badge&logo=googlechrome&logoColor=white" alt="SnapNotes" />
    </a>
  </p>
</div>

---

### 👋 About Me

- 🎓 **Diploma in Computer Science (Cyber Security)** @ UNIMY — **Dean's List, CGPA 3.49**
- 🔐 **Vice President**, UNIMY Cybersecurity Club &nbsp;|&nbsp; **SRC Representative**
- 🛠️ Building practical security, forensics, and developer tools — from low-level **Win32 memory analyzers** to **zero-telemetry browser extensions**
- 🧠 Core interests: **Digital Forensics, Reverse Engineering, Cryptography, and Vulnerability Assessment**

---

### 🚀 Featured Projects

#### 🦅 [Kestrel](https://github.com/nabvbl/kestrel) — `Rust` · `Tauri v2` · `Win32 API` · `React 19` · `TypeScript`
> High-throughput 64-bit Windows process memory scanner, live structure dissector, and ASLR pointer analysis workstation.

<details>
<summary><strong>▶ Technical Highlights &amp; Architecture</strong></summary>

- **Parallel Multi-Core Scanner:** Uses `rayon` chunked reads across `MEM_COMMIT` regions supporting `All Types`, `Int32`, `Int64`, `Float`, and `Double` with `get_scan_page` pagination.
- **ASLR Pointer Scanner & Resolver:** Reverse-BFS pointer map scanner resolving `"module.exe"+base_offset -> [offsets...]` chains across process restarts, plus a dynamic 25ms background freeze loop.
- **Native Win32 Integration:** `SeDebugPrivilege` elevation, `EnumWindows` application discovery, cached `ExtractIconExW` `.exe` icons, Live Hex Dump viewer, and `.kestrel` JSON workspace profiles.

</details>

---

#### ⚡ [SnapNotes](https://github.com/nabvbl/snapnotes) — `Chrome Extension` · `JavaScript` · `Offline OCR`
> Privacy-first Chrome extension for screenshot OCR, translation, and study notes. **Published on the Chrome Web Store** — 100% offline with zero data collection.

<details>
<summary><strong>▶ Highlights</strong></summary>

- Captures screen regions directly inside the browser and extracts text locally without sending user data to external servers.
- Built for fast student workflows: capture, OCR, translate, and organize notes in one lightweight extension.

</details>

---

#### 🕵️ [Skyra — Bug Bounty Recon Tool](https://github.com/nabvbl/skyra) — `Bash` · `Linux` · `subfinder` · `httpx` · `nuclei`
> Automated subdomain enumeration and vulnerability scanning pipeline tested against real HackerOne scope targets.

<details>
<summary><strong>▶ Pipeline</strong></summary>

- Chains `subfinder` → `httpx` → `nuclei` into a repeatable, modular recon workflow for rapid attack-surface mapping.

</details>

---

#### 🔑 [pwguard](https://github.com/nabvbl/pwguard) — `Python` · `Security` · `HIBP k-Anonymity`
> Password audit utility that checks credentials safely using the Have I Been Pwned k-anonymity API without ever transmitting plaintext passwords.

---

### 📦 More Projects

| Project | Stack | Summary |
| :--- | :--- | :--- |
| 🔐 [Visual Cryptography](https://github.com/nabvbl/visual-cryptography-python) | `Python` `Pillow` `NumPy` `Tkinter` | Image encryption and decryption using visual cryptography shares. |
| 📊 [Boss Tracker](https://github.com/nabvbl/bosstracker) | `Flask` `SQLite` | Trading performance dashboard with auto MT5 balance import, equity curve, and win-rate analytics. |
| 📧 [Mailbox](https://github.com/nabvbl/mailbox) | `Flask` `IMAP` | Multi-account email & OTP hub with automatic OTP extraction and credential store. |

---

### 🛠️ Tech Stack

<table>
  <tr>
    <td align="center" width="33%">
      <strong>Systems &amp; Security</strong><br /><br />
      <img src="https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white" />
      <img src="https://img.shields.io/badge/Tauri_v2-24C8D8?style=flat-square&logo=tauri&logoColor=black" />
      <img src="https://img.shields.io/badge/Win32_API-0078D6?style=flat-square&logo=windows&logoColor=white" />
      <img src="https://img.shields.io/badge/Bash-4EAA25?style=flat-square&logo=gnu-bash&logoColor=white" />
      <img src="https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black" />
    </td>
    <td align="center" width="33%">
      <strong>Web &amp; Extensions</strong><br /><br />
      <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white" />
      <img src="https://img.shields.io/badge/React_19-61DAFB?style=flat-square&logo=react&logoColor=black" />
      <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black" />
      <img src="https://img.shields.io/badge/Chrome_Ext-4285F4?style=flat-square&logo=googlechrome&logoColor=white" />
    </td>
    <td align="center" width="33%">
      <strong>Backend &amp; Data</strong><br /><br />
      <img src="https://img.shields.io/badge/Python-3670A0?style=flat-square&logo=python&logoColor=white" />
      <img src="https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white" />
      <img src="https://img.shields.io/badge/SQL-CC2927?style=flat-square&logo=microsoft-sql-server&logoColor=white" />
      <img src="https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white" />
    </td>
  </tr>
</table>

---

### 📈 GitHub Activity & Telemetry

<div align="center">
  <img height="170" src="https://github-readme-stats.vercel.app/api?username=nabvbl&show_icons=true&theme=tokyonight&bg_color=0D1117&border_color=1E2530&title_color=06B6D4&icon_color=38BDF8&text_color=E6EDF3&hide_border=false" alt="GitHub Stats" />
  <img height="170" src="https://github-readme-stats.vercel.app/api/top-langs/?username=nabvbl&layout=compact&theme=tokyonight&bg_color=0D1117&border_color=1E2530&title_color=06B6D4&text_color=E6EDF3&hide_border=false" alt="Top Languages" />
  <br />
  <img src="https://streak-stats.demolab.com?user=nabvbl&theme=tokyonight&background=0D1117&border=1E2530&ring=06B6D4&fire=38BDF8&currStreakLabel=06B6D4&sideLabels=E6EDF3&currStreakNum=E6EDF3&dates=8B949E" alt="GitHub Streak" />
</div>

---

### 📚 Certifications

<details open>
<summary><strong>▶ 6 Verified Security &amp; Computing Certifications</strong></summary>

| Certification | Issuer | Date |
| :--- | :--- | :--- |
| 🛡️ **Microsoft SC-900** — Security, Compliance &amp; Identity Fundamentals | Microsoft | May 2025 |
| 🔍 **Ethical Hacking Fundamentals** | LearnKartS | May 2025 |
| 🔐 **Introduction to Cryptography** | University of Leeds | May 2025 |
| 🗄️ **Introduction to Databases** | Meta | Dec 2024 |
| 🌐 **IoT Devices (with Honors)** | University of Illinois | Jul 2024 |
| 🧠 **Security Governance &amp; Compliance** | UC Irvine | Jan 2024 |

</details>

---

<div align="center">
  <sub>Built with focus in Cyber Security &amp; Systems Engineering · <a href="mailto:mohdnabil805@gmail.com">mohdnabil805@gmail.com</a></sub>
</div>
