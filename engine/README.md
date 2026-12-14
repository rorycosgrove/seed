# SEED · One observation

Run from the root of the repository with [uv](https://docs.astral.sh/uv/).

    uv run engine/seed.py --open

The coordinator serves http://127.0.0.1:8765 and keeps working while the terminal stays open. Stop with Ctrl+C. It stores data in ~/.seed/desk.json. Run one coordinator per data directory. Back up this file with the server stopped.

## What it asks

One optional question about an outcome you personally observed. Pick a topic or skip. A response ends the session unless you request another. No one is asked to look up a fact, moderate a queue or troubleshoot a model.

For example, changing the angle of a dustpan and growing shorter carrots in stony ground are both candidates for changing a path around a fixed obstruction. One report about sweeping cannot prove a claim about roots. The graph keeps evidence on the original case. A negative result flags a boundary worth investigating on its candidate links.

## Where the work happens

- Six starter cards paraphrase Stack Exchange answers. Each links to its author, answer and applicable CC BY-SA licence after answering. Full source IDs are in start.json. The earlier illustrative graph is separate.
- On startup and every ten minutes the coordinator rotates through five Stack Exchange communities. It imports selected question titles and references to accepted answers even if Ollama is unavailable. Unscreened imports are accessible in the graph export, never in the card queue.
- With Ollama running, a local chat model extracts a proposed mechanism, prerequisites, risk and possible test, then checks whether the question needs personal experience. It may add a new mechanism. Identical mechanism IDs across domains produce candidate links. These are speculative matches. The second pass uses the same model and can make the same mistakes.
- The least sampled cross-domain cases come first. Four unanimous responses or eight total pause a case. These are attention limits only. No causal claim, population estimate or independent identity verification follows from these counts.
- Skips are session only. A random browser token stored in local storage is hashed on the server for deduplication. Replacing browser storage permits repeat responses. Graph export contains aggregate responses and public source attribution, without tokens. Only people using the same coordinator share counts. There is no public relay.

## Settings

Set SEED_MODEL to an installed Ollama chat model to override automatic selection. For example in PowerShell, use `$env:SEED_MODEL='gemma:2b'` if installed. Only public text goes to the model. OLLAMA_URL defaults to http://127.0.0.1:11434. Set SEED_OFFLINE=1 to disable all external calls. SEED_HOME, SEED_PORT and SEED_INTERVAL (seconds, minimum 120) override defaults. SEED_BIND defaults to loopback. Use a private trusted network only for device sharing. There is no authentication or TLS.

## Checks

    uv run --with jsonschema engine/test_seed.py
    uv run --with jsonschema model/test_model.py

The ingestion test substitutes controlled API and model responses. To inspect actual work, open Download graph and check imported records, hypotheses and candidate transfers.
