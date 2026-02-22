# 1. استيراد المكتبات اللازمة (Import Libraries)
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report

# 2. إعداد مجموعة بيانات تجريبية (صغيرة للتدريب)
# في مشروعك الحقيقي، ستقوم بتحميل ملف CSV بدلاً من هذه القائمة
data = {
    'text': [
        'عرض خاص! اربح مليون دولار الآن',  # Spam
        'مرحبا احمد، هل يمكننا الاجتماع غدا؟',  # Ham (مهم)
        'اضغط هنا للحصول على جائزة مجانية',   # Spam
        'تذكير بموعد تسليم المشروع النهائي',    # Ham (مهم)
        'مبروك! تم اختيار رقمك للفوز',        # Spam
        'صباح الخير، كيف حالك اليوم؟',        # Ham (مهم)
        'اشتري واحد واحصل على الثاني مجانا',   # Spam
        'الرجاء إرسال التقرير قبل نهاية اليوم'   # Ham (مهم)
    ],
    'label': ['spam', 'ham', 'spam', 'ham', 'spam', 'ham', 'spam', 'ham']
}

# تحويل البيانات إلى جدول (DataFrame)
df = pd.DataFrame(data)

# 3. معالجة البيانات وتحويل النصوص إلى أرقام (Vectorization)
# نستخدم CountVectorizer لتحويل الكلمات إلى مصفوفة أرقام
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(df['text']) # البيانات (النصوص)
y = df['label']                          # التصنيف (spam/ham)

# 4. تقسيم البيانات إلى تدريب واختبار (Splitting)
# 80% للتدريب و 20% للاختبار
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 5. بناء وتدريب النموذج (Model Training)
# نستخدم خوارزمية Naive Bayes لأنها الأفضل للنصوص
model = MultinomialNB()
model.fit(X_train, y_train)

# 6. تقييم النموذج (Evaluation)
predictions = model.predict(X_test)
print(f"دقة النموذج: {accuracy_score(y_test, predictions) * 100}%\n")

# --- تجربة النظام برسالة جديدة ---
print("--- اختبار النظام ---")
new_message = ["مبروك ربحت جائزة كاش"]  # جرب تغيير هذه الجملة
new_message_vectorized = vectorizer.transform(new_message)
result = model.predict(new_message_vectorized)

print(f"الرسالة: {new_message[0]}")
print(f"التصنيف: {result[0]}") 

if result[0] == 'ham':
    print("(هذا بريد مهم ✅)")
else:
    print("(هذا بريد مزعج ❌)")