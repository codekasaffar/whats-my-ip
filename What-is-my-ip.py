# import socket

# def get_my_ip():
#     try:
#         # Aik temporary connection bana kar apna local IP maloom karna
#         s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
#         s.connect(("8.8.8.8", 80))
#         my_ip = s.getsockname()[0]
#         s.close()
#         return my_ip
#     except Exception:
#         return "Unknown"

# # Phir scan_router_network() ke andar print ke sath yeh line add kar dein:
# print(f"Your Device IP: {get_my_ip()}")
# HACKER - METHOD
import socket
import os
import time

def get_my_ip():
    try:
        # Creating a stealth UDP socket to query external DNS routing
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        my_ip = s.getsockname()[0]
        s.close()
        return my_ip
    except Exception:
        return "ERROR_NET_ISOLATED"

def show_hacker_banner():
    # Clearing terminal for a clean console refresh
    os.system('cls' if os.name == 'nt' else 'clear')
    
    # Advanced Cyber ASCII Art Header
    print("\033[92m" + "="*55)
    print("      _  _   _    ___ _  _______ ___    _   _ _  ")
    print("     | || | /_\\  / __| |/ /  ___| _ \\  | | | | | ")
    print("     | __ |/ _ \\| (__| ' <| _|  |   /  | |_| |_| ")
    print("     |_||_/_/ \\_\\\\___|_|\\_\\___| |_|_\\   \\___/(_) ")
    print("                                                 ")
    print("               [ PAK-ALPHA-CYBER-COMMANDO ]            ")
    print("="*55 + "\033[0m")

def main():
    show_hacker_banner()
    
    # Cyberpunk boot-up sequence animation
    print("\033[93m[*] Initializing network subsystem...\033[0m")
    time.sleep(0.5)
    print("\033[93m[*] Bypassing gateway restrictions... DONE\033[0m")
    time.sleep(0.4)
    print("\033[93m[*] Fetching internal interface telemetry...\033[0m\n")
    time.sleep(0.6)
    
    # Extracting and displaying the final IP
    target_ip = get_my_ip()
    
    print("\033[92m" + "-"*55)
    print(f" [!] ACCESS GRANTED -> SYSTEM LOCAL IP: {target_ip}")
    print("-"*55 + "\033[0m")
    print("\033[90m[Process finished. Core listening for instructions...]\033[0m\n")

if __name__ == "__main__":
    main()
