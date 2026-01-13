#!/bin/bash
set -e
set -x

BOT_TOKEN=$(echo "$TELEGRAM_BOT_TOKEN" | tr -d '\n')
CHAT_ID=$(echo "$TELEGRAM_CHAT_ID" | tr -d '\n')

# Git Changes
CHANGES=$(git --no-pager show -1 --stat --oneline || echo "Could not get changes")

# Nachricht hübsch formatieren
MESSAGE="📦 *Neuer Commit*\n\
👤 *Autor:* ${GITLAB_USER_NAME}\n\
🌿 *Branch:* ${CI_COMMIT_REF_NAME}\n\
📝 *Message:* ${CI_COMMIT_MESSAGE}\n\n\
📂 *Changes:*\n\`\`\`\n${CHANGES}\n\`\`\`\n\
🔗 https://gitlab.com/${CI_PROJECT_PATH}/-/commit/${CI_COMMIT_SHA}"

# Telegram senden (Markdown)
curl -s -X POST "https://api.telegram.org/bot${BOT_TOKEN}/sendMessage" \
  --data-urlencode "chat_id=${CHAT_ID}" \
  --data-urlencode "text=${MESSAGE}" \
  -d "parse_mode=Markdown" || echo "Curl failed"