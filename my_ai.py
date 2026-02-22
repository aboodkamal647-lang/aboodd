import google.generativeai as genai
import sys
import time

# ==========================================
# ⚠️ ضع مفتاح API الخاص بك هنا
# ==========================================
API_KEY = "AIzaSyC91OLUkdBsoQjVUvtcUW0XigAYOAiP608"

# ==========================================

# أكواد الألوان لتحسين شكل النص في التيرمينال
class Colors:
    GREEN = '\033[92m'
    BLUE = '\033[94m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    RESET = '\033[0m'
    BOLD = '\033[1m'

def print_stream(response):
    """دالة لطباعة الرد كلمة بكلمة مثل الكتابة"""
    print(f"{Colors.BLUE}{Colors.BOLD}الذكاء الاصطناعي: {Colors.RESET}", end="")
    
    full_text = ""
    try:
        for chunk in response:
            text_chunk = chunk.text
            print(text_chunk, end="", flush=True)
            full_text += text_chunk
            # تأخير بسيط جداً لجمالية الكتابة (اختياري)
            # time.sleep(0.01) 
        print() # سطر جديد في النهاية
    except Exception as e:
        print(f"\n{Colors.RED}حدث خطأ أثناء استقبال الرد: {e}{Colors.RESET}")
    return full_text

def setup_ai():
    if API_KEY == "YOUR_API_KEY_HERE" or API_KEY.strip() == "":
        print(f"{Colors.RED}⚠️ خطأ: يرجى وضع مفتاح API في الكود.{Colors.RESET}")
        return None
    
    try:
        genai.configure(api_key=API_KEY)
        # استخدام flash لأنه أسرع، يمكن تغييره لـ gemini-pro
        model = genai.GenerativeModel('gemini-1.5-flash') 
        return model.start_chat(history=[])
    except Exception as e:
        print(f"{Colors.RED}فشل الاتصال بـ Google AI: {e}{Colors.RESET}")
        return None

def main():
    print(f"{Colors.YELLOW}--- جاري الاتصال بالخادم... ---{Colors.RESET}")
    chat = setup_ai()
    
    if not chat:
        input("\nاضغط Enter للخروج...")
        return

    print(f"{Colors.GREEN}{Colors.BOLD}--- تم الاتصال بنجاح! (اكتب 'خروج' للإغلاق) ---{Colors.RESET}")
    print("-" * 50)

    while True:
        try:
            # 1. استقبال السؤال
            user_input = input(f"\n{Colors.GREEN}أنت: {Colors.RESET}").strip()

            if not user_input:
                continue

            if user_input.lower() in ['خروج', 'exit', 'quit']:
                print(f"{Colors.YELLOW}وداعاً! 👋{Colors.RESET}")
                break

            # 2. إرسال السؤال (مع تفعيل الـ stream)
            response = chat.send_message(user_input, stream=True)
            
            # 3. طباعة الجواب بطريقة تفاعلية
            print_stream(response)
            
        except KeyboardInterrupt:
            print(f"\n{Colors.YELLOW}تم إيقاف البرنامج.{Colors.RESET}")
            break
        except Exception as e:
            print(f"{Colors.RED}حدث خطأ غير متوقع: {e}{Colors.RESET}")

if __name__ == "__main__":
    main()