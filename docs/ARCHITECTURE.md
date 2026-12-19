# Architecture

Prediction Resolution Oracle is one Intelligent Contract plus a static
demo that reads it live.

## Flow

1. Anyone calls `resolve_market` with a market name, one yes or no
   question, a resolution criteria URL, and an outcome evidence URL.
2. The leader validator fetches both pages with `gl.nondet.web.get`.
3. An LLM inside the contract applies the criteria exactly as written,
   including deadline, threshold, named source, and invalid conditions,
   and must quote one exact phrase from each page.
4. Every validator repeats the fetch and judgement independently.
   Consensus requires the same outcome, YES, NO, or INVALID, and
   confidence within 20 points.
5. Outcome, confidence, reasoning, and both quotes are stored on chain
   and rendered by the demo through a live `get_all_resolutions` read.

## Why this needs GenLayer

The answer to a prediction question lives in real world reporting, not
in on chain data. A deterministic contract cannot read a race result,
a launch update, or a festival statement and reason about whether the
written criteria were met. Nondeterministic web reading plus LLM
judgement, settled by validator consensus, is exactly the GenLayer
pattern, and the stored reasoning makes every resolution auditable.

## Guardrails

- Both pages and the question are treated as untrusted data. The prompt
  ignores instructions embedded in them, which blocks prompt injection
  through a crafted criteria or outcome page.
- Quotes must be exact phrases from the fetched pages, never invented.
- Outcome and confidence are validated in contract code before storage.
- The contract holds no funds, pays nothing itself, and has no admin.
- Testnet only, zero cost, no private key needed to read resolutions.

## Quote validation guardrail

The leader rejects padded quotes outright: a quote whose original form differs from its stripped form, with surrounding space, tab, or newline, fails. Valid quotes are nonempty, unpadded,
at most 240 characters, never truncated, and present as a literal
substring of the exact page text it fetched. Validators do not trust
the leader quotes. Each validator independently fetches the
criteria and outcome pages and checks criteria_quote and outcome_quote against its own fetched text before
applying the existing verdict agreement check. A quote absent from
the corresponding fetched page makes the validator return false, so
unsupported quotes cannot reach storage as exact evidence.
