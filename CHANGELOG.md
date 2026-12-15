# Changelog

## 0.1.1

Quote validation steward fix. Leader quotes must now be nonempty
literal substrings of the corresponding fetched pages, at most 240
characters and never truncated. Validators independently fetch both
pages and reject leader quotes absent from their fetched text, in
addition to verdict agreement. Added tests proving invented quotes
are rejected and exact quotes accepted.

## v0.1.0

- Prediction Resolution Oracle contract on GenLayer Studio chain 61999.
- Validators fetch criteria and outcome pages, LLM settles YES, NO, or
  INVALID with confidence, reasoning, and exact quotes on chain.
- Live demo reading stored resolutions, payload builder for new markets.
- Three seeded resolutions covering YES, NO, and INVALID.
