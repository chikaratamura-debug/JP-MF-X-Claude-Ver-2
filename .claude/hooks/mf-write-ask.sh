#!/bin/sh
# MF の書き込みはすべて確認制にする。
# MF の接続（mfc_ca_* / mfc_admin_*）のツールのうち、読むだけのもの
# （名前が get / list / search で始まるもの、currentOffice）以外は、
# 必ず「確認（ask）」にする。名前の分からない新しい機能も確認に回る（安全側）。
# 対象: settings.json の matcher "mcp__mfc_.*"

payload=$(cat)

tool=$(printf '%s' "$payload" | tr -d '\r\n' \
  | sed -n 's/.*"tool_name"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p')

# MF のツール名: mcp__<接続名>__mfc_ca_<機能> / mcp__<接続名>__mfc_admin_<機能>
func=$(printf '%s' "$tool" | sed -n 's/^mcp__mfc_[A-Za-z0-9_]*__mfc_\(ca\|admin\)_//p')

case "$func" in
  get*|list*|search*|currentOffice)
    exit 0 ;;   # 読むだけ: 通常どおり
esac

# それ以外（書き込み・削除・不明・名前が読めない）は確認に回す
printf '%s\n' '{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"ask","permissionDecisionReason":"MF への書き込みの可能性がある機能のため、確認が必要です"}}'
exit 0
