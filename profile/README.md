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

<!-- Generated from cobolverse.github.io/data/projects.dat via catalog.json -->
| # | Project | What it does | Demo |
|---|---|---|---|
| 1 | **[cobolc](https://github.com/cobolverse/cobolc)** | A C compiler whose back end emits COBOL, and it is written in COBOL. DOOM, Lua 5.4 and SQLite run on it, byte for byte against native gcc, and it compiles itself. Every test exits 42. | [Open](https://cobolverse.github.io/cobolc/) |
| 2 | **[ourobol](https://github.com/cobolverse/ourobol)** | A self-hosting COBOL compiler, written in COBOL, that emits C. Built by gcobol and by GnuCOBOL, it writes the same C byte for byte: diverse double-compiling. | [Open](https://cobolverse.github.io/ourobol/) |
| 3 | **[ferrobol](https://github.com/cobolverse/ferrobol)** | A COBOL compiler in Rust: a bytecode VM for quick runs, and Cranelift for a standalone executable in about 100 ms. | [Open](https://cobolverse.github.io/ferrobol/) |
| 4 | **[cobol2rust](https://github.com/cobolverse/cobol2rust)** | COBOL to Rust in one dependency-free Python file. Its programs beat GnuCOBOL&#x27;s by 8 to 25 times on integer work, and an audit tracks every COBOL feature against cobc. | [Open](https://cobolverse.github.io/cobol2rust/) |
| 5 | **[crustsmith](https://github.com/cobolverse/crustsmith)** | csmith for COBOL: random, valid, seed-reproducible programs, about 1,500 a second, gated by dialect and shaped per compiler with --compat. It has found bugs in gcobol. | [Open](https://cobolverse.github.io/crustsmith/) |
| 6 | **[cobgl](https://github.com/cobolverse/cobgl)** | A COBOL compiler whose object computer is your GPU: fixed-format COBOL in, GLSL ES 3.00 out, with a JavaScript back end for anything that isn&#x27;t a picture. Runs in the browser or Node, no dependencies. | [Open](https://cobolverse.github.io/cobgl/) |
| 7 | **[cobolpp](https://github.com/cobolverse/cobolpp)** | COBOL++: goroutines, channels and select, tagged unions with an exhaustive MATCH, f-strings, modules and interfaces, translated to plain COBOL that GnuCOBOL compiles. No runtime library, no threads. | [Open](https://cobolverse.github.io/cobolpp/) |
| 8 | **[cobfront](https://github.com/cobolverse/cobfront)** | One COBOL front end for the whole family: fixed and free source formats, COPY ... REPLACING, a parser, an AST and JSON, checked against cobc -E. | [Open](https://cobolverse.github.io/cobfront/) |
| 9 | **[cobls](https://github.com/cobolverse/cobls)** | A COBOL language server built on cobfront. Hover over a data item to see where it sits in its record, byte by byte; go-to-definition follows names into copybooks, REPLACING included. | [Open](https://cobolverse.github.io/cobls/) |
| 10 | **[cobredef](https://github.com/cobolverse/cobredef)** | A REDEFINES checker built on cobfront: it finds a number read through a view whose bytes were last written as something else, across REDEFINES, records sharing an FD and mismatched CALL parameters. | [Open](https://cobolverse.github.io/cobredef/) |
| 11 | **[cobprune](https://github.com/cobolverse/cobprune)** | Finds the data items a COBOL program never uses, through groups, REDEFINES, RENAMES, level 88s and OCCURS DEPENDING ON, and takes them out without moving a single byte of any record. | [Open](https://cobolverse.github.io/cobprune/) |
| 12 | **[cobcov](https://github.com/cobolverse/cobcov)** | Code coverage for COBOL: paragraphs, statements, lines and every branch of IF, EVALUATE, loops and AT END. Reports as text, annotated source, lcov, Cobertura XML, JSON, HTML and a badge. | [Open](https://cobolverse.github.io/cobcov/) |
| 13 | **[cobrewind](https://github.com/cobolverse/cobrewind)** | A time-travel debugger for COBOL. Record a run once, then step backward and forward, run back to a breakpoint, or ask who last changed WS-TOTAL, and from what. | [Open](https://cobolverse.github.io/cobrewind/) |
| 14 | **[cobsmith](https://github.com/cobolverse/cobsmith)** | The original random COBOL program generator, in Python, that crustsmith grew out of. Same seed, same program. | [Open](https://cobolverse.github.io/cobsmith/) |
| 15 | **[cobreduce](https://github.com/cobolverse/cobreduce)** | A test-case reducer for COBOL in the spirit of C-Reduce: give it a program that shows a bug and a script that says it still does, and it hands back the smallest program it can find. | [Open](https://cobolverse.github.io/cobreduce/) |
| 16 | **[bug-museum](https://github.com/cobolverse/bug-museum)** | A museum of COBOL compiler bugs: each with its smallest program, the story of how it was found, and what six compilers make of it today. The build runs them all, so a fixed bug goes extinct by itself. | [Open](https://cobolverse.github.io/bug-museum/) |
| 17 | **[cutlass](https://github.com/cobolverse/cutlass)** | COBOL Unit Tests, Lightly Assembled, Shell-Scripted: test suites in .cut files, mocks, JUnit XML for CI, and any COBOL compiler underneath. | [Open](https://cobolverse.github.io/cutlass/) |
| 18 | **[cobol-bench](https://github.com/cobolverse/cobol-bench)** | GnuCOBOL, gcobol, cobol2rust and ferrobol race eight programs, and every run is an OpenTelemetry trace. | [Open](https://cobolverse.github.io/cobol-bench/) |
| 19 | **[cobol-in-the-wild](https://github.com/cobolverse/cobol-in-the-wild)** | COBOL projects people actually wrote, compiled by five COBOL compilers one source file at a time, with a record of how far each compiler gets and what stops it. | [Open](https://cobolverse.github.io/cobol-in-the-wild/) |
| 20 | **[cobpkg](https://github.com/cobolverse/cobpkg)** | A cargo-style package manager for COBOL: a manifest, a lockfile, dependencies straight from git, and copybooks that resolve to the exact version you locked. | [Open](https://cobolverse.github.io/cobpkg/) |
| 21 | **[cobstd](https://github.com/cobolverse/cobstd)** | A standard library for COBOL, written in COBOL and shipped as a cobpkg package: strings, dates, hash maps, sorting, JSON and regular expressions. | [Open](https://cobolverse.github.io/cobstd/) |
| 22 | **[kafkafh](https://github.com/cobolverse/kafkafh)** | Kafka topics as COBOL sequential files: SELECT ... ASSIGN TO &quot;Kafka:orders&quot;, then OPEN, READ and WRITE as usual. Runs in your browser as WebAssembly with a stand-in broker. | [Open](https://cobolverse.github.io/kafkafh/) |
| 23 | **[punchcard](https://github.com/cobolverse/punchcard)** | Run COBOL as GitHub Actions steps: inputs from the environment, outputs through GITHUB_OUTPUT, the job summary written with WRITE, and a nonzero RETURN-CODE fails the step. | [Open](https://cobolverse.github.io/punchcard/) |
| 24 | **[cob_template](https://github.com/cobolverse/cob_template)** | A template for new COBOL repositories, built so an AI agent can understand it, can&#x27;t easily break it, and can prove its changes: specs first, mutation and property tests, enforced architecture, and an agent eval suite. |  |
| 25 | **[couple-relay](https://github.com/cobolverse/couple-relay)** | An MCP server written in COBOL and built with gcobol, so two AI assistants can leave each other notes. | [Open](https://cobolverse.github.io/couple-relay/) |
| 26 | **[cobweb](https://github.com/cobolverse/cobweb)** | A COBOL playground that runs entirely in the browser, dressed as a 1960s machine room: type on a keypunch, watch the card get punched in IBM 029 code, read the output off green-bar paper. | [Open](https://cobolverse.github.io/cobweb/) |
| 27 | **[Awesome-COBOL](https://github.com/iladin/Awesome-COBOL)** | The curated list: COBOL compilers, tools, libraries and resources, from the mainframe to WebAssembly, searchable. | [Open](https://iladin.github.io/Awesome-COBOL/) |
| 28 | **[cobol-conformance](https://github.com/cobolverse/cobol-conformance)** | A tiered conformance suite with a public compatibility matrix: every cobolverse compiler scores itself against the COBOL standard in CI. GnuCOBOL runs strict. It found cobol2rust missing PIC A on day one. | [Open](https://cobolverse.github.io/cobol-conformance/) |
| 29 | **[cobtune](https://github.com/cobolverse/cobtune)** | A sound player written in COBOL: cobgl compiles cob/SONG.cob to JavaScript and the browser plays it 48,000 times a second. Tempo, root note, scale, brightness, room, stereo and drums are numbers in the source: edit the COBOL and the song changes with it. |  |
| 30 | **[cobjam](https://github.com/cobolverse/cobjam)** | A game jam for games written in COBOL. One program keeps the rules, another draws every pixel on your graphics card. Play the gallery, edit any game as it runs, and start yours from the kit. | [Open](https://cobolverse.github.io/cobjam/) |
| 31 | **[cobmigrate](https://github.com/cobolverse/cobmigrate)** | Finds the COBOL that only Micro Focus or IBM compilers take, says what to write instead, and rewrites what it can. Every rewrite was run on GnuCOBOL and gcobol. Paste a program in and see. | [Open](https://cobolverse.github.io/cobmigrate/) |
| 32 | **[cobdata](https://github.com/cobolverse/cobdata)** | Turns a copybook and an EBCDIC file into JSON, CSV, Parquet, Avro or Kafka messages, and turns those back into the same bytes. Edit either side in the browser and watch the other follow. | [Open](https://cobolverse.github.io/cobdata/) |
| 33 | **[late-operator](https://github.com/cobolverse/late-operator)** | An original mystery game written in COBOL and played on a 3270 terminal in your browser. Night shift, 1986: the last operator vanished, and the computer says she is dead. One COBOL program answers every key. | [Open](https://cobolverse.github.io/late-operator/) |
| 34 | **[rustproof](https://github.com/cobolverse/rustproof)** | Claude rewrites a COBOL program as readable Rust, then fuzzing runs both on thousands of generated inputs. Every difference goes back to Claude until none are found. | [Open](https://cobolverse.github.io/rustproof/) |
| 35 | **[corn](https://github.com/cobolverse/corn)** | One command and one install for the whole toolbox: build, test, coverage, lint and time-travel debugging. It drives nine cobolverse tools at versions tested together. Its site shows a real run of every command. | [Open](https://cobolverse.github.io/corn/) |
| 36 | **[cobol-mcp](https://github.com/cobolverse/cobol-mcp)** | An MCP server that gives Claude, or any MCP client, real COBOL compilers, a test runner, a tracer and a reducer, so it checks instead of guessing. Its site shows real answers. | [Open](https://cobolverse.github.io/cobol-mcp/) |
| 37 | **[cobsem](https://github.com/cobolverse/cobsem)** | Compares two versions of a COBOL program by meaning: which fields moved and why, which conditions changed, and which programs a copybook reaches. Checked by running random changes with GnuCOBOL. | [Open](https://cobolverse.github.io/cobsem/) |
| 38 | **[cobjcl](https://github.com/cobolverse/cobjcl)** | Runs HP 3000 (MPE/iX) job streams on Linux, as a GitHub Actions step, or in your browser. The runner is a COBOL program, and its page runs that same program on a payroll job you can edit. | [Open](https://cobolverse.github.io/cobjcl/) |
| 39 | **[cobexam](https://github.com/cobolverse/cobexam)** | An exam for AI models: fix, translate and explain COBOL. Every answer is graded by running it on hidden inputs that come from a seed, so there is no answer key to leak and no AI doing the marking. | [Open](https://cobolverse.github.io/cobexam/) |
| 40 | **[storage-section](https://github.com/cobolverse/storage-section)** | A music video for a song about COBOL data storage. There is no video file: twelve COBOL programs draw it on your GPU while the song plays, and you can change them on the page as it runs. | [Open](https://cobolverse.github.io/storage-section/) |
| 41 | **[cobsql](https://github.com/cobolverse/cobsql)** | Embedded SQL for GnuCOBOL: a preprocessor, a runtime and drivers for SQLite and PostgreSQL, all written in COBOL. One executable talks to either database, with DB2&#x27;s SQLCODEs. On the page, edit a program and see it translated, or run the examples on SQLite in your browser. | [Open](https://cobolverse.github.io/cobsql/) |
| 42 | **[cobtrace](https://github.com/cobolverse/cobtrace)** | A progressive Monte Carlo Cornell-box path tracer written in fixed-format COBOL: cobgl compiles two programs to GLSL ES 3.00, one light path accumulates per pixel per frame on the GPU, and five dials, three quality scales and live source edits run without a reload. | [Open](https://cobolverse.github.io/cobtrace/) |
| 43 | **[living-galaxy](https://github.com/cobolverse/living-galaxy)** | A galaxy to fly through in your browser. COBOL makes 240 stars from a number, runs the history of the four houses that settle them, and draws every pixel: cob3d the worlds and ships, cobgl the star map, panels and names. | [Open](https://cobolverse.github.io/living-galaxy/) |
| 44 | **[cobasm](https://github.com/cobolverse/cobasm)** | A COBOL compiler in one Python file that writes x86-64 assembly: a static Linux binary with no C library and no runtime. It builds ourobol, and its output is checked against GnuCOBOL on random programs. | [Open](https://cobolverse.github.io/cobasm/) |
| 45 | **[cobfluid](https://github.com/cobolverse/cobfluid)** | A Navier-Stokes wind tunnel on the GPU. Advection, divergence and Jacobi pressure passes live in COBOL and compile to GLSL; drop a cylinder, a wedge or an airfoil in the flow and turn the dials while the dye moves. | [Open](https://cobolverse.github.io/cobfluid/) |
| 46 | **[coblife](https://github.com/cobolverse/coblife)** | Four cellular automata in COBOL: Conway&#x27;s Game of Life, Gray-Scott reaction-diffusion, continuous Lenia and Rule 110, all drawn on the GPU from fixed-format source you can edit live. | [Open](https://cobolverse.github.io/coblife/) |
| 47 | **[cobplot](https://github.com/cobolverse/cobplot)** | Six plot modules that emulate a Tektronix 4010 and an HPGL pen: Lissajous, Maurer rose, topo ridges, spirograph, beam and tube, exported as real SVG or HPGL pen commands. | [Open](https://cobolverse.github.io/cobplot/) |
| 48 | **[cobqr](https://github.com/cobolverse/cobqr)** | A Reed-Solomon QR encoder written in COBOL: Galois-field math, masking and format bits all computed by hand, then styled by GLSL shaders, from classic to punch card and halftone. | [Open](https://cobolverse.github.io/cobqr/) |
| 49 | **[cobscope](https://github.com/cobolverse/cobscope)** | An XY phosphor oscilloscope and FM synth in COBOL: four scope modules and a COBOL synthesizer draw Lissajous figures, a spinning 3D cube and chimes on a CRT shader. | [Open](https://cobolverse.github.io/cobscope/) |
| 50 | **[cobfont](https://github.com/cobolverse/cobfont)** | An SDF vector type foundry in COBOL: forty glyphs stored as strokes, evaluated per pixel into a signed distance field, with weight, slant, track and outline as live variable-font dials. | [Open](https://cobolverse.github.io/cobfont/) |
| 51 | **[cobotel](https://github.com/cobolverse/cobotel)** | Experimental OpenTelemetry trace SDK for COBOL programs. | [Open](https://cobolverse.github.io/cobotel/) |
| 52 | **[cobinstrument](https://github.com/cobolverse/cobinstrument)** | Experimental program instrumentation for COBOL source. | [Open](https://cobolverse.github.io/cobinstrument/) |
| 53 | **[cobcollect](https://github.com/cobolverse/cobcollect)** | Experimental COBOL collector for OTLP trace telemetry. | [Open](https://cobolverse.github.io/cobcollect/) |
| 54 | **[cobserve](https://github.com/cobolverse/cobserve)** | Experimental PostgreSQL-backed observability platform for COBOL applications. | [Open](https://cobolverse.github.io/cobserve/) |
| 55 | **[cobsentry](https://github.com/cobolverse/cobsentry)** | Proposed native COBOL SDK for Sentry event envelopes. Implementation pending. | [Open](https://cobolverse.github.io/cobsentry/) |
| 56 | **[cobolt](https://github.com/cobolverse/cobolt)** | Compiler explorer for COBOL: one source, every compiler&#x27;s output side by side, in the browser | [Open](https://cobolverse.github.io/cobolt/) |
| 57 | **[star-cob](https://github.com/cobolverse/star-cob)** | Star Cob: a 90s rail shooter whose level is cobolverse&#x27;s git history, drawn and run by COBOL | [Open](https://cobolverse.github.io/star-cob/) |
| 58 | **[jcl-railway](https://github.com/cobolverse/jcl-railway)** | A JCL emulator where each job step is a train station and datasets are freight, drawn in COBOL with cobgl | [Open](https://cobolverse.github.io/jcl-railway/) |
| 59 | **[fuzz-aquarium](https://github.com/cobolverse/fuzz-aquarium)** | crustsmith programs as fish, colored by which COBOL compilers agree on their output. Drawn with cobgl. | [Open](https://cobolverse.github.io/fuzz-aquarium/) |
| 60 | **[batch-window-racer](https://github.com/cobolverse/batch-window-racer)** | Batch Window Racer: a racing game through the nightly batch window, drawn by COBOL on your GPU (cobgl) | [Open](https://cobolverse.github.io/batch-window-racer/) |
| 61 | **[mainframe-ledger](https://github.com/cobolverse/mainframe-ledger)** | PIC 9 Savings &amp; Trust&#x27;s nightly COBOL batch, drawn as particles by cobgl | [Open](https://cobolverse.github.io/mainframe-ledger/) |
| 62 | **[mutant-garden](https://github.com/cobolverse/mutant-garden)** | cobmut results as a garden: one plant per mutant, drawn in COBOL by cobgl | [Open](https://cobolverse.github.io/mutant-garden/) |
| 63 | **[cobstat](https://github.com/cobolverse/cobstat)** | The CI of every public cobolverse repo, each tile drawn by a COBOL shader (cobgl) | [Open](https://cobolverse.github.io/cobstat/) |
| 64 | **[slack-bytes](https://github.com/cobolverse/slack-bytes)** | Slack Bytes: a falling-field game where real copybook fields drop as bars sized to their bytes. Drawn by COBOL with cobgl. | [Open](https://cobolverse.github.io/slack-bytes/) |
| 65 | **[perform-pinball](https://github.com/cobolverse/perform-pinball)** | A pinball table that is a COBOL program. Every bumper is a paragraph; every hit PERFORMs it. Drawn by COBOL on your GPU. | [Open](https://cobolverse.github.io/perform-pinball/) |
| 66 | **[cob3d](https://github.com/cobolverse/cob3d)** | A small 3D engine written in COBOL, on cobgl | [Open](https://cobolverse.github.io/cob3d/) |
| 67 | **[night-shift](https://github.com/cobolverse/night-shift)** | Night Shift: a 1974 machine room at 3 a.m., drawn by a 3D engine written in COBOL, running your COBOL | [Open](https://cobolverse.github.io/night-shift/) |
| 68 | **[star-cob-3d](https://github.com/cobolverse/star-cob-3d)** | Star Cob, remade in 3D on cob3d: a rail shooter through cobolverse&#x27;s git history, drawn and run by COBOL | [Open](https://cobolverse.github.io/star-cob-3d/) |
| 69 | **[column-72](https://github.com/cobolverse/column-72)** | Column 72: an original 4X space strategy game on cob3d. The galaxy past the margin, run by COBOL. | [Open](https://cobolverse.github.io/column-72/) |
| 70 | **[ferrite](https://github.com/cobolverse/ferrite)** | Ferrite: an original factory-building game, drawn and run by COBOL on cob3d | [Open](https://cobolverse.github.io/ferrite/) |
| 71 | **[tupleton](https://github.com/cobolverse/tupleton)** | PostgreSQL 18, compiled to COBOL by cobolc, running in your browser as a city (cob3d) | [Open](https://cobolverse.github.io/tupleton/) |
| 72 | **[perilune](https://github.com/cobolverse/perilune)** | Fly a lunar module with a COBOL autopilot. Edit the guidance, compile it to WebAssembly, rewind and test 100 landings in the browser. | [Open](https://cobolverse.github.io/perilune/) |
| 73 | **[batch-lab](https://github.com/cobolverse/batch-lab)** | CobFixtures generates related records, CobReplay compares batch jobs and CobAPI exposes a COBOL subprogram through a local HTTP API. |  |

## How it fits together

One parser sits in the middle. [cobfront](https://github.com/cobolverse/cobfront) reads COBOL once (source formats,
`COPY ... REPLACING`, the parse tree) and the Rust tools build on it as a library, the Python tools call its command
line, and the browser tools run its WebAssembly build. Around it, every tool checks another: GnuCOBOL gives the answer
key, and every other compiler has to print the same thing.

```mermaid
flowchart TB
  cobfront(["cobfront<br>one COBOL front end"])

  subgraph run ["Compile and run"]
    ferrobol
    cobol2rust
    cobolpp["COBOL++"]
  end

  subgraph edit ["Read, check and clean up"]
    cobls
    cobredef
    cobprune
  end

  subgraph test ["Test, cover and debug"]
    cutlass
    cobcov
    cobrewind
  end

  subgraph fuzz ["Find and shrink compiler bugs"]
    cobsmith
    crustsmith
    cobreduce
  end

  subgraph measure ["Measure"]
    bench["cobol-bench"]
    wild["cobol-in-the-wild"]
  end

  subgraph observe ["Observability · proposed"]
    cobinstrument
    cobotel
    cobcollect
    cobserve
    pg[("PostgreSQL")]
    cobinstrument -. "generates SDK calls" .-> cobotel
    cobotel -. "OTLP" .-> cobcollect
    cobcollect -. "filtered traces" .-> cobserve
    cobserve -. "stores and queries" .-> pg
  end
  cobfront -. "syntax tree" .-> cobinstrument
  bench -. "OTLP" .-> cobcollect
  cobotel -. "direct export" .-> otlp["Other OTLP backends"]

  cobfront --> ferrobol
  cobfront --> cobol2rust
  cobfront --> cobolpp
  cobfront --> cobls
  cobfront --> cobredef
  cobfront --> crustsmith
  cobfront --> cobweb["cobweb<br>in the browser"]

  cobol2rust -- "trace" --> cobrewind
  cobol2rust -- "trace" --> cobcov
  cobol2rust -- "in Pyodide" --> cobweb
  cobrewind -- "reverse debugging in VS Code" --> cobls
  cutlass -- "unit tests under coverage" --> cobcov

  cobsmith -- "grew into" --> crustsmith
  crustsmith -- "a program two compilers disagree on" --> cobreduce

  bench -- "times" --> run
  wild -- "compiles real projects with" --> run

  cobpkg -- "installs" --> cobstd
  cutlass -- "tests" --> cobstd
```

- **Read:** [cobfront](https://github.com/cobolverse/cobfront) is a cargo git dependency of ferrobol, crustsmith,
  cobls, cobredef and COBOL++. cobol2rust, cobcov and cobrewind run `cobfront parse` and fall back to a built-in
  parser when it isn't installed. cobweb runs it as WebAssembly.
- **Compile and run:** [ferrobol](https://github.com/cobolverse/ferrobol) (Rust, a VM and Cranelift),
  [cobol2rust](https://github.com/cobolverse/cobol2rust) (COBOL to Rust) and
  [COBOL++](https://github.com/cobolverse/cobolpp) (to plain COBOL for GnuCOBOL) are built on cobfront.
  [ourobol](https://github.com/cobolverse/ourobol), [cobolc](https://github.com/cobolverse/cobolc) and
  [cobgl](https://github.com/cobolverse/cobgl) have front ends of their own.
- **Edit:** [cobls](https://github.com/cobolverse/cobls) puts cobfront in your editor, and its VS Code extension
  drives [cobrewind](https://github.com/cobolverse/cobrewind) for stepping backward.
  [cobredef](https://github.com/cobolverse/cobredef) and [cobprune](https://github.com/cobolverse/cobprune) check
  and clean up data divisions.
- **Test:** [cutlass](https://github.com/cobolverse/cutlass) runs unit tests on any of the compilers, and
  [cobcov](https://github.com/cobolverse/cobcov) runs them with coverage through cobol2rust's `--trace`, which is also
  what cobrewind records.
- **Find bugs:** [crustsmith](https://github.com/cobolverse/crustsmith), which grew out of
  [cobsmith](https://github.com/cobolverse/cobsmith), writes random valid programs. When two compilers disagree,
  [cobreduce](https://github.com/cobolverse/cobreduce) shrinks the program to the smallest one that still shows the
  bug, and it goes to the repository that owns it. Upstream, the same work goes into GCC's COBOL front end, gcobol.
- **Measure:** [cobol-bench](https://github.com/cobolverse/cobol-bench) times the programs five compilers produce, and
  [cobol-in-the-wild](https://github.com/cobolverse/cobol-in-the-wild) compiles real projects with the same five.
- **Ship:** [cobpkg](https://github.com/cobolverse/cobpkg) installs [cobstd](https://github.com/cobolverse/cobstd),
  whose tests are cutlass suites. [kafkafh](https://github.com/cobolverse/kafkafh),
  [punchcard](https://github.com/cobolverse/punchcard) and
  [couple-relay](https://github.com/cobolverse/couple-relay) put COBOL to work on Kafka, in GitHub Actions and as
  an MCP server.

<p align="center"><sub><code>STOP RUN.</code></sub></p>
