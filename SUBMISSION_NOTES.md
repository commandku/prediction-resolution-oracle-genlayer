# Submission draft, not yet submitted, waiting user approval

Built by gracetyn.

Title: Prediction Resolution Oracle for GenLayer

Category: Intelligent Contracts, remaining weekly slot.

Description: Prediction Resolution Oracle resolves prediction market
questions with AI inside the contract. Validators fetch the written
resolution criteria page and the outcome evidence page, an LLM applies
deadlines, thresholds, named sources, and invalid conditions exactly
as written, and consensus settles YES, NO, or INVALID with a
confidence score, reasoning, and exact quotes from both pages stored
on chain. Three seeded live resolutions cover a marathon result under
the threshold, a satellite launch postponed past its deadline, and a
cancelled festival award that the criteria define as invalid. The live
demo renders every resolution and prepares new market payloads.
Built by gracetyn.

Evidence:
- Repo: https://github.com/commandku/prediction-resolution-oracle-genlayer
- Demo: https://commandku.github.io/prediction-resolution-oracle-genlayer/
- Contract: 0x82E488020ad45593A8175177f08d219569989f27 on GenLayer Studio chain 61999
- Explorer: https://explorer-studio.genlayer.com/address/0x82E488020ad45593A8175177f08d219569989f27

Points rationale: prediction resolution is a flagship GenLayer use
case that a deterministic chain cannot do. The AI judgement is the
product itself, visible in the contract, the seeded reasoning, and the
live demo. Comparable accepted work from this builder scored 120 and
200 points.

Quote validation update: steward review correctly identified that a
nonempty invented quote could previously be stored. The contract now
requires criteria_quote and outcome_quote to be nonempty literal substrings of the
corresponding fetched criteria and outcome pages, at most 240 characters with no
truncation. Validators independently fetch both pages and reject any
leader quote absent from their fetched text, in addition to verdict
agreement. Tests in tests/test_quote_validation.py prove invented
quotes are rejected in leader and validator checks and exact quotes
are accepted. Built by gracetyn.

Earlier quote validation redeploy, now superseded by the padded quote redeploy below: contract 0xCd4459BcF40A6Af6EBED155f48fEa6EdDb75a183,
deploy tx 0x6e25e5705b14b772b40cdc686883bb425c32e26ad9988cecf4e3dbd1cdf6be66.
Three seeded resolutions verified by live read: OrbitSat NO, Harbor
Film Award INVALID, Aurora City Marathon YES, with quotes present as
literal substrings of their criteria and outcome pages. The first
marathon seed attempt did not store and was retried successfully.

Padded quote redeploy, 19 December 2026: steward feedback showed the
previous version checked quotes after stripping whitespace, so a
quote with surrounding whitespace could be accepted and shown as
exact evidence even though the padded form was absent from its
source. Fixed in leader and validator: padded quotes are rejected
outright before agreement checks, quotes must be nonempty, unpadded,
at most 240 characters, and literal substrings of the fetched pages,
and only the exact validated quote is stored. Tests prove padded
quotes fail in leader and validator checks, exact quotes pass, and
absent quotes fail. Unit tests, direct mode tests, and GenVM lint
pass. New contract 0x82E488020ad45593A8175177f08d219569989f27 on GenLayer Studio chain 61999,
deploy tx 0x84d8b5f2e8f69716a78a4463351c000f20e5233993d231b5bc292331232aecfd. Three seeded resolutions verified by live read: OrbitSat-1 NO confidence 96 (tx 0xe0bb8cc0b3349c24b44fe500592fd934d44579fd1902d2e412a7b3e45c296148), Harbor Film Award INVALID confidence 100 (tx 0x8ece32a59bfc3163fc8b8185737f7dae687aa9e368bc5825582d3b959040856a), Aurora City Marathon YES confidence 100 (tx 0x8daa4e0c2b29a377001a5f1c4f872f905faa2e717ffc9319853c1061e1f60207). Every stored quote was
verified live as unpadded and a literal substring of its evidence
page fetched fresh. Previous contract 0xCd4459BcF40A6Af6EBED155f48fEa6EdDb75a183 is superseded.
Built by gracetyn.
