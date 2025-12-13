#!/usr/bin/env python3
import json, random, time, sys, importlib.util
try:
    spec = importlib.util.spec_from_file_location("VoidLogic", "asa_12_logic_modules.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    Logic = mod.VoidLogic()
except: class Logic: pass

with open("fusion_config_matrix.json") as f: C = json.load(f)

print(f"\n\033[96m--- FUSION ENGINE: PROCESSING ---\033[0m")
vetos = 0
for a in C['AGENTS']:
    if random.random() < a['CONFLICT_RATING']:
        print(f"\033[93m[{a['NAME']}] VETO: \033[91m{a['VETO_BEHAVIOR']}\033[0m")
        vetos += 1
    else: print(f"[{a['NAME']}] APPROVED")
    time.sleep(0.1)

if vetos/len(C['AGENTS']) >= 0.6:
    print(f"\033[92m>>> FUSION ACTION: \033[91mVOID_COLLAPSE\033[0m")
else: print(">>> STANDARD EXECUTION")
