# خلاصه و نقشه راه - تکلیف لایه انتقال

## 📋 فایل‌های آماده

فایل‌های زیر برای شما آماده شده‌اند:

### برنامه‌های Python

- ✅ **server.py** - سرور TCP که بر روی پورت 65400 گوش می‌دهد
- ✅ **client.py** - کلاینت TCP که به سرور متصل می‌شود

### فایل‌های راهنما و مستندات

- ✅ **README.md** - نحوه اجرا و مراحل کلی
- ✅ **WIRESHARK_GUIDE.md** - راهنمای تجزیه Wireshark و پاسخ سوالات
- ✅ **ANSWERS_TEMPLATE.md** - قالب تفصیلی برای پاسخ‌ها
- ✅ **hping3_GUIDE.sh** - راهنمای استفاده از ابزار hping3
- ✅ **QUESTIONS_AND_ROADMAP.md** - سوال‌نامه کامل و نقشه راه

---

## 🚀 شروع سریع

### 1️⃣ نصب نرم‌افزار‌های مورد نیاز

```bash
# در صورت نیاز، Wireshark را نصب کنید
sudo apt install wireshark-qt

# hping3 را نصب کنید
sudo apt update
sudo apt install hping3
```

### 2️⃣ اجرای برنامه‌ها

**Terminal 1 (سرور):**

```bash
cd "d:\Documents(photo,movies)\Symester-6\Computer Network\hw4"
python server.py
```

**Terminal 2 (کلاینت):**

```bash
cd "d:\Documents(photo,movies)\Symester-6\Computer Network\hw4"
python client.py
```

### 3️⃣ تجزیه با Wireshark

1. Wireshark را باز کنید
2. Loopback interface را انتخاب کنید
3. دکمه Start کنید
4. Filter: `tcp.port == 65400`
5. برنامه‌ها را اجرا کنید
6. Capture را متوقف کنید و ذخیره کنید

---

## 📝 مراحل تکلیف

### Task 1: TCP Handshake (Capture #1)

```
خروجی: pcap1.Q
سوالات: 4 سوال (A, B, C, D)
زمان: ~5 دقیقه
```

**کار:** Server و Client را اجرا کنید تا اتصال برقرار شود

---

### Task 2: تبادل پیام‌ها (Capture #2)

```
خروجی: pcap2.Q
سوالات: 3 سوال (A, B, C)
زمان: ~10 دقیقه
```

**کار:** چند پیام مختلف ارسال کنید و تجزیه کنید

---

### Task 3: بستن اتصال (Capture #3)

```
خروجی: pcap3.Q
سوالات: 4 سوال (A, B, C, D)
زمان: ~10 دقیقه
```

**کار:** اتصال را با Ctrl+C ببندید و تجزیه کنید

---

### Task 4: محاسبه Header Fields

```
خروجی: جدول تکمیل شده
سوالات: 2 سناریو (A, B)
زمان: ~15 دقیقه
```

**کار:** بر اساس pcap3، فیلدها را محاسبه کنید

---

### Task 5: استفاده از hping3 (Capture #4 و 5)

```
خروجی: pcap5_A.Q و pcap5_B.Q (اختیاری)
سوالات: 2 سوال
زمان: ~15 دقیقه
```

**کار:** ابزار hping3 را برای ارسال پکت‌های دلخواه استفاده کنید

---

## 📊 خروجی نهایی

فایل‌های لازم برای ارسال:

```
HW3_StudentID_TransportLayer.zip
├── server.py
├── client.py
├── pcap1.Q
├── pcap2.Q
├── pcap3.Q
├── pcap5_A.Q
├── pcap5_B.Q (اختیاری)
└── answers.pdf
    ├── Task 1 answers (A, B, C, D)
    ├── Task 2 answers (A, B, C)
    ├── Task 3 answers (A, B, C, D)
    ├── Task 4 answers (A, B)
    └── Task 5 answers (A, B اختیاری)
```

---

## 💡 نکات مهم

| نکته          | جزئیات                            |
| ------------- | --------------------------------- |
| **پورت**      | تنها از 65400 استفاده کنید        |
| **Interface** | Loopback استفاده کنید (نه Any)    |
| **Filter**    | `tcp.port == 65400`               |
| **نام‌گذاری** | دقیق طبق مشخص‌شده                 |
| **توضیحات**   | کامل و دقیق + اسکرین‌شات          |
| **PDF**       | تمام پاسخ‌ها باید در یک PDF باشند |

---

## 🔍 چند پرسش رایج

**Q: برنامه نمی‌تواند به پورت 65400 متصل شود؟**
A: مطمئن شوید server اول اجرا شده است

**Q: Wireshark پکتی نمی‌بیند؟**
A: فیلتر را بررسی کنید و Loopback را انتخاب کنید

**Q: hping3 دستور را نمی‌فهمد؟**
A: ابتدا `sudo apt install hping3` را اجرا کنید

**Q: server.py خطا می‌دهد؟**
A: Python 3 را استفاده کنید و فیلترهای port بررسی شود

---

## 📚 منابع اضافی

- **TCP/IP Protocol Details:** در هر Wireshark packet details
- **hping3 دستورات:** `man hping3` یا `hping3 -h`
- **سوالات:** @r_afsharzadeh در بله

---

## ✨ نکات نهایی

```
✓ شروع کنید با Task 1 (ساده‌ترین)
✓ هر task را تکمیل کنید قبل از بعدی
✓ اسکرین‌شات‌های واضح بگیرید
✓ توضیحات کامل بنویسید
✓ PDF را تمیز و سازمان‌یافته تهیه کنید
✓ بر روی deadline دقت کنید
```

---

**بروزرسانی آخرین:**

- تاریخ ایجاد: 1405/03/09
- Python version: 3.7+
- OS: Windows/Linux/Mac (هر کدام)

**موفقیت برای شما! 🎯**
