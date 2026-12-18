#!/usr/bin/bash
# ROS-T003. Explicit local status probes only. Never record speech or run a model.
set -uo pipefail
export PATH=/usr/bin
cd -- "$(dirname -- "${BASH_SOURCE[0]}")" || exit 2
# Optional local data. Never source the file as shell code.
local_checks=()
if [[ -f probe.local && ! -L probe.local ]]; then
    mapfile -t local_checks < probe.local
fi
timer() {
    [[ $1 =~ ^[a-zA-Z0-9_.@-]+\.timer$ ]] && timeout 4 systemctl --user is-active --quiet -- "$1"
}
external_mount() {
    [[ $1 == /* ]] && mountpoint -q -- "$1"
}
unknown=0
printf 'trace\ttime\tcapability\tprobe\tresult\n'
stamp=$(date -Is)
check() {
    local id=$1 name=$2 result
    shift 2
    if "$@" >/dev/null 2>&1; then
        result=observed
    else
        result=unconfirmed
        unknown=1
    fi
    printf 'ROS-T003\t%s\t%s\t%s\t%s\n' "$stamp" "$id" "$name" "$result"
}
api() {
    curl -q --noproxy '*' -fsS --max-time 3 "http://127.0.0.1:$1" | jq -e "$2"
}
check C01 cpu-info test -r /proc/cpuinfo
check C01 gpu-query timeout 4 nvidia-smi --query-gpu=name --format=csv
check C02 hex-selected grep -Fxq hex "$HOME/.config/omarchy/defaults/dictation"
check C02 hex-control timeout 4 hex status --json
check C03 compositor timeout 4 hyprctl version
check C04 ollama-service timeout 4 systemctl is-active --quiet ollama.service
check C04 ollama-catalog api 11434/api/tags '.models | type == "array"'
check C04 ollama-review-model api 11434/api/tags 'any(.models[]; .name=="qwen3.5:2b")'
check C04 ollama-iic-model api 11434/api/tags 'any(.models[]; .name=="qwen3.5:9b")'
check C05 colibri-catalog api 8000/v1/models 'any(.data[]; .id=="flint-colibri")'
check C05 colibri-ui curl -q --noproxy '*' -fsS --max-time 3 http://127.0.0.1:8791/
check C06 hermes-service timeout 4 systemctl --user is-active --quiet hermes-gateway.service
check C07 trace-search rg -q '^## ROS-T006$' PROTOCOL.md
check C07 sqlite-fts sqlite3 :memory: 'CREATE VIRTUAL TABLE docs USING fts5(body);'
check C08 navigation python3 -B links.py --check
check C09 shell bash --noprofile --norc -c 'test "$((6*7))" = 42'
check C10 review-timer timer "${local_checks[0]:-}"
check C10 cards-timer timer "${local_checks[1]:-}"
check C11 reminder-timer timer "${local_checks[2]:-}"
check C11 external-mount external_mount "${local_checks[3]:-}"
exit "$unknown"
