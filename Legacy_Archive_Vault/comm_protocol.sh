#!/bin/bash
clear
echo -e "\033[1;36m--- SECURE UPLINK ---\033[0m"
echo -n "PASSPHRASE: "
read -s P
if [ "$P" == "HACK-THE-VOID" ]; then
    echo -e "\n\033[1;32mACCESS GRANTED.\033[0m"
    echo -n "COMMAND 👉 "
    read CMD
    python3 ~/comm_interface.py "$CMD"
else
    echo -e "\n\033[1;31mACCESS DENIED.\033[0m"
fi
