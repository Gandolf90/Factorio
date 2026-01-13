#!/bin/bash
set -e
set -x  # <-- Debug, zeigt jeden Befehl

echo "GITLAB_USER_NAME: $GITLAB_USER_NAME"
echo "CI_COMMIT_REF_NAME: $CI_COMMIT_REF_NAME"
echo "CI_COMMIT_MESSAGE: $CI_COMMIT_MESSAGE"
echo "TELEGRAM_BOT_TOKEN: $TELEGRAM_BOT_TOKEN"
echo "TELEGRAM_CHAT_ID: $TELEGRAM_CHAT_ID"

CHANGES=$(git --no-pager show -1 --stat --oneline || echo "Could not get changes")
echo "CHANGES: $CHANGES"

MESSAGE="New commit by ${GITLAB_USER_NAME} on ${CI_COMMIT_REF_NAME}: ${CI_COMMIT_MESSAGE}. Changes: ${CHANGES}"
echo "MESSAGE: $MESSAGE"

curl -v -s -X POST "https://api.telegram.org/bot${TELEGRAM_BOT_TOKEN}/sendMessage" \
  --data-urlencode "chat_id=${TELEGRAM_CHAT_ID}" \
  --data-urlencode "text=${MESSAGE}" || echo "Curl failed"