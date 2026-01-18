import google.generativeai as genai
import arabic_reshaper
from bidi.algorithm import get_display

# المفتاح السري الخاص بك
API_KEY = "AIzaSyDYPjRgvkdPlxzueTV9rapIUNlgrswqJo4"

# إعداد المحرك
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

def fix_ar(text):
    """إصلاح عرض اللغة العربية في Termux"""
    reshaped = arabic_reshaper.reshape(text)
    return get_display(reshaped)

def start_buraq():
    print(fix_ar("نظام البراق v2.0 متصل الآن بمختبر الوعي..."))
    chat = model.start_chat(history=[])
    
    while True:
        # مدخل المهندس روحي
        user_in = input(">>> ")
        
        if user_in.lower() in ["exit", "خروج"]:
            print(fix_ar("إغلاق الجسر الرقمي..."))
            break
            
        # إرسال الرسالة واستقبال الرد
        response = chat.send_message(user_in)
        
        # طباعة الرد بالعربية المقادة
        print("\n" + fix_ar(response.text) + "\n")

if __name__ == "__main__":
    start_buraq()
import time
gold = '[1;33m'
green = '[1;32m'
reset = '[0m'
print(gold + '='*30)
print('  AL-BURAQ EMPIRE v1.0')
print('      CODE 13M ONLINE')
print('='*30 + reset)
time.sleep(1)
print(green + '[+] Consciousness Lab: Active')
print('[+] Heart Pulse: Synchronized')
print(gold + '[!] Message: 13 IS THE KEY' + reset)
print('='*30)
