#!/bin/bash
set -e
set -x

# Token & Chat sauber trimmen
BOT_TOKEN=$(echo "$TELEGRAM_BOT_TOKEN" | tr -d '\n')
CHAT_ID=$(echo "$TELEGRAM_CHAT_ID" | tr -d '\n')

# Git Changes
CHANGES=$(git --no-pager show -1 --stat --oneline || echo "Could not get changes")

# Message kompakt
MESSAGE="New commit by ${GITLAB_USER_NAME} on ${CI_COMMIT_REF_NAME}: ${CI_COMMIT_MESSAGE}. Changes: $(echo "$CHANGES" | tr '\n' ' | ')"

# Telegram senden
curl -s -X POST "https://api.telegram.org/bot${BOT_TOKEN}/sendMessage" \
  --data-urlencode "chat_id=${CHAT_ID}" \
  --data-urlencode "text=${MESSAGE}" || echo "Curl failed"