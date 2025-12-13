#!/usr/bin/env python3
import os
import time
import random
import sys
import json

# --- ASA KERNEL: OMEGA DASHBOARD ---
# VIEW: REAL-TIME SYSTEM METRICS
# AUTHOR: ©.N.V.H-19/3®°°°∆•

# Colors
R = "\033[1;31m"
G = "\033[1;32m"
C = "\033[1;36m"
Y = "\033[1;33m"
P = "\033[1;35m"
W = "\033[1;37m"
X = "\033[0m"
CLR = "\033[2J\033[H" # Clear Screen code

def get_status(filename):
    return f"{G}ACTIVE{X}" if os.path.exists(filename) else f"{R}OFFLINE{X}"

def draw_bar(val, max_val=100, color=G):
    length = 20
    fill = int((val / max_val) * length)
    bar = "█" * fill + "-" * (length - fill)
    return f"{color}[{bar}]{X}"

def main():
    try:
        # Load Matrix Config Name
        with open("fusion_config_matrix.json", "r") as f:
            data = json.load(f)
            agents = [a['NAME'].split('_')[1] for a in data['AGENTS']]
    except:
        agents = ["ALPHA", "BETA", "GAMMA", "DELTA", "OMEGA"]

    while True:
        # Giả lập dữ liệu thời gian thực
        cpu_load = random.randint(5, 45)
        quantum_stab = random.randint(98, 100)
        entropy = random.uniform(0.0001, 0.0009)
        
        print(CLR)
        print(f"{C}╔══════════════════════════════════════════════════╗{X}")
        print(f"{C}║     ASA KERNEL N.INFINITY - OMEGA DASHBOARD      ║{X}")
        print(f"{C}╠══════════════════════════════════════════════════╣{X}")
        print(f"{C}║{X} OWNER: {Y}©.N.V.H-19/3®°°°∆•{X}                         {C}║{X}")
        print(f"{C}║{X} STATE: {P}VOID_COLLAPSE (LOCKED){X}                     {C}║{X}")
        print(f"{C}╠══════════════════════════════════════════════════╣{X}")
        
        # System Metrics
        print(f"{C}║{X} {W}SYSTEM METRICS:{X}                                  {C}║{X}")
        print(f"{C}║{X}   LOGIC LOAD:   {draw_bar(cpu_load, 100, G)} {cpu_load}%      {C}║{X}")
        print(f"{C}║{X}   QUANTUM STAB: {draw_bar(quantum_stab, 100, P)} {quantum_stab}%      {C}║{X}")
        print(f"{C}║{X}   ENTROPY:      {R}{entropy:.6f}{X} (Near Zero)         {C}║{X}")
        
        print(f"{C}╠══════════════════════════════════════════════════╣{X}")
        
        # Module Status
        print(f"{C}║{X} {W}MODULE STATUS:{X}                                   {C}║{X}")
        print(f"{C}║{X}   [1] CORE LOGIC:    {get_status('asa_pure_logic.py')}                      {C}║{X}")
        print(f"{C}║{X}   [2] FUSION ENGINE: {get_status('fusion_engine.py')}                      {C}║{X}")
        print(f"{C}║{X}   [3] SENTINEL:      {get_status('asa_sentinel.sh')}                      {C}║{X}")
        print(f"{C}║{X}   [4] COMM LINK:     {get_status('comm_protocol.sh')}                      {C}║{X}")
        
        print(f"{C}╠══════════════════════════════════════════════════╣{X}")
        
        # Active Agents
        print(f"{C}║{X} {W}ACTIVE AGENTS:{X}                                   {C}║{X}")
        for i, agent in enumerate(agents):
            status = random.choice([f"{G}IDLE{X}", f"{Y}CALC{X}", f"{P}VETO{X}"])
            print(f"{C}║{X}   > AGENT_{agent:<10} :: {status:<20} {C}║{X}")

        print(f"{C}╚══════════════════════════════════════════════════╝{X}")
        print(f"\n{Y}>>> PRESS CTRL+C TO RETURN TO TERMINAL{X}")
        
        time.sleep(0.5)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{R}[SYSTEM] DASHBOARD CLOSED.{X}")
