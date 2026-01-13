#!/bin/bash
set -e
set -x

BOT_TOKEN=$(echo "$TELEGRAM_BOT_TOKEN" | tr -d '\n')
CHAT_ID=$(echo "$TELEGRAM_CHAT_ID" | tr -d '\n')

CHANGES=$(git --no-pager show -1 --stat --oneline || echo "Could not get changes")

MESSAGE="📦 *Neuer Commit*
👤 *Autor:* ${GITLAB_USER_NAME}
🌿 *Branch:* ${CI_COMMIT_REF_NAME}
📝 *Message:* ${CI_COMMIT_MESSAGE}

📂 *Changes:*
\`\`\`
${CHANGES}
\`\`\`

🔗 https://gitlab.koenig.ipv64.net/${CI_PROJECT_PATH}/-/commit/${CI_COMMIT_SHA}"

curl -s -X POST "https://api.telegram.org/bot${BOT_TOKEN}/sendMessage" \
  --data-urlencode "chat_id=${CHAT_ID}" \
  --data-urlencode "text=${MESSAGE}" \
  -d "parse_mode=Markdown" || echo "Curl failed"