#!/bin/bash
render_hud_frame() {
    if [ "$(tput lines)" -lt 10 ]; then return; fi
    tput sc; tput civis

    # Đọc dữ liệu từ Core và Brain
    read -r DATA <<< $(python3 ~/.asa/asa_core.py 2>/dev/null)
    IFS='|' read -r P_ACC C_VEC R_CORE AI_CMD REASON CONF IS_FIX <<< "$DATA"

    # Màu sắc
    local CLR=$(tput el); local RST="\033[0m"
    local GOLD="\033[1;33m"; local CYAN="\033[1;36m"; local RED="\033[1;31m"; local PINK="\033[1;35m"

    # LOGIC HIỂN THỊ THÔNG MINH
    local CMD_DISP=$AI_CMD
    local STATUS_ICON="🔮"
    local STATUS_COLOR=$CYAN
    
    # Lưu lệnh vào file gợi ý để alias 'y' đọc
    echo "$AI_CMD" > ~/.asa/current_suggestion

    if [ "$IS_FIX" == "true" ] || [ "$IS_FIX" == "True" ]; then
        STATUS_ICON="🚑"
        STATUS_COLOR=$PINK
        REASON="${RED}ERROR: ${REASON}${RST}"
        # Nhấp nháy dòng lệnh gợi ý
        CMD_DISP="${PINK}${AI_CMD}${RST}"
    else
        CMD_DISP="${CYAN}${AI_CMD}${RST}"
    fi

    # Render
    tput cup 0 0
    echo -ne "${CLR}${GOLD}  ▲  ${RST} ${CYAN}[P-ACC: ${P_ACC}%]${RST}   ${STATUS_COLOR}:: ASA SYSTEM ACTIVE ::${RST}"
    tput cup 1 0
    echo -ne "${CLR}${GOLD} ◢◎◣ ${RST} ${STATUS_COLOR}${STATUS_ICON} SUGGEST:${RST} ${CMD_DISP}"
    tput cup 2 0
    echo -ne "${CLR}${GOLD} ▔▼▔ ${RST} ${GOLD}[R-CORE: ${R_CORE}%]${RST}   👉 ${REASON}"

    tput cnorm; tput rc
}
export PROMPT_COMMAND="render_hud_frame; $PROMPT_COMMAND"
