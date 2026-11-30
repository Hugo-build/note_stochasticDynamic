# Stochastic Dynamics — Course Notes

![](/asset/rig_in_ocean_simple.png)

Lecture notes, worked examples and assignments for a course on stochastic dynamics of offshore and floating structures (Fall 2026). The notes were written in [Obsidian](https://obsidian.md) but render directly on GitHub, equations included.

The course covers:

- equations of motion for single- and multi-DoF linear systems, vibration and resonance
- the finite element method for truss, beam and frame structures
- random variables, transformation of variables and statistical inference
- stochastic processes, spectral density and ocean-wave modelling
- short- and long-term extreme statistics, Monte Carlo simulation and regression

## Interactive animation

[`public/semi_rig_animation.html`](public/semi_rig_animation.html) is a self-contained animation of a semi-submersible rig in heave, with play/pause, frame stepping and a frame slider.

GitHub shows `.html` files as source code rather than rendering them, so open it one of these ways:

- **In the browser:** <https://hugo-build.github.io/note_stochasticDynamic/public/semi_rig_animation.html> (served by GitHub Pages)
- **Locally:** clone the repository and open the file in any browser:

  ```bash
  open public/semi_rig_animation.html
  ```

The file is about 8.5 MB because every frame is embedded as an image, so it may take a few seconds to load.

## Contents

| # | Topic | Notes |
|---|-------|-------|
| 00 | Fundamentals | [Intro](00_Fundementals/Intro.md) · [Motivation](00_Fundementals/Motivation.md) · [Linear Algebra](00_Fundementals/Linear%20Algebra.md) |
| 01 | Modelling floating systems | [Static and dynamic analysis](01_modeling%20floating%20system/Introduction%20to%20Static%20and%20Dynamic%20Analysis.md) · [Static analysis](01_modeling%20floating%20system/Static%20analysis.md) · [Single-DoF](01_modeling%20floating%20system/Modeling%20single-DoF%20Linear%20System.md) · [Multi-DoF](01_modeling%20floating%20system/Modeling%20multi-DoF%20Linear%20System.md) |
| 02 | Finite element method | [Fundamentals](02_FE%20method%20for%20deformed%20structures/Fundamentals%20for%20finite%20element%20method.md) · [General FEM](02_FE%20method%20for%20deformed%20structures/Finite%20Element%20Method%20General.md) |
| 03 | Random variables and probability | [Random variables](03_Random%20variables%20and%20probability/Random%20Variables.md) · [Probability functions](03_Random%20variables%20and%20probability/Probability%20Functions.md) |
| 04 | Transformation of variables | [Transform of variables](04_Transformation%20of%20variable/Transform%20of%20variables.md) |
| 05 | Statistical inference | [Statistical inference](05_Statistical%20inference/Statistical%20Inference.md) |
| 06 | Covariance and correlation | [Covariance and correlation coefficient](06_Covariance%20and%20correlation/Covariance%20and%20Correlation%20Coefficient.md) |
| 07 | Stochastic processes | [Stochastic process](07_Stochastic%20process/Stochastic%20Process.md) · [Math note](07_Stochastic%20process/math%20Note.md) · [Code note](07_Stochastic%20process/code%20note.md) |
| 08 | Spectral density | [Spectral density](08_Spectrual%20density/Spectral%20Density.md) |
| 09 | Ocean waves and wave-induced responses | [Modelling of ocean waves](09_Ocean%20waves%20and%20wave%20induced%20responses/Modeling%20of%20Ocean%20Waves.md) · [Response spectrum](09_Ocean%20waves%20and%20wave%20induced%20responses/Wave%20induced%20response%20spectrum.md) |
| 10 | Short- and long-term statistics | [Short-term](10_short%20term%20and%20long%20term%20statisitcs/Short-term%20Statistics.md) · [Long-term](10_short%20term%20and%20long%20term%20statisitcs/Long-term%20Analysis.md) · [Return period](10_short%20term%20and%20long%20term%20statisitcs/Return%20Period.md) · [Environmental contours](10_short%20term%20and%20long%20term%20statisitcs/Environmental%20Contour%20Method.md) |
| 11 | Monte Carlo simulation | [Monte Carlo simulations](11_Monte%20Carlo%20simulations/Monte%20Carlo%20Simulations.md) |
| 12 | Regression | [Linear regression](12_modeling%20with%20data%20regression/Linear%20Regression.md) · [Bayesian regression](12_modeling%20with%20data%20regression/Regression%20and%20Bayesian%20Regression.md) |

Also in the repository:

- [`Examples/`](Examples) — worked exam-style questions
- [`Assignments/`](Assignments) — assignments and solutions
- [Course summary](Course%20Summary%20585-%202026%20FALL.md) — checklist of what to know for each topic

## Reading the notes in Obsidian

Open the repository folder as a vault in Obsidian. The `.obsidian/` folder holds the vault settings and plugins; per-device workspace files are git-ignored.
