from cryptography.fernet import Fernet

class CryptoCore:
    def __init__(self):
        # توليد مفتاح تشفير عسكري فريد. 
        # ملاحظة: هذا المفتاح في التطبيق الحقيقي يحفظ في جهاز المستخدم فقط (مثل خزنة الآيفون الآمنة Secure Enclave)
        self.key = Fernet.generate_key()
        self.cipher = Fernet(self.key)
    
    def encrypt_data(self, plain_text: str) -> str:
        # تحويل النص العادي (منشور، رسالة، رابط صورة) إلى نص مشفر بالكامل
        encrypted_bytes = self.cipher.encrypt(plain_text.encode())
        return encrypted_bytes.decode()  # تحويله لنص عادي مشفر لسهولة إرساله للسيرفر
    
    def decrypt_data(self, encrypted_text: str) -> str:
        # فك التشفير واسترجاع البيانات الأصلية باستخدام المفتاح الخاص
        decrypted_bytes = self.cipher.decrypt(encrypted_text.encode())
        return decrypted_bytes.decode()

# فحص النواة محلياً للتأكد من قوتها قبل ربطها
if __name__ == "__main__":
    crypto = CryptoCore()
    
    # لنفرض أن المستخدم يريد رفع صورة خاصة جداً لتطبيقنا (مثل إنستغرام)
    my_private_photo = "https://my-storage.com/secret_personal_photo.jpg"
    print(f"🔗 الرابط الأصلي على جهاز المستخدم: {my_private_photo}\n")
    
    # عملية التشفير قبل الإرسال
    encrypted_payload = crypto.encrypt_data(my_private_photo)
    print(f"🔒 الشكل المشفر الذي سيرسل للسيرفر: {encrypted_payload}\n")
    
    # عملية فك التشفير عند استعراض الـ Feed
    decrypted_payload = crypto.decrypt_data(encrypted_payload)
    print(f"🔓 بعد فك التشفير الآمن عند الصديق: {decrypted_payload}")