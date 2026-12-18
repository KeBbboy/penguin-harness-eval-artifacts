#!/bin/bash
rm -f /logs/verifier/reward.json /logs/verifier/reward.txt /logs/verifier/score-record.json \
  /logs/verifier/grader-stdout.txt /logs/verifier/grader-stderr.txt /logs/verifier/grader-report.json
python3 /tests/score.py --answer /app/answer.json \
  --eval-dir /tests/task_group/train_tasks/005/eval \
  --score-json /tests/score.json --logs /logs/verifier
if [ ! -s /logs/verifier/reward.json ]; then
  echo '{"answer_status": "grader_error", "detail": "score.py wrote no reward.json"}' > /logs/verifier/score-record.json
  echo '{}' > /logs/verifier/reward.json
fi
