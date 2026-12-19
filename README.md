# Prediction Resolution Oracle for GenLayer

Built by gracetyn.

Prediction markets live or die on resolution. The hard part is not
taking bets, it is deciding what actually happened against the exact
words of the market criteria. This oracle does that decision inside a
GenLayer Intelligent Contract.

## How it works

Anyone calls `resolve_market` with four inputs: a market name, one yes
or no question, the public resolution criteria page, and the public
outcome evidence page.

1. Validators independently fetch both pages with `gl.nondet.web.get`.
2. An LLM inside the contract applies the criteria exactly as written,
   including deadline, threshold, named source, and invalid conditions.
3. It must quote one exact phrase from each page as evidence.
4. Validators must agree on YES, NO, or INVALID, with confidence
   within 20 points, before anything is stored.
5. Outcome, confidence, reasoning, and both quotes live on chain and
   the demo renders them through a live contract read.

## Why this is a GenLayer use case

A deterministic contract cannot read a race result, a launch update,
or a festival cancellation statement and reason about whether written
criteria were met. That judgement over messy real world reporting is
nondeterministic by nature. GenLayer validators each fetch the same
evidence, judge it with an LLM, and settle the outcome by consensus,
with the reasoning anchored on chain for anyone to audit. This is the
core Intelligent Contract pattern, not a registry with AI decoration.

## Guardrails

- Criteria page, outcome page, and question are untrusted data. The
  prompt ignores instructions embedded in them, blocking prompt
  injection through crafted pages.
- Quotes must be exact phrases from the fetched pages.
- Outcome and confidence are validated in contract code.
- The contract holds no funds, pays nothing itself, and has no admin.
- Testnet only, zero cost, reading resolutions needs no private key.

## Quote validation

Steward review on 19 December 2026 found a padded quote flaw in the
previous version: quotes were checked after stripping whitespace, so a
quote with surrounding space, tab, or newline could be accepted even
though that padded form is not a literal substring of its source page.
That is fixed and redeployed. The leader now rejects any quote whose
original form differs from its stripped form. criteria_quote and outcome_quote must be
nonempty, at most 240 characters, unpadded, and literal substrings of
the corresponding fetched criteria and outcome pages, with no truncation. Every
validator independently refetches the pages and applies the same
unpadded literal check before verdict or payout agreement. Only the
exact validated quote is stored and displayed. Padded quotes are
rejected outright, never normalized. Local proof:
`python3 tests/test_quote_validation.py`.

## Live evidence

- Demo: https://commandku.github.io/prediction-resolution-oracle-genlayer/
- Contract: 0x82E488020ad45593A8175177f08d219569989f27 on GenLayer Studio chain 61999
- Explorer: https://explorer-studio.genlayer.com/address/0x82E488020ad45593A8175177f08d219569989f27
- Seeded resolutions: marathon winning time YES, satellite launch
  postponed past deadline NO, cancelled festival award INVALID.

## Repository layout

- `prediction_resolution_oracle.py`, the Intelligent Contract.
- `index.html` plus `assets/`, the live demo and payload builder.
- `examples/`, seeded market fixtures and expected outcomes.
- `docs/ARCHITECTURE.md`, flow and guardrail notes.
- `tests/`, local checks for header, AI surface, and fixtures.

Built by gracetyn.
