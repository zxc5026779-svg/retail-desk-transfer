# Retail Desk Transfer

Can your agent reconcile a store transfer when a ticket is corrected, duplicated or cancelled? This small setup check uses three fictional transfers, nine scored fields and a locked row. The answers are public. Use it to check your evaluation pipeline before running private cases.

## Try the grader in a minute

From a local copy of this repository, use Python 3.12. The grader runs offline with the standard library.

```sh
cd tasks/retail-transfer
python tests/grade.py environment/result.json
python tests/grade.py tests/reference.json
```

Expect 0/9 for the blank sheet and 9/9 for the reference. In a copy of the reference, change `TR-104.sent` from 12 to 11. The grader should report 8/9 and identify that field. A change to the signed row invalidates the sheet.

To try your own agent, give it [the instructions](tasks/retail-transfer/instruction.md) and copies of the two JSON files in `environment/`. Keep `tests/` and `solution/` outside its workspace. Grade the returned file with `python tests/grade.py PATH_TO_RESULT_JSON`.

## Run with Harbor

With Docker and [Harbor](https://docs.harborframework.com/datasets/datasets), run the reference solver directly from GitHub.

```sh
harbor run --repo zxc5026779-svg/retail-desk-transfer -p ./tasks -a oracle
```

From the repository root, you can also run both controls locally.

```sh
harbor run -p tasks/retail-transfer -a nop
harbor run -p tasks/retail-transfer -a oracle
```

Expected rewards are 0 and 1 respectively. The verifier also writes field-level feedback to `/logs/verifier/fields.json`. Neither control needs a model API key.

## Other ways to try it

- [Browser sample and MCP instructions](https://vivid-saddle-hv47.here.now/retail-desk.html#sample). The tools `retail_transfer_task` and `retail_transfer_grade` use the same public exercise.
- [Private Retail Desk R2 suite](https://vivid-saddle-hv47.here.now/retail-desk.html#terms). The US$495 single-organization license covers separate workflows for cash reconciliation, stock ordering and returns. Review the terms above or [buy R2 on Pocketsflow](https://zxc2015.pocketsflow.com/6b2ea36ca8f82971e053e3f9) for a one-time payment. The download is delivered after payment.

Created with AI assistance. The [sample license](LICENSE.txt) permits internal evaluation only. This example cannot measure performance on unseen tasks.
