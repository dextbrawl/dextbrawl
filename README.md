<p align="center">
  <img src="assets/header.svg" alt="Nicolás Sánchez Álvarez — Computer Engineering student · computer vision, signal processing and well-tested tools" width="100%">
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/nicosanchezalvarez/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="mailto:nicksanchezalvarez@gmail.com"><img src="https://img.shields.io/badge/Email-1f2335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"></a>
  <img src="https://img.shields.io/badge/C%C3%B3rdoba%2C%20Spain-24283b?style=for-the-badge&logo=googlemaps&logoColor=white" alt="Córdoba, Spain">
  <img src="https://img.shields.io/badge/Open%20to%20internships-2ea043?style=for-the-badge" alt="Open to internships">
</p>

---

## 👋 About me

I'm a third-year **Computer Engineering** student at the **Universidad de Córdoba**, in the **Computing** track. I'm drawn to problems where maths meets messy real-world data, such as recovering 3D geometry from a phone video or pulling the tempo and key out of an audio file. I also build full-stack products, including a website for a real client.

I like my projects to be **finished, measured and explained**: a CI pipeline, a real test suite, Architecture Decision Records for every non-obvious choice, and a README that a stranger can follow on the first try.

- 👁️ **Into:** computer vision, multiple-view geometry, digital signal processing, algorithms and optimisation
- 🏛️ **Design:** hexagonal architecture, DDD vocabulary, TDD and contract tests
- 🤖 **Agentic engineering:** I run AI agents as a team under my own process, not as an autopilot ([more below](#-agentic-engineering))
- 🎛️ **Off the keyboard:** music production, which is how a side project turned into [cratedig](https://github.com/dextbrawl/cratedig)

## 🚀 Featured work

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🧊 <a href="https://github.com/dextbrawl/recon3d">recon3d</a></h3>
      Monocular 3D reconstruction of objects from video using classical <b>Structure from Motion</b>, no neural networks: calibration, SIFT matching, MAGSAC++, incremental PnP registration, global bundle adjustment and point-cloud export.
      <br><br>
      Evaluated against <b>ARKit ground truth</b> on Google's Objectron dataset: camera positions within <b>0.2–0.8 cm</b> and mean rotation error of <b>0.5°–1.2°</b> on most sequences, with failures reported too.
      <br><br>
      <b>~250 tests</b> · <b>18 ADRs</b> · <b>CI</b>
      <br><br>
      <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white">
      <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white">
      <img src="https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white">
      <img src="https://img.shields.io/badge/SciPy-8CAAE6?style=flat-square&logo=scipy&logoColor=white">
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/dextbrawl/recon3d"><img src="https://raw.githubusercontent.com/dextbrawl/recon3d/main/docs/media/hero.gif" alt="Point clouds reconstructed by recon3d from phone videos" width="100%"></a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/dextbrawl/cratedig"><img src="https://raw.githubusercontent.com/dextbrawl/cratedig/main/demo/demo.gif" alt="cratedig terminal demo detecting BPM and key" width="100%"></a>
    </td>
    <td width="50%" valign="top">
      <h3>🎛️ <a href="https://github.com/dextbrawl/cratedig">cratedig</a></h3>
      A command-line tool for music producers: it grabs audio from a URL, a playlist or your own sample folders, detects <b>BPM and musical key</b> with pure DSP (no AI), and renames each file so it's ready to drop into Ableton.
      <br><br>
      Installable with a single command on macOS, Linux and Windows, documented in English and Spanish.
      <br><br>
      <b>~120 tests</b> · <b>CI</b> · <b>GPL-3.0</b>
      <br><br>
      <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white">
      <img src="https://img.shields.io/badge/uv-DE5FE9?style=flat-square&logo=uv&logoColor=white">
      <img src="https://img.shields.io/badge/Ruff-D7FF64?style=flat-square&logo=ruff&logoColor=black">
      <img src="https://img.shields.io/badge/FFmpeg-007808?style=flat-square&logo=ffmpeg&logoColor=white">
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>💈 <a href="https://loren-peluqueria.vercel.app">Loren Peluquería</a> · client project</h3>
      Website commissioned by a <b>real client</b>, a local hair salon: services, opening hours, map and appointment booking through WhatsApp. Delivered and deployed on Vercel.
      <br><br>
      <img src="https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB">
      <img src="https://img.shields.io/badge/TanStack%20Start-FF4154?style=flat-square&logo=reactquery&logoColor=white">
      <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white">
      <img src="https://img.shields.io/badge/Tailwind-06B6D4?style=flat-square&logo=tailwindcss&logoColor=white">
      <img src="https://img.shields.io/badge/Vercel-000000?style=flat-square&logo=vercel&logoColor=white">
      <br><sub>🌐 <a href="https://loren-peluqueria.vercel.app">Live site →</a></sub>
    </td>
    <td width="50%" valign="top">
      <h3>📖 Buzzwords</h3>
      A bilingual (ES/EN), humorous web dictionary of tech jargon, with terms you can expand in place inside a definition. It is a pnpm monorepo built on a deliberate <b>hexagonal architecture</b>: the domain and use cases in <code>core</code>, ports implemented by <code>adapters</code>, and a shared <b>contract-test suite</b> run against both the in-memory fakes and the real adapters. It has a curation CLI and Playwright e2e tests.
      <br><br>
      <img src="https://img.shields.io/badge/Astro-BC52EE?style=flat-square&logo=astro&logoColor=white">
      <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white">
      <img src="https://img.shields.io/badge/Vitest-6E9F18?style=flat-square&logo=vitest&logoColor=white">
      <img src="https://img.shields.io/badge/Playwright-2EAD33?style=flat-square&logo=playwright&logoColor=white">
      <br><sub>🔒 Private repo · MVP done, public launch in progress</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>👁️ Computer vision in C++</h3>
      A series of OpenCV programs written for my Computer Vision course: chroma-key compositing, histogram equalisation and colour balance, unsharp-mask enhancement, edge detectors, <b>camera calibration with pose estimation for augmented reality</b>, and background blur driven by <b>optical flow</b>. Each one comes with a written technical report.
      <br><br>
      <img src="https://img.shields.io/badge/C%2B%2B-00599C?style=flat-square&logo=cplusplus&logoColor=white">
      <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white">
      <img src="https://img.shields.io/badge/CMake-064F8C?style=flat-square&logo=cmake&logoColor=white">
      <br><sub>🔒 Coursework, private</sub>
    </td>
    <td width="50%" valign="top">
      <h3>🐾 Animal shelter management</h3>
      A team web app (4 people) for an animal shelter: workers, enclosures, clinical records, adoptions and school visits, with an automatic visit scheduler. It has <b>role-based access</b> (admin, monitor, vet) enforced on the server, BCrypt passwords, a REST API with a Java client, and a relational schema of 14 tables in MySQL.
      <br><br>
      <img src="https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white">
      <img src="https://img.shields.io/badge/Spring%20Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white">
      <img src="https://img.shields.io/badge/Spring%20Security-6DB33F?style=flat-square&logo=springsecurity&logoColor=white">
      <img src="https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white">
      <img src="https://img.shields.io/badge/Thymeleaf-005F0F?style=flat-square&logo=thymeleaf&logoColor=white">
      <br><sub>🔒 Coursework (Web Programming), private</sub>
    </td>
  </tr>
</table>

## 🤖 Agentic engineering

I build with AI agents through a process I designed and keep under version control, so the agents stay inside it:

- **Orchestrator + subagents:** the main session plans and decides, a fast model researches and a mid-size model implements, with independent tasks dispatched in parallel. Each handoff is self-contained and comes with a definition of done.
- **Spec-driven flow:** grilling → spec → tickets → implementation with TDD → code review. Decisions go into ADRs and the vocabulary into a domain glossary.
- **Verification first:** nothing counts as done until I've read the diff and the tests pass. I also keep evaluation cases to check how the agents behave.

<img src="https://img.shields.io/badge/Claude%20Code-D97757?style=flat-square&logo=claude&logoColor=white"> <img src="https://img.shields.io/badge/Subagents-1f2335?style=flat-square"> <img src="https://img.shields.io/badge/Skills-1f2335?style=flat-square"> <img src="https://img.shields.io/badge/Evals-1f2335?style=flat-square">

## 🧩 More projects

- 🐧 **[KataPython 2026](https://github.com/dextbrawl/KataPython2026)**: I designed and wrote this test-driven Python kata for the [Aula de Software Libre](https://github.com/aulasoftwarelibre) at UCO. You help Tux explore Antarctica by making the `pytest` suite pass phase by phase, then write algorithms that solve the game on their own.
- 🧮 **Algorithms (C++)**: empirical complexity analysis of sorting algorithms with curve fitting in gnuplot, divide and conquer (merge sort), backtracking (knight's tour), and greedy and dynamic-programming solutions to the change-making and knapsack problems.
- 🧬 **[Metaheuristics](https://github.com/dextbrawl/Metaheuristicas)**: lab work on optimisation algorithms in Python.
- 🏠 **PisoFranco**: a team-built Flutter app for students who share a flat, backed by a relational data model.

## 🧰 Toolbox

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/C%2B%2B-00599C?style=for-the-badge&logo=cplusplus&logoColor=white">
  <img src="https://img.shields.io/badge/Java-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white">
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white">
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black">
  <img src="https://img.shields.io/badge/SQL-003B57?style=for-the-badge&logo=mysql&logoColor=white">
  <img src="https://img.shields.io/badge/Bash-121011?style=for-the-badge&logo=gnubash&logoColor=white">
  <br>
  <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white">
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white">
  <img src="https://img.shields.io/badge/SciPy-8CAAE6?style=for-the-badge&logo=scipy&logoColor=white">
  <img src="https://img.shields.io/badge/Spring%20Boot-6DB33F?style=for-the-badge&logo=springboot&logoColor=white">
  <img src="https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB">
  <img src="https://img.shields.io/badge/Astro-BC52EE?style=for-the-badge&logo=astro&logoColor=white">
  <img src="https://img.shields.io/badge/Tailwind-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white">
  <br>
  <img src="https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white">
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white">
  <img src="https://img.shields.io/badge/pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white">
  <img src="https://img.shields.io/badge/Vitest-6E9F18?style=for-the-badge&logo=vitest&logoColor=white">
  <img src="https://img.shields.io/badge/Playwright-2EAD33?style=for-the-badge&logo=playwright&logoColor=white">
  <img src="https://img.shields.io/badge/CMake-064F8C?style=for-the-badge&logo=cmake&logoColor=white">
  <br>
  <img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white">
  <img src="https://img.shields.io/badge/GitHub%20Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white">
  <img src="https://img.shields.io/badge/uv-DE5FE9?style=for-the-badge&logo=uv&logoColor=white">
  <img src="https://img.shields.io/badge/pnpm-F69220?style=for-the-badge&logo=pnpm&logoColor=white">
  <img src="https://img.shields.io/badge/Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white">
  <img src="https://img.shields.io/badge/Claude%20Code-D97757?style=for-the-badge&logo=claude&logoColor=white">
</p>

<p align="center"><sub>Made in Córdoba · reconstructing the world one keyframe at a time.</sub></p>
