<!--
  The picture below is drawn every night at 00:00 UTC by src/cobolverse.cbl, a COBOL program,
  in cobolverse/cobolverse.github.io, and served from GitHub Pages.
-->

<p align="center">
  <a href="https://cobolverse.github.io/">
    <img src="https://cobolverse.github.io/banner.svg" width="100%" alt="A 3270 terminal. The VTAM logon screen says COBOLVERSE in block letters with tonight's totals, COBOLVERSE is typed at the prompt, and the screen becomes the COBOLVERSE Application Menu: one line per project, with its commits and its last CI run as a return code.">
  </a>
</p>

<h3 align="center">Compilers for a 67-year-old language, in COBOL, Rust and Python,<br>and the fuzzers, tests and benchmarks that make them all agree.</h3>

<p align="center">
  <a href="https://cobolverse.github.io/"><b>Log on at cobolverse.github.io</b></a> ·
  <a href="https://cobolverse.github.io/cobolc/#doom">Play DOOM on COBOL</a> ·
  <a href="https://iladin.github.io/Awesome-COBOL/">Awesome COBOL</a>
</p>

## The catalog

| | Project | What it is | |
|---|---|---|---|
| 1 | **[cobolc](https://github.com/cobolverse/cobolc)** | A C compiler whose back end emits COBOL, written in COBOL. DOOM, Lua 5.4 and SQLite run on it, and it compiles itself. | [Site](https://cobolverse.github.io/cobolc/) |
| 2 | **[ourobol](https://github.com/cobolverse/ourobol)** | A COBOL compiler in COBOL that emits C and compiles itself. Built by gcobol and by GnuCOBOL, it writes the same C byte for byte. |  |
| 3 | **[ferrobol](https://github.com/cobolverse/ferrobol)** | A COBOL compiler in Rust: a bytecode VM, and Cranelift for a standalone executable in about 100 ms. | [Site](https://cobolverse.github.io/ferrobol/) |
| 4 | **[cobol2rust](https://github.com/cobolverse/cobol2rust)** | COBOL to Rust in one dependency-free Python file, 8 to 25 times faster than GnuCOBOL on integer work. | [Playground](https://cobolverse.github.io/cobol2rust/) |
| 5 | **[crustsmith](https://github.com/cobolverse/crustsmith)** | csmith for COBOL: random, valid, seed-reproducible programs, shaped per compiler with `--compat`. It has found bugs in gcobol. | [Playground](https://cobolverse.github.io/crustsmith/) |
| 6 | **[cobgl](https://github.com/cobolverse/cobgl)** | A COBOL compiler whose object computer is your GPU. |  |
| 7 | **[cobolpp](https://github.com/cobolverse/cobolpp)** | COBOL++: goroutines, channels and pattern matching, compiled to plain COBOL. |  |
| 8 | **[cobfront](https://github.com/cobolverse/cobfront)** | One COBOL front end for the family: source formats, `COPY ... REPLACING`, parser, AST and JSON, checked against `cobc -E`. | [Playground](https://cobolverse.github.io/cobfront/) |
| 9 | **[cobls](https://github.com/cobolverse/cobls)** | A COBOL language server for your editor. |  |
| 10 | **[cobredef](https://github.com/cobolverse/cobredef)** | Catches a number read through the wrong `REDEFINES` view. |  |
| 11 | **[cobprune](https://github.com/cobolverse/cobprune)** | Removes unused data items without moving a byte of the record layout. |  |
| 12 | **[cobcov](https://github.com/cobolverse/cobcov)** | Code coverage for COBOL, down to every branch. |  |
| 13 | **[cobrewind](https://github.com/cobolverse/cobrewind)** | A time-travel debugger for COBOL: step backward. |  |
| 14 | **[cobsmith](https://github.com/cobolverse/cobsmith)** | The original random COBOL generator, in Python, that crustsmith grew out of. | [Playground](https://cobolverse.github.io/cobsmith/) |
| 15 | **[cobreduce](https://github.com/cobolverse/cobreduce)** | C-Reduce for COBOL: shrinks a failing program to its smallest repro. |  |
| 16 | **[cutlass](https://github.com/cobolverse/cutlass)** | COBOL Unit Tests, Lightly Assembled, Shell-Scripted: mocks, JUnit XML, any compiler. | [Site](https://cobolverse.github.io/cutlass/) |
| 17 | **[cobol-bench](https://github.com/cobolverse/cobol-bench)** | GnuCOBOL, gcobol, cobol2rust and ferrobol race eight programs. Every run is an OpenTelemetry trace. | [Site](https://cobolverse.github.io/cobol-bench/) |
| 18 | **[cobol-in-the-wild](https://github.com/cobolverse/cobol-in-the-wild)** | Real-world COBOL programs run through five compilers. |  |
| 19 | **[cobpkg](https://github.com/cobolverse/cobpkg)** | A Cargo-style package manager for COBOL. |  |
| 20 | **[cobstd](https://github.com/cobolverse/cobstd)** | A standard library for COBOL, written in COBOL: strings, JSON, maps. |  |
| 21 | **[kafkafh](https://github.com/cobolverse/kafkafh)** | Kafka topics as COBOL sequential files. | [Site](https://cobolverse.github.io/kafkafh/) |
| 22 | **[punchcard](https://github.com/cobolverse/punchcard)** | COBOL as GitHub Actions steps. |  |
| 23 | **[couple-relay](https://github.com/cobolverse/couple-relay)** | An MCP server written in COBOL and built with gcobol, so two AI assistants can leave each other notes. | [Site](https://cobolverse.github.io/couple-relay/) |
| 24 | **[cobweb](https://github.com/cobolverse/cobweb)** | A COBOL playground in a 1960s machine room. | [Site](https://cobolverse.github.io/cobweb/) |
| 25 | **[gcobol-docker](https://github.com/cobolverse/gcobol-docker)** | GCC with its COBOL front end, gcobol, in a container. |  |
| A | **[Awesome-COBOL](https://github.com/iladin/Awesome-COBOL)** | The curated list of everyone else's COBOL compilers, tools and resources. | [Search it](https://iladin.github.io/Awesome-COBOL/) |

## How it fits together

```mermaid
flowchart LR
  cobsmith -- grew into --> crustsmith
  cobfront -- parses for --> crustsmith
  crustsmith -- random programs --> bed
  cobfront -- parses for --> bed
  subgraph bed [The test bed]
    ferrobol
    cobol2rust
    gcobol
    GnuCOBOL[GnuCOBOL: the answer key]
  end
  cutlass -- unit tests --> bed
  cobolbench[cobol-bench] -- timings --> bed
  bed -- a difference --> bug[a bug, filed with a repro]
  bug -. shrunk by .-> cobreduce
  cobcov[cobcov] -- coverage --> bed
  cobolc -- emits COBOL for --> GnuCOBOL
  ourobol -- compiles itself on --> GnuCOBOL
  ourobol -- and on --> gcobol
  couplerelay[couple-relay] -- built with --> gcobol
```

Every tool here checks another. crustsmith writes a program, GnuCOBOL runs it for the answer, and every other
compiler must print the same thing. When one doesn't, cobreduce shrinks it and the bug goes to the repository that owns it, with a minimal
repro. Upstream, the same work goes into GCC's COBOL front end, gcobol.

<p align="center"><sub><code>STOP RUN.</code></sub></p>
