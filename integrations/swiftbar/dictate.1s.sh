#!/bin/zsh
# <xbar.title>dictate</xbar.title>
# <xbar.desc>State of local push-to-talk dictation, refreshed every second.</xbar.desc>
# SwiftBar plugin: symlink it into the SwiftBar plugin folder (scripts/install.sh does it).
dictate=${DICTATE_BIN:-$HOME/.local/bin/dictate}  # SwiftBar runs plugins with a minimal PATH
line=$($dictate status)
case $line in
  *"is off"*) icon="⚫" ;;
  *recording*) icon="🔴" ;;
  *loading*|*transcribing*|*starting*) icon="🟡" ;;
  *) icon="⚪" ;;
esac
echo "$icon"
echo "---"
echo "$line"
if [[ $line == *"is off"* ]]; then
  echo "Start | bash=$dictate param1=on terminal=false refresh=true"
else
  echo "Stop | bash=$dictate param1=off terminal=false refresh=true"
fi
