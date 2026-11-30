# Manim Math

Render mathematical proofs as English-language animations with quiet original piano music. The command-line workflow runs locally and uses no API key. It includes a runnable example proving that the null space of a real matrix is the orthogonal complement of its row space.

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

The repository includes a Codex skill at `.agents/skills/manim-math/SKILL.md`. Open the cloned repository as a Codex workspace and invoke `$manim-math` with a problem or theorem. The CLI commands work independently of Codex.

The reference render was tested on Apple Silicon macOS. Linux and Windows setup instructions are provided for portability and have not been exercised in this repository.
