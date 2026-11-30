# Manim Math

**Manim Math is a simple Codex skill that uses Manim and LaTeX to turn a math problem or proof into a short animation.** Give `$manim-math` a problem or theorem. It shows why each key step is useful, then animates the corresponding equations and deductions.

- **Manim** draws the diagrams, animates the steps, and renders the video.
- **LaTeX** typesets the formulas that appear in the animation.
- **The Codex skill** guides the workflow from checking the proof and planning the visuals to rendering and delivering the animation.

The default deliverables are an English-language MP4 with quiet piano music, a runnable Python scene, and a written proof. The included example shows why the null space of a real matrix is the orthogonal complement of its row space.

To use the skill in Codex, open the cloned repository as a workspace and invoke `$manim-math`. You can also render the example directly from the command line. The rendering workflow runs locally and requires no API key.

## 1. Clone and set up the environment

Install [Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/install/index.html) or use your existing installation. Open a terminal with Conda available, then run:

```sh
git clone https://github.com/ethanzihao/manim-math.git
cd manim-math
conda env create -f environment.yml
conda activate manim-math
manim --version
ffmpeg -version
```

Formula scenes use a TeX distribution on your system. Install one for your operating system:

- **macOS** — Install [MacTeX](https://www.tug.org/mactex/). Open a new terminal after installation and activate the Conda environment again. If needed, add the TeX binaries for the current shell with `export PATH="/Library/TeX/texbin:$PATH"`.
- **Debian/Ubuntu** — Run `sudo apt-get update` and `sudo apt-get install texlive-latex-extra texlive-fonts-recommended dvisvgm`.
- **Windows** — Install [MiKTeX](https://miktex.org/download), enable on-the-fly package installation, and use an Anaconda Prompt that can find its binaries. See the [Manim LaTeX package guidance](https://docs.manim.community/en/stable/installation/windows.html) if packages are missing.

Check that both commands work inside the activated environment:

```sh
latex --version
dvisvgm --version
```

## 2. Preview and render the included proof

Run the commands from the repository root:

```sh
python scripts/render.py examples/nullspace.py NullspaceOrthogonality --quality l --silent --output dist/nullspace-preview.mp4
python scripts/render.py examples/nullspace.py NullspaceOrthogonality --output dist/nullspace.mp4 --open
```

The second command renders at 720p, generates the original piano score locally, adds it to the MP4 and opens the finished file in your default player. Omit `--open` on a headless machine. On Linux, opening requires `xdg-open` and a desktop session. Use `--quality h` for 1080p. The renderer writes its temporary files outside the committed source tree and replaces the destination only after checking the completed video.

The [written proof](examples/nullspace-proof.md) explains the same argument without the animation.

## 3. Make another animation

1. Work out the complete proof and identify why each key move is useful.
2. Write a Manim `Scene` showing the geometry or state changes alongside the corresponding equations. Keep the same names and colors across both.
3. Run the preview command with your scene's file and class. Inspect the key intermediate frames and the conclusion.
4. Run the final command with your scene and destination. Deliver the MP4, the Python scene and the written proof.

The workflow instructions are in [SKILL.md](.agents/skills/manim-math/SKILL.md).

The reference render was tested on Apple Silicon macOS. Linux and Windows setup instructions are provided for portability and have not been exercised in this repository.
