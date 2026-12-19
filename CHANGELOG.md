# Changelog

## 0.1.2

Padded quote steward fix, 19 December 2026. The previous version
checked quotes after stripping whitespace, so a padded quote could
pass even though its padded form was absent from the source page.
Leader and validators now reject any quote with surrounding space,
tab, or newline outright, before agreement checks. Quotes must be
nonempty, unpadded, at most 240 characters, and literal substrings
of the fetched pages. Added tests proving padded quotes are rejected
by leader and validator, exact quotes pass, and absent quotes fail.
Redeployed to Studio 61999 at 0x82E488020ad45593A8175177f08d219569989f27 and reseeded.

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
