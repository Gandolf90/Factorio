#!/bin/bash
set -e

# Git Changes holen
CHANGES=$(git --no-pager show -1 --stat --oneline || echo "Could not get changes")

# Message bauen
MESSAGE="New commit by ${GITLAB_USER_NAME} on ${CI_COMMIT_REF_NAME}: ${CI_COMMIT_MESSAGE}. Changes: ${CHANGES}"

# Telegram senden
curl -s -X POST "https://api.telegram.org/bot${TELEGRAM_BOT_TOKEN}/sendMessage" \
  --data-urlencode "chat_id=${TELEGRAM_CHAT_ID}" \
  --data-urlencode "text=${MESSAGE}"
