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
- Contract: 0xCd4459BcF40A6Af6EBED155f48fEa6EdDb75a183 on GenLayer Studio chain 61999
- Explorer: https://explorer-studio.genlayer.com/address/0xCd4459BcF40A6Af6EBED155f48fEa6EdDb75a183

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

Quote validation redeploy: contract 0xCd4459BcF40A6Af6EBED155f48fEa6EdDb75a183,
deploy tx 0x6e25e5705b14b772b40cdc686883bb425c32e26ad9988cecf4e3dbd1cdf6be66.
Three seeded resolutions verified by live read: OrbitSat NO, Harbor
Film Award INVALID, Aurora City Marathon YES, with quotes present as
literal substrings of their criteria and outcome pages. The first
marathon seed attempt did not store and was retried successfully.
