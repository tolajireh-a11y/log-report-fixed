# dynamo/log-report (fixed Terminal-Bench 2 / Harbor task)

Parse an Apache-style access log into a small JSON summary report.

## Layout
- `log-report/instruction.md` - the task instruction (unambiguous, matches the verifier)
- `log-report/task.toml` - task config (artifacts array, pinned digest env, metadata)
- `log-report/environment/` - Dockerfile (pinned by @sha256) + access.log input
- `log-report/tests/` - test_outputs.py (grades values) + test.sh (ctrf + reward)
- `log-report/solution/` - reference oracle (solve.py / solve.sh)

## Validation
- oracle: reward 1, 4/4 tests pass
- nop agent: reward 0, 0/4 tests pass
- bugged solver (wrong count): reward 0, test_total_requests fails
