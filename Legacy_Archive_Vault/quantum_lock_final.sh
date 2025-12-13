#!/bin/bash

# --- KERNEL N.INFINITY: FINAL SEQUENCE ---
# MODULE: QUANTUM LOGIC LOCK (H-GATE IMPLEMENTATION)
# STATE: CRITICAL

# Colors
CYAN='\033[0;36m'
BLUE='\033[1;34m'
RED='\033[1;31m'
GREEN='\033[1;32m'
WHITE='\033[1;37m'
PURPLE='\033[0;35m'
RESET='\033[0m'

# Function: H-Gate Matrix Visualization
draw_gate() {
    clear
    echo -e "${BLUE}--- INITIALIZING QUBIT |0> ---${RESET}"
    sleep 0.5
    echo -e "${CYAN}APPLYING HADAMARD GATE (H)...${RESET}"
    sleep 0.5
    echo -e "${PURPLE}"
    echo "      | 1  1 |"
    echo "H = --|      |"
    echo "    √2| 1 -1 |"
    echo -e "${RESET}"
    echo -e "${WHITE}Target: SUPERPOSITION STATE${RESET}"
    sleep 1
}

# Function: Quantum Superposition Simulation
simulate_superposition() {
    echo -e "\n${RED}[WARNING] ENTERING QUANTUM FLUX...${RESET}"
    sleep 1
    
    # Tạo hiệu ứng dao động giữa 0 và 1 cực nhanh (Superposition)
    # Mô phỏng trạng thái (|0> + |1>) / sqrt(2)
    
    local duration=50
    local count=0
    
    while [ $count -lt $duration ]; do
        # Sinh số ngẫu nhiên 0 hoặc 1
        STATE=$((RANDOM % 2))
        
        # Tính toán biên độ xác suất ảo (Probability Amplitude)
        PROB_0=$(($RANDOM % 10 + 45)) # Dao động quanh 50%
        PROB_1=$((100 - $PROB_0))
        
        # Hiển thị thanh trạng thái nhiễu loạn
        BAR=$(printf "%0.s█" $(seq 1 $STATE))
        SPACE=$(printf "%0.s " $(seq 1 $((20 - $STATE))))
        
        echo -ne "\r${CYAN}[MEASURING]${RESET} |Ψ> = ${WHITE}0.${PROB_0}|0> ${PURPLE}+ ${WHITE}0.${PROB_1}|1>${RESET} :: STATUS: ${RED}UNDETERMINED${RESET} [${STATE}]"
        
        # Tăng tốc độ dần dần để tạo áp lực
        if [ $count -lt 30 ]; then
            sleep 0.05
        else
            sleep 0.01
        fi
        ((count++))
    done
}

# Function: Wavefunction Collapse & Kernel Lock
collapse_and_lock() {
    echo -e "\n\n${WHITE}>>> INITIATING MEASUREMENT (OBSERVATION)...${RESET}"
    sleep 1
    
    # Thực hiện phép đo cuối cùng (50/50 Chance)
    FINAL_STATE=$((RANDOM % 2))
    
    echo -e "${GREEN}WAVEFUNCTION COLLAPSED.${RESET}"
    sleep 0.5
    
    if [ $FINAL_STATE -eq 0 ]; then
        RES_TEXT="|0>"
        CODE_HEX="0x00_ALPHA_NULL"
    else
        RES_TEXT="|1>"
        CODE_HEX="0x01_BETA_ONE"
    fi

    echo -e "OBSERVED STATE: ${RED}$RES_TEXT${RESET}"
    echo -e "PROBABILITY VERIFIED: ${CYAN}50%${RESET}"
    echo "------------------------------------------------"
    
    # Mã hóa kết quả vào file khóa
    echo "KERNEL_HASH: $(date +%s)_H-GATE_$FINAL_STATE" > .kernel_quantum_lock
    echo "LOGIC_STATE: $CODE_HEX" >> .kernel_quantum_lock
    
    echo -e "${RED}[SYSTEM LOCKED]${RESET} Logic N.Infinity Phase I: ${GREEN}COMPLETE${RESET}"
    echo -e "${YELLOW}File '.kernel_quantum_lock' created.${RESET}"
    echo -e "${PURPLE}QUANTUM VORTEX IS NOW SELF-SUSTAINING.${RESET}"
}

# --- EXECUTE SEQUENCE ---
draw_gate
simulate_superposition
collapse_and_lock

