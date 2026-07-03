#!/bin/bash
#
# Runs inside the SHARED environment image (environment/Dockerfile). pytest and
# pytest-json-ctrf are baked into that image, so do NOT install anything here.
# Harbor overlays tests/ at /tests only at verify time, so the reference logic
# in test_outputs.py never ships in the agent's environment.
# --ctrf writes the standard JSON report; write 1/0 to /logs/verifier/reward.txt.
pytest --ctrf /logs/verifier/ctrf.json /tests/test_outputs.py -rA

if [ $? -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
