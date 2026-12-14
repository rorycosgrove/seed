# SEED problem graph · 0.1

[Read the examples](example.json) · [Inspect the schema](schema.json)

Start with one question. **What has to be true for a fix to travel?**

| From | To | What might travel | What could break |
| --- | --- | --- | --- |
| Bus connections | Surplus bread | Warn before the last decision | A collection may be cancelled entirely |
| Museum conservation | Audio design | Show exposure history | Different dose calculations |
| Motorway ramps | Software retries | Spread clustered demand | Clients may lack a shared controller |
| Beach lighting | Vessel lighting | Audit from the observer's viewpoint | Different viewing angles |
| Museum conservation | Beach lighting | Annual light budget (rejected) | Direction and timing disappear |

These are constructed cases. Source links establish background only. No trial here was run. The records describe ideas independently of the standalone HTML journal.

## Add a case

1. Choose a stable lowercase ID. Keep the ID when wording changes. Give each record a kind, text and origin. Origin identifies who wrote the record. Use evidence records for underlying sources.
2. Add a domain or reuse an existing one. Record the problem, context and goal. Multiple domains are allowed. Stop here if the cause is unknown.
3. Link a possible explanation to a reusable pattern through a hypothesis. Include a prediction and what would make you reconsider. Add alternative hypotheses as peers.
4. A fix describes a reusable principle. A proposal applies it in context. List assumptions and attach risks, mitigations and stop conditions.
5. A transfer links two proposals. State the common structure, a difference and a check. Missing assessment means unreviewed. Preserve rejected analogies.
6. Specify the measure, units, direction and comparison before a trial. Add separate results with limitations. Use evidence to support or challenge individual claims. A before/after change alone cannot establish cause.

## Compatibility

Use a separate graph for field work. Never relabel this example as field data. Treat IDs as local to each graph and remap collisions when merging. Use extensions with namespaced keys for experimental fields. Promote new shared meanings through a version change and migration. No database or fixed domain taxonomy is required.

## Validate from the repository root

```sh
uv run model/validate.py model/example.json
uv run --with jsonschema model/test_model.py
```

JSON Schema checks record shape. The Python validator also checks duplicate keys on file load, link targets, types and direct self-links. It cannot verify truth or judge whether an analogy is sound.
