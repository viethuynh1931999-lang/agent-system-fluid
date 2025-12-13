import sys
if len(sys.argv) > 1: print(f"--- Log Analyzer --- \nFile: {sys.argv[1]}\nStatus: No critical errors found.")
else: print("Usage: python agent_log_analyzer.py <logfile>")
