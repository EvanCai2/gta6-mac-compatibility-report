# GTA VI on an M4 Max Mac: a VIctory compatibility test

**Test date:** December 1, 2026 · **Host:** Apple M4 Max, 36 GB unified memory · **Runtime:** VIctory through CrossOver 26.3

**The test reached the opening story sequence. It never demonstrated playable character control.** A character and street geometry appeared on screen, with large dark areas and rectangular artifacts. The fastest configuration by median frame time used 720p output and a 0.5 render scale. Its first scene sample reached **11.3 FPS**. Every one of the next **27 samples measured 0.2–1.0 FPS** over the remainder of a 167-second observation window. The runtime failed even the final, reduced target of sustained 6 FPS. [Window capture](half-scene.jpg) · [All 278 telemetry samples](telemetry.csv)

## What happened in the opening sequence

The three runs reached the same opening sequence. The figures below cover the time from the first qualifying scene sample to the last. Each periodic report has equal weight in the medians.

**A · Baseline at 1920 × 1080.** Across 78 scene samples in 638.3 seconds, the median was **0.3 FPS** (range 0.0–1.1). Median frame time was 3,317 ms and median copy time was 1,082 ms. No sample reached 6 FPS.

**B · Warm cache at 1920 × 1080.** Across 19 samples in 129.7 seconds, the median was **0.3 FPS** (range 0.2–4.9). Median frame time was 3,707 ms and median copy time was 947 ms. No sample reached 6 FPS.

**C · Half render scale at 1280 × 720.** Across 28 samples in 166.7 seconds, the median rose to **0.5 FPS** (range 0.2–11.3). Median frame time fell to 1,906 ms and median copy time fell to 626 ms. Only the first sample cleared either 6 or 10 FPS.

A sustained 10 FPS allows **100 ms per frame**. Even the best scene median was about **1.9 seconds per frame**, over 19 times that budget. Loading-screen samples around 30 FPS explain how the application could initially appear responsive. They typically involved only a handful of draws per frame. The warm-cache story window reached 6,069 draws per frame. [Telemetry](telemetry.csv)

## Test environment and measurement

**Mac.** Apple M4 Max, 14 CPU cores, 36 GB unified memory. Host inspection during report preparation showed macOS 27.2.1, build 26B131.

**Graphics path.** Local diagnostic build of VIctory, CrossOver 26.3, D3D12 host device. The launch configuration pointed to a D3DMetal package labeled 4.0b2. The D3D12 probe returned success.

**Source reference.** The retained VIctory checkout was at commit `44d4fffa2dda` during report preparation. The archives do not establish an exact binary-to-commit match.

**Tested input.** The loader identified the local Xbox-format input as `Series 1.0.2.1`. The results apply to that input and runtime combination. The archives do not independently establish the package's provenance.

**Cache and texture budget.** The first run already had some cache hits. Both retests reused the existing cache. All three logs report a 6,144 MiB host texture budget. Process memory and other GPU allocations can exceed that figure.

**Final run settings.** `VICTORY_SET=m5pro`, `VICTORY_SPILL_SHADERS=1`, `VICTORY_OUTPUT=1280x720`, `VICTORY_RENDER_SCALE=0.5`, `VICTORY_UPSCALER=6`, `VICTORY_GPU_BUDGET_MB=6144`. The preset name describes a software profile. The physical chip throughout was an M4 Max.

To reconstruct the scene window, locate the first opening of a `story000` resource, then the first host performance report at or above **100 draws per frame**. Include that report and every subsequent report. This rule gives 125 scene samples out of 278 total. It aligns the three runs to the same part of the opening sequence, although camera positions and observation lengths differ. Timestamps in the CSV and logs are UTC. [D3D12 probe and early launch errors](preflight.log) · [Telemetry](telemetry.csv)

## Run A — First visible story scene and final fault

The runtime opened `textures.rpf` and an opening-story archive named `story000_restofworld.rpf`. At 12:02:06 UTC, DirectStorage reported **522 requests completed in 0.3 seconds**. Five seconds later, a host report recorded **0.0 FPS, 56,960.6 ms/frame and 2,479 draws/frame**. The FPS value was printed to one decimal place. A subsequent pipeline record referenced **frame 14,192**. The read batch and the frame counter show progress through the loader and renderer. Neither measures visual correctness or rules out stalls elsewhere in the run. [Baseline log](baseline.log)

The operator recorded a title-bar reading of **0 FPS, 2,514.4 ms/frame and 1,962 draws/frame**, followed later by a red image with the credit *Written By Rupert Humphries*. The operator estimated roughly 6.5 seconds per frame during the credits. The archived runtime log contains no exact match for the 1,962-draw reading, and the retained window capture shows a later shot. These observations have a different source from the instrumented samples above.

The final window capture shows a character wearing number 15. The bright sky, building silhouettes and character are recognizable. Dark rectangles obscure much of the foreground. The final host sample recorded **12,090.9 ms/frame and 2,691 draws/frame** at 12:12:50 UTC. The log then recorded an unhandled `0xc0000005` while reading address zero. The retained image could therefore outlast the process's ability to produce new frames. [Final window capture](baseline-scene.jpg) · [Baseline log](baseline.log)

## Run B — Reusing the shader cache at 1080p

Before relaunch, the archived cache inventory counted **2,488 shader files**. The runtime loaded a **151,344-byte pipeline library**. It successfully reused **2,456 distinct shader hashes** and newly translated **71** over the full run. Of those new translations, **66** were recorded during the scene observation window. The shader directory contained **2,559 files** after the run. File counts and per-hash log counts were collected separately. [Warm-cache log](warm-cache.log) · [Shader counts](shader-counts.csv)

The loading artwork displayed correctly enough to recognize. The following story shot showed figures in a dark street scene. **Zero of 19 scene samples reached 10 FPS**, triggering the stop condition. The best sample was the first, at 4.9 FPS. The following sample took 4,174.8 ms and issued 6,069 draws per frame. Cache reuse worked, but it left the opening sequence far below the target. [Loading-screen capture](warm-loading.jpg) · [Story capture](warm-scene.jpg) · [Warm-cache log](warm-cache.log)

## Run C — Lower output resolution and render scale

The runtime logged a **1280 × 720** presented plane, a **0.5** render-scale setting and selection of upscaler **6**. Those settings imply a nominal **640 × 360** internal target. The archives contain no direct measurement of the main scene texture's dimensions. Preset, resolution and upscaler configuration changed together. This test cannot assign the improvement to any one setting. [Half-scale log](half-scale.log)

At 12:44:03 UTC, the first qualifying sample had **151 draws/frame**, **88.5 ms/frame** and **11.3 FPS**. About six seconds later the next sample had **3,837 draws/frame**, **1,538.5 ms/frame** and **0.6 FPS**. The other 26 samples stayed at or below 1.0 FPS. Median copy time fell from **947 ms to 626 ms**, about **34%**. The frames still took long enough that neither the 10 FPS goal nor the fallback 6 FPS goal was sustained. [Half-scale scene capture](half-scene.jpg) · [Half-scale log](half-scale.log)

![A character wearing number 15 stands in front of dark, blocky foreground geometry.](baseline-scene.jpg)

*Run A. The character and skyline are visible, with rectangular artifacts across the foreground.*

![Two figures appear in a dark street shot in the half-scale run.](half-scene.jpg)

*Run C. The half-scale configuration reached this street shot during the opening sequence.*

The captures show different points in the sequence. They document how far each test progressed. A pixel-for-pixel quality comparison would require matching the camera and frame.

## Shader failures and remaining uncertainty

The translator recorded these counts of distinct shader hashes in each run.

- **Baseline.** 59 cache hits and 2,400 new translations succeeded. Of the 19 failed compute shaders, 15 explicitly mentioned wave64.
- **Warm cache.** 2,456 cache hits and 71 new translations succeeded. The log recorded 19 failed compute shaders, including 15 that explicitly mentioned wave64.
- **Half scale.** 2,512 cache hits and 39 new translations succeeded. All 15 failed compute shaders explicitly mentioned wave64.

The runtime explicitly reports that draws depending on the failed pipelines are dropped. The errors include a lane mask read as data, a read that may differ between the two 32-lane halves of a wave, and a reduction across both halves. These diagnostics establish a limitation in the tested translator. A causal link to a particular black rectangle would require identifying the draw that produced that part of the image. [Shader counts](shader-counts.csv) · [Baseline shader diagnostics](baseline.log)

**What remains open.** The archives establish costly copy work, unsupported shaders, dropped draws and one late null-address fault. They do not identify a single cause of every stall or establish a permanent hardware limit. They also contain no controlled test isolating an Explorer launch, a network timeout, a zero-sized window or a change to the compositor. The diagnostic logs reached scene rendering, but the tests ended before verifying character movement, mission progression, or save and reload.

## Reading the baseline log

Four records locate the main events in the original log. Each short quotation below is an excerpt. [Read the records in context](baseline.log)

- **L00012 · Device ready.** `host D3D12 device ready`
- **L21573 · Compute shader failure.** “a wave reduction over both 32-lane halves (wave64 on a 32-lane host) is not supported”
- **L24293 · Storage batch.** `requests=522 seconds=0.3`
- **L39986 · Final fault.** `unhandled exception 0xc0000005` while reading address zero.

## Evidence and independent checks

- [All performance samples](telemetry.csv) include UTC time, FPS, frame time, copy time and volume from the runtime's `copies` counter, draw count, resource-open state and membership in the scene window. Sample medians give each periodic report equal weight. These figures do not represent a per-frame percentile or a time-weighted benchmark.
- [Baseline](baseline.log), [warm-cache](warm-cache.log) and [half-scale](half-scale.log) logs preserve every host FPS report and every recorded successful or failed shader translation from the three main archived runs, plus selected resource, display and fault records. The `L` prefix points to the original log line. ANSI colors were removed. The earlier device probe and launch errors appear in a [separate log](preflight.log).
- The window captures preserve the original 1272 × 714 raster dimensions. They were re-encoded to JPEG with image metadata removed. The title bar reflects the runtime's current sample at capture time.
- The three source archives passed checks against their internal SHA-256 manifests. [SHA256SUMS.txt](SHA256SUMS.txt) covers the files distributed with this report. The analysis used the existing archives and did not relaunch the game.

To recalculate the comparison from the bundled CSV on macOS, Linux, or Windows with Python 3, run the following from this directory.

```sh
python3 summarize.py
```

To verify the distributed files on macOS, run `shasum -a 256 -c SHA256SUMS.txt`.
