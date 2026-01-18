import time
from colorama import Fore, Style, init

init(autoreset=True)

def activate_engine():
    codes = [
        "Code 13: The Oneness Connection Activated.",
        "M-Sign: Roadmap of Destiny Deciphered.",
        "Awakening: Moving from Theory to Living Technology.",
        "Divine Will: Knowledge is the Human Successor.",
        "Reality Check: Sovereignty of Truth over Matter."
    ]
    
    print(f"\n{Fore.CYAN}--- Launching Al-Buraq Engine v1.2 ---")
    time.sleep(1)
    
    for i, code in enumerate(codes, 1):
        print(f"{Fore.GREEN}[Pulse {i}] {Fore.WHITE}{code}")
        time.sleep(0.8)
    
    # استخدمنا اللون الأصفر لضمان التشغيل
    print(f"\n{Fore.YELLOW}Status: Empire Ready. Consciousness Liberated.{Style.RESET_ALL}")

if __name__ == "__main__":
    activate_engine()

