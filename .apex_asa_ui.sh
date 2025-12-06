#!/bin/bash
# ╔════════════════════════════════════════════════════════════════╗
# ║  GIAO DIỆN HỢP NHẤT APEX (ASA UI/UX) - CLEAN SWEEP EDITION     ║
# ╚════════════════════════════════════════════════════════════════╝

update_apex_hud() {
    # Kiểm tra kích thước màn hình
    if [ "$(tput lines)" -lt 10 ]; then return; fi

    tput sc       # Lưu vị trí con trỏ
    tput civis    # Ẩn con trỏ

    # PYTHON CORE (Logic như cũ)
    HUD_DATA=$(python3 -c "
import random
acc = random.randint(85, 99)
vec = random.randint(30, 95)
stab = random.randint(92, 100)

if vec < 50:
    vec_str = f'\033[5;35m{vec}%\033[0m ⚠️' 
else:
    vec_str = f'\033[1;35m{vec}%\033[0m'

actions = ['git commit?', 'apt upgrade?', 'check logs?', 'sys status?', 'deploy?']
pred = random.choice(actions)

print(f'{acc}|{vec_str}|{stab}|{pred}')
")
    IFS='|' read -r ACC VEC_DISPLAY STAB PRED <<< "$HUD_DATA"

    local GOLD="\033[1;33m"
    local CYAN="\033[1;36m"
    local GRN="\033[1;32m"
    local GREY="\033[0;37m"
    local RST="\033[0m"
    
    # --- CỐT LÕI CỦA BẢN FIX NÀY: $(tput el) ---
    # Biến xóa dòng
    local CLR=$(tput el)

    # Dòng 1
    tput cup 0 0
    echo -ne "${CLR}${GOLD}  ▲  ${RST} ${CYAN}[P-ACC: ${ACC}%]${RST}   ${GREY}:: ASA KERNEL: ONLINE ::${RST}"
    
    # Dòng 2
    tput cup 1 0
    echo -ne "${CLR}${GOLD} ◢◎◣ ${RST} [C-VEC: ${VEC_DISPLAY}]   ${GREY}:: AI PREDICT: ${PRED} ::${RST}"
    
    # Dòng 3
    tput cup 2 0
    echo -ne "${CLR}${GOLD} ▔▼▔ ${RST} ${GRN}[S-TAB: ${STAB}%]${RST}   ${GREY}:: MEMORY: OPTIMIZED ::${RST}"

    tput cnorm    # Hiện lại con trỏ
    tput rc       # Trả về vị trí cũ
}

export PROMPT_COMMAND=update_apex_hud
export PS1="\[\033[1;32m\]┌──(APEX@\h)-\[\033[1;34m\][\w]\[\033[1;32m\]\n└─👉 \[\033[0m\]"
