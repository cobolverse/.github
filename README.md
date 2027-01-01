# cobolverse/.github

Organisation-wide files for [cobolverse](https://github.com/cobolverse). `profile/README.md` is the page at github.com/cobolverse.

## Shared CI

`.github/workflows/cobol-ci.yml` is one reusable job that every cobolverse repo can call, so toolchains stay in step. It checks the repo out, installs what you ask for, runs your script, and writes the versions it installed to the job summary.

```yaml
jobs:
  test:
    uses: cobolverse/.github/.github/workflows/cobol-ci.yml@main
    with:
      gnucobol: true          # GnuCOBOL from the runner or container image
      gcobol: "16"            # gcobol-16 ($GCOBOL is set); "distro" for the image's gcobol
      rust: stable            # dtolnay/rust-toolchain; empty keeps the runner's Rust
      python: "3.12"          # actions/setup-python; empty uses python3
      tools: crustsmith cobol2rust   # sibling repos, cloned into ..
      tools-build: crustsmith        # and built with cargo build --release
      run: |
        cargo test --release
```

| input | what it does |
|---|---|
| `runs-on` | runner label, default `ubuntu-latest` |
| `container` | run inside an image such as `ubuntu:26.04` (GnuCOBOL 3.2 and gcobol 16 live there) |
| `gnucobol` | install `gnucobol3` (or `gnucobol` where that is all there is) |
| `gcobol` | `""`, `distro` or a major version |
| `apt` | extra apt packages |
| `rust`, `rust-targets`, `rust-components`, `rust-cache` | Rust toolchain, targets, components, Swatinem cache |
| `python`, `node` | versions for setup-python and setup-node |
| `tools`, `tools-dir`, `tools-build` | sibling cobolverse repos to clone (`name@branch` falls back to the default branch), where, and which to `cargo build --release` (ferrobol with `RUSTUP_TOOLCHAIN=stable`) |
| `env` | `KEY=VALUE` lines exported before `run` |
| `run` | the bash script (with `-e -o pipefail`) |
| `artifact-name`, `artifact-path`, `artifact-if` | upload an artifact (`always`, `success`, `failure`) |
| `name`, `continue-on-error`, `timeout-minutes` | job settings |

The GnuCOBOL and gcobol versions come from the image. As of December 2026, `ubuntu-latest` is Ubuntu 26.04 (GnuCOBOL 3.2, distro gcobol 15.2, `gcobol-16` available), `ubuntu-24.04` has GnuCOBOL 3.1, and the `ubuntu:26.10` container has gcobol 16.2. `self-test.yml` runs this workflow the ways the repos use it.
## Catalog maintenance

Edit data/projects.dat in cobolverse/cobolverse.github.io. The site compiles the catalog with GnuCOBOL. After deployment, the scheduled catalog workflow reads the public catalog.json and refreshes only the table in profile/README.md. Run the workflow manually to refresh sooner. For a local preview run python3 tools/catalog.py ../cobolverse.github.io/dist/catalog.json after building the site. The workflow needs permission to push the generated change to the default branch.
