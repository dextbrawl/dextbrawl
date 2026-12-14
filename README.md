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

I'm a third-year **Computer Engineering** student at the **Universidad de Córdoba**, in the **Computing** track. I'm drawn to problems where maths meets messy real-world data: recovering 3D geometry from a phone video, or pulling the tempo and key out of an audio file.

I like my projects to be **finished, measured and explained**: a CI pipeline, a real test suite, Architecture Decision Records for every non-obvious choice, and a README that a stranger can follow on the first try.

- 👁️ **Into:** computer vision, multiple-view geometry, digital signal processing and optimisation
- 🧪 **How I work:** spec → issues → small commits → tests in CI → decisions written down in ADRs
- 🤖 **With AI:** I use agents like Claude Code as teammates, while keeping the design and the review in my hands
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
      <h3>📖 Buzzwords</h3>
      A bilingual (ES/EN), humorous web dictionary of tech jargon. Each term gets a plain-language definition, a "real life" take and sources, and terms inside a definition can be expanded in place. MVP complete, driven by a domain glossary and ADRs.
      <br><br>
      <img src="https://img.shields.io/badge/Astro-BC52EE?style=flat-square&logo=astro&logoColor=white">
      <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white">
      <br><sub>🔒 Private repo · public launch in progress</sub>
    </td>
    <td width="50%" valign="top">
      <h3>💈 <a href="https://loren-peluqueria.vercel.app">Loren Peluquería</a></h3>
      Website for a local hair salon, designed, built and deployed end to end.
      <br><br>
      <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white">
      <img src="https://img.shields.io/badge/Vercel-000000?style=flat-square&logo=vercel&logoColor=white">
      <br><sub>🌐 <a href="https://loren-peluqueria.vercel.app">Live site →</a></sub>
    </td>
  </tr>
</table>

## 🎓 Community & coursework

- 🐧 **[KataPython 2026](https://github.com/dextbrawl/KataPython2026)**: a test-driven Python kata for the [Aula de Software Libre](https://github.com/aulasoftwarelibre) at UCO, where you help Tux explore Antarctica by making the `pytest` suite pass, phase by phase.
- 🧬 **[Metaheuristics](https://github.com/dextbrawl/Metaheuristicas)**: lab work on optimisation algorithms in Python.
- 📚 University work in algorithm design (C++), computer vision (C++), and team software projects in Java.

## 🧰 Toolbox

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/C%2B%2B-00599C?style=for-the-badge&logo=cplusplus&logoColor=white">
  <img src="https://img.shields.io/badge/Java-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white">
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white">
  <img src="https://img.shields.io/badge/Bash-121011?style=for-the-badge&logo=gnubash&logoColor=white">
  <br>
  <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white">
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white">
  <img src="https://img.shields.io/badge/SciPy-8CAAE6?style=for-the-badge&logo=scipy&logoColor=white">
  <img src="https://img.shields.io/badge/pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white">
  <img src="https://img.shields.io/badge/Astro-BC52EE?style=for-the-badge&logo=astro&logoColor=white">
  <br>
  <img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white">
  <img src="https://img.shields.io/badge/GitHub%20Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white">
  <img src="https://img.shields.io/badge/uv-DE5FE9?style=for-the-badge&logo=uv&logoColor=white">
  <img src="https://img.shields.io/badge/Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white">
  <img src="https://img.shields.io/badge/Claude%20Code-D97757?style=for-the-badge&logo=claude&logoColor=white">
</p>

<p align="center"><sub>Made in Córdoba · reconstructing the world one keyframe at a time.</sub></p>
