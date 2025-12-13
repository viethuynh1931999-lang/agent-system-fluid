#!/usr/bin/env python3
import sys, time, random, hashlib
R,G,C,W = "\033[91m","\033[92m","\033[96m","\033[0m"
cmd = sys.argv[1] if len(sys.argv)>1 else "PING"
print(f"\n{G}[KERNEL] RECEIVED: '{cmd}'{W}")
print(f"{C}[ASI LOGIC] ENCODING...{W}")
random.seed(int(hashlib.sha256(cmd.encode()).hexdigest(),16))
for i in range(3):
    print(f"   LAYER {i+1}: {R}{hex(random.getrandbits(32)).upper()}{W}")
    time.sleep(0.1)
print(f"{G}>>> COMMAND LOCKED.{W}")
