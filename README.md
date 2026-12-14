<p align="center">
  <img src="assets/header-v2.svg" alt="Nico Sánchez Álvarez. Computer Engineering, Universidad de Córdoba, 3rd year, Computing track. Learning deep learning. Open to internships." width="100%">
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/nicosanchezalvarez/"><code>linkedin</code></a> &nbsp;·&nbsp;
  <a href="mailto:nicksanchezalvarez@gmail.com"><code>nicksanchezalvarez@gmail.com</code></a> &nbsp;·&nbsp;
  <code>córdoba, es</code> &nbsp;·&nbsp;
  <code>open to internships</code>
</p>

```
NICO(1)                     General Commands Manual                    NICO(1)

NAME
     nico – computer engineering student who would rather be training models

SYNOPSIS
     nico [--vision] [--signals] [--metaheuristics] [--learn deep]

DESCRIPTION
     Third year of Computer Engineering at the Universidad de Córdoba,
     Computing track.

     I like problems where a messy signal turns into something you can
     measure: a phone video into a point cloud, a drum loop into its tempo
     and key, a black-box classifier into a formula you can actually read.

     Deep learning is where I'm heading. I'm learning it from the maths up,
     so this page will change as I go.

     I've also built websites for real clients, and I keep my own projects
     tested, documented and running in CI.

OPTIONS
     --hexagonal   Ports and adapters, contract tests, in-memory fakes.
     --agents      Coding agents work as a team inside a process I wrote:
                   spec, tickets, TDD, review. I read every diff.

BUGS
     No neural network worth showing yet. Fix in progress.

SEE ALSO
     recon3d(1), cratedig(1), opencv(3), deap(3)

UCO                             December 2026                          NICO(1)
```

<img src="assets/sec-work.svg" alt="Work" width="100%">

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/dextbrawl/recon3d"><img src="https://raw.githubusercontent.com/dextbrawl/recon3d/main/docs/media/hero.gif" alt="Point clouds of a cereal box, shoes and a book, reconstructed by recon3d" width="100%"></a>
      <h3><a href="https://github.com/dextbrawl/recon3d">recon3d</a></h3>
      Give it a phone video of an object and you get back a 3D point cloud. It uses classical Structure from Motion with no neural networks: SIFT, MAGSAC++, incremental PnP and bundle adjustment.
      <br><br>
      I checked it against ARKit ground truth on Google's Objectron dataset. On most sequences the cameras land within 0.2–0.8 cm, and the README shows the sequences where it fails too.
      <br><br>
      <code>python</code> <code>opencv</code> <code>scipy</code> <code>~250 tests</code> <code>18 ADRs</code>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/dextbrawl/cratedig"><img src="https://raw.githubusercontent.com/dextbrawl/cratedig/main/demo/demo.gif" alt="cratedig detecting 104 BPM and Am in a terminal" width="100%"></a>
      <h3><a href="https://github.com/dextbrawl/cratedig">cratedig</a></h3>
      I produce music, and I got tired of guessing the tempo of samples. cratedig takes audio from a URL, a playlist or a folder, detects BPM and key with plain DSP, and renames each file so it's ready for Ableton.
      <br><br>
      It installs with one command on macOS, Linux and Windows, and the README is in English and Spanish.
      <br><br>
      <code>python</code> <code>dsp</code> <code>uv</code> <code>~120 tests</code> <code>gpl-3.0</code>
    </td>
  </tr>
</table>

**[loren-peluqueria](https://loren-peluqueria.vercel.app)** &nbsp; <code>client</code> <code>react</code> <code>tanstack start</code> <code>tailwind</code> <code>vercel</code><br>
A website commissioned by a hair salon, with services, opening hours, a map and booking over WhatsApp. It's live.

**buzzwords** &nbsp; <code>private</code> <code>astro</code> <code>typescript</code> <code>hexagonal</code><br>
A tongue-in-cheek bilingual dictionary of tech jargon. The domain lives in `core`, the adapters implement its ports, and one shared contract suite runs against both the in-memory fakes and the real adapters. The MVP is done.

**vision-in-c++** &nbsp; <code>coursework</code> <code>c++</code> <code>opencv</code><br>
Computer Vision lab work: chroma key, histogram equalisation, unsharp masking, edge detectors, camera calibration with pose estimation for augmented reality, and background blur driven by optical flow. Each one comes with a written report.

**shelter-app** &nbsp; <code>team of 4</code> <code>java</code> <code>spring boot</code> <code>mysql</code><br>
Management software for an animal shelter, covering adoptions, clinical records and school visits, plus a scheduler that assigns monitors to visits. Roles are enforced on the server, passwords are hashed with BCrypt, and there's a REST API backed by a 14-table schema.

**algorithms** &nbsp; <code>c++</code><br>
Coursework that measures the complexity of sorting algorithms and fits curves to the timings, plus divide and conquer, backtracking (the knight's tour), and greedy and dynamic-programming solutions to the change-making and knapsack problems.

**[katapython-2026](https://github.com/dextbrawl/KataPython2026)** &nbsp; <code>python</code> <code>pytest</code> <code>teaching</code><br>
A coding kata I designed for the [Aula de Software Libre](https://github.com/aulasoftwarelibre). You make a test suite pass phase by phase so Tux can survive Antarctica, then write an algorithm that plays the game for you.

<img src="assets/sec-ml.svg" alt="Machine learning" width="100%">

Metaheuristics is the course where optimisation and machine learning first came together for me. All three projects below were done in a team of five ([repo](https://github.com/dextbrawl/Metaheuristicas)).

**Reading a black box.** We were handed two pickled classifiers and nothing else. We located points on their decision boundary by bisection, then used genetic programming (DEAP) to evolve a closed-form formula that traces it. This is model A after 1000 generations:

<img src="assets/boundary.svg" alt="ASCII plot of the decision boundary evolved by genetic programming for black-box model A, with its formula" width="100%">

**Tuning a random forest with a genetic algorithm.** We searched the random forest's hyperparameters on the wine-quality dataset using tournament selection, n-point and uniform crossover, and crowding replacement. We then compared that against grid search and random search with Friedman and Holm tests.

**Segmenting time series.** The task was to place *k* breakpoints so that a piecewise fit has the lowest MSE. We tried parallel random search, hill climbing and simulated annealing with four cooling schedules.

**Next: deep learning.** I'm starting from the maths. Repos will show up here as I go.

<img src="assets/sec-stack.svg" alt="Stack" width="100%">

```
~/stack
├── lang/      python  c++  java  typescript  javascript  sql  bash
├── vision/    opencv  numpy  scipy
├── ml/        scikit-learn  deap  pandas       (learning: deep learning)
├── web/       spring boot  react  tanstack  astro  tailwind  thymeleaf
├── data/      mysql  sqlite
├── test/      pytest  vitest  playwright
├── build/     uv  pnpm  cmake  maven  github actions  vercel
└── agents/    claude code, subagents, skills, evals

8 directories, 0 regrets
```

<img src="assets/sec-contact.svg" alt="Contact" width="100%">

I'm looking for internships, research grants, or just a hard problem with real data behind it.

<a href="https://www.linkedin.com/in/nicosanchezalvarez/"><code>linkedin.com/in/nicosanchezalvarez</code></a> &nbsp;·&nbsp; <a href="mailto:nicksanchezalvarez@gmail.com"><code>nicksanchezalvarez@gmail.com</code></a>

```
nico@uco:~$ logout

[Process completed]
```
