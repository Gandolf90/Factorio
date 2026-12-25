#!/bin/bash
set -e

BOT_TOKEN=$(echo "$TELEGRAM_BOT_TOKEN" | tr -d '\n')
CHAT_ID=$(echo "$TELEGRAM_CHAT_ID" | tr -d '\n')

CHANGES=$(git --no-pager show -1 --stat --oneline || echo "Could not get changes")

MESSAGE="📦 *Neuer Commit*
👤 *Autor:* $(git log -1 --format=%an)
🌿 *Branch:* ${CI_COMMIT_REF_NAME}
📝 *Message:* ${CI_COMMIT_MESSAGE}

📂 *Changes:*
\`\`\`
${CHANGES}
\`\`\`

🔗 https://github.com/Gandolf90/Factorio/commit/${CI_COMMIT_SHA}"

curl -s -X POST "https://api.telegram.org/bot${BOT_TOKEN}/sendMessage" \
  --data-urlencode "chat_id=${CHAT_ID}" \
  --data-urlencode "text=${MESSAGE}" \
  -d "parse_mode=Markdown" || echo "Curl failed"