# Geometria dal piano allo spazio

**From plane to solid geometry · A 24-hour course for students preparing for mathematical olympiads**

I designed this course around problems that students can approach with a ruler, a physical model or a short program. In one lesson they predict the image formed by a square aperture. In another they find the volume-to-area ratio of a 120-sided die without calculating its volume.

I prepared the full course in Italian for twelve two-hour sessions. I have yet to teach the first edition.

**English** · [Syllabus](SYLLABUS.md) · [Worked examples and instructor notes](LESSONS.md)

**Italiano** · [Guida ai materiali](GUIDA.md) · [Dispense per gli studenti](Dispense_Geometria_dal_piano_allo_spazio.pdf) · [Quaderno del docente](Quaderno_del_docente.pdf)

## Course materials

| Resource | Contents |
|---|---|
| [Student text](Dispense_Geometria_dal_piano_allo_spazio.pdf) | 436 pages with independent study plans, exercises at three levels, competition problems and solutions |
| [Instructor's guide](Guida_per_il_docente.pdf) and [lesson plans](Quaderno_del_docente.pdf) | Experiments, historical context, discussion questions, suggested timings and slide numbers |
| [PowerPoint presentations](slide/) | Three modules with speaker notes on all 722 slides. Download the files to read the notes. |
| [Quiz workbooks](quiz/) | Opening and exit quizzes for each session, including answer keys. The [combined workbook](quiz/tutti_i_quiz.xlsx) contains 72 questions. |
| [Python exercises](computer/) | Numerical experiments in geometry, optics and mechanics |
| [Original notes](note_originali/) | Handwritten derivations and the [2019 essay](note_originali/Alea_elucidata_est.pdf) on the geometry of dice |

## Geometrical optics · Projection through a square aperture

A square opening casts a nearly circular patch of sunlight on a distant screen. At what distance does the shape begin to change?

![Simulated projection through a 5 mm square aperture at four screen distances](projection.png)

*Simulated irradiance for a 5 mm square aperture. Each panel is normalized to its own peak. The axes show physical distances on the screen in millimetres.*

The first task is to sketch the image before seeing the calculation. One group models a point source. Another represents the Sun as a collection of point sources. Each point projects a translated copy of the square. Superposing the copies gives the convolution of the aperture with the projected solar disk.

For a solar angular diameter of 0.533° (0.00930 radians), the disk spans about 9.3 mm per metre of propagation. Its diameter matches the aperture width at **0.54 m**. This gives a scale for the transition. The [simulation](computer/03b_foro.py) assumes a uniformly bright disk and neglects diffraction.

**Measurement exercise.** Estimate the source's angular diameter from the slope of image width against screen distance. Compare two edge thresholds. Does the inferred diameter change? The [instructor notes](LESSONS.md) give the model, a laboratory analogue and a check for systematic error.

## Solid geometry · The 120-sided die

![A truncated icosidodecahedron and its polar dual in the same orientation](duality.png)

*The 120 vertices of the truncated icosidodecahedron correspond to the 120 faces of its polar dual.*

The teams begin by listing the lengths and areas they expect to need. The key observation is that every face is tangent to the same sphere. Joining its center to the faces partitions the solid into pyramids of equal height. The ratio of volume to surface area is therefore one third of the inradius.

The [geometric derivation](LESSONS.md#polar-duality) and the [convex hull calculation](computer/07_d120.py) both give **1.245549 length units** when the original solid has unit edge length. The scale of the dual is fixed by the sphere tangent to the edges of the original solid.

## Course structure

| Sessions | Geometry | Physical and historical examples |
|---|---|---|
| 1–4 | Reflections, circles, similarity and centers of mass | Optical projection and Feynman's construction of planetary orbits |
| 5–8 | Polyhedra, duality and sphere packing | Dice, structural models and Kepler's packing problem |
| 9–12 | Conics and projective geometry | Mirrors, perspective, sundials and wave propagation |

## Origins of the course

The course grew out of my 2019 essay *Alea elucidata est. La geometria recondita dei dadi da gioco*, which placed second in the Science and Technology category of Rete delle Idee, a competition within the RIASISSU network.

## Reproduction

Run from the repository root in a Python environment with NumPy, SciPy and Matplotlib.

```bash
python3 figures.py
```

The script generates both figures and checks the numerical result against the geometric expression.

## Authorship and teaching materials

I developed the course from my own work on synthetic geometry. I used Claude Code in preparing the teaching materials and ChatGPT to review the course, adapt selected lessons into English and prepare the figures and documentation for GitHub. I am responsible for the content.

## About me

**Michelangelo Dondi** · PhD candidate in experimental AMO physics at the University of Bologna in the group of Professors Francesco Minardi and Marco Prevedelli. Incoming research fellow in Professor Nicola Poli’s group at the University of Florence.

I study how light can be used to control, cool and probe atoms. My experiments and numerical models examine how spatial variations in light intensity affect atomic manipulation and precision spectroscopy.

Francesco Minardi coordinated the [CRYST³ consortium](https://www.unibo.it/en/research/projects-and-initiatives/research-projects-horizon-2020/586/687/8544), which co-funded my PhD. My fellowship in Florence will be funded from [TICTOCGRAV](https://cordis.europa.eu/project/id/772126), an ERC Consolidator Grant led by Nicola Poli as principal investigator.

## Research

[Cold atoms in a hollow-core fiber](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling) · [Rubidium spectroscopy](https://github.com/MichelangeloDondi/Rb-5S-6S-analysis) · [Twinfit](https://github.com/MichelangeloDondi/twinfit)
