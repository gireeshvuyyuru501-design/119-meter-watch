# 119 · Meter Watch

Flags unusual meter readings by comparing each new value with the historical median and median absolute deviation.

**Author** [Girish Vuyyuru](https://github.com/gireeshvuyyuru501-design) · [GitHub repository](https://github.com/gireeshvuyyuru501-design/119-meter-watch) · [MIT license](LICENSE)

## Tools and verification

- Python 3.10+ and its standard HTTP server for local analysis
- HTML, CSS and JavaScript for the browser interface
- Python unittest and Playwright for automated checks
- Optional Ollama summaries with `qwen2.5:3b`. Verification used a mock. The ranking runs independently of Ollama.

## Screenshots

| [Sample input](example.json) | [Second scenario](scenario.json) |
| --- | --- |
| [![119 · Meter Watch sample results](demo.png)](demo.png) | [![119 · Meter Watch results after changing inputs](scenario.png)](scenario.png) |

## Business problem
Facilities teams need a consistent way to identify unusual meter readings among several synthetic equipment signals.

## Solution
The app compares readings against prior observations and ranks meters that merit a second look.

## Architecture
Browser interface → local Python HTTP handler → Meter Watch engine → ranked JSON response.

## Run
Use Python 3.10+ with no package installation. From this directory run `python -m unittest -v`, then `python app.py`. Open http://127.0.0.1:8127 and stop with Ctrl+C before switching projects.

## Walkthrough
Edit the synthetic JSON in the left panel and rerun. The default leading row is **Chiller B** at 100 on a 0–100 scale (Deviation index). Change one input and inspect the underlying evidence. Export the results for review.

## Implementation
Modified z-score using median absolute deviation on prior readings. Scale saturates at five deviations. See [engine.py](engine.py) and [sample input](example.json). Browser → local Python HTTP handler → analysis → ranked JSON. POST /run accepts the example schema. Optional POST /brief sends the computed rows to local Ollama qwen2.5:3b with a 2048-token context and 180-second timeout. Generated text never changes the ranking.

## Boundaries
Flat baselines require manual review. Seasonality is not modeled. Use synthetic inputs only. No authentication, persistence, or automatic business actions. Review generated text against the numbers. Before rollout, evaluate on held-out examples with domain owners and add access controls.

## Second run
Paste [scenario.json](scenario.json) into the input panel and select Run analysis.
