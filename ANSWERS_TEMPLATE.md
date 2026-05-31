# قالب پاسخ سوالات - تکلیف لایه انتقال

> **نکته:** این قالب باید به صورت PDF تکمیل شود و شامل اسکرین‌شات‌ها و توضیحات تفصیلی باشد.

---

## Task 1: تجزیه TCP Handshake

### A. سه پکت Handshake

**Screenshot:** [اسکرین‌شات Wireshark نشان‌دهنده سه پکت handshake]

**توضیح:**

پکت اول (SYN):

- فرستنده: Client
- گیرنده: Server
- Flag: SYN
- Sequence Number: [عدد]
- Acknowledgement: 0
- هدف: شروع اتصال

پکت دوم (SYN-ACK):

- فرستنده: Server
- گیرنده: Client
- Flag: SYN, ACK
- Sequence Number: [عدد]
- Acknowledgement: [عدد] (SEQ کلاینت + 1)
- هدف: تأیید و شروع اتصال از سمت سرور

پکت سوم (ACK):

- فرستنده: Client
- گیرنده: Server
- Flag: ACK
- Sequence Number: [عدد]
- Acknowledgement: [عدد]
- هدف: تأیید نهایی اتصال

---

### B. مقادیر Sequence و Acknowledgement

**Screenshot:** [اسکرین‌شات هر سه پکت]

| پکت           | Sequence | Acknowledgement |
| ------------- | -------- | --------------- |
| اول (SYN)     | [عدد]    | 0               |
| دوم (SYN-ACK) | [عدد]    | [عدد]           |
| سوم (ACK)     | [عدد]    | [عدد]           |

---

### C. انواع Sequence/Ack Numbers

**توضیح:**

در جزئیات هر پکت، دو مقدار برای Sequence و Ack قابل مشاهده است:

- **Absolute Sequence Number**: مقدار واقعی در TCP Header
- **Relative Sequence Number**: مقدار نسبت به شروع conversation

**علت:** Wireshark به صورت پیش‌فرض اعداد نسبی را نشان می‌دهد تا تجزیه آسان‌تر شود.

**مقدار اصلی:** Absolute Sequence Number (عدد واقعی)

---

### D. تغییر مقادیر در اجرا‌های مختلف

**پاسخ:** بله / خیر - [توضیح]

**علت:** [علت تغییر یا عدم تغییر]

---

## Task 2: تبادل پیام‌ها

### A. تعداد پکت‌ها برای هر پیام

**Screenshot:** [اسکرین‌شات نشان‌دهنده پیام ارسالی و ACK]

**پاسخ:**

- بعنوان هر پیام: [تعداد] پکت
- پکت اول: DATA (Flag: [Flags])
- پکت دوم: ACK (Flag: [Flags])

---

### B. فلگ PSH

**توضیح:**

- PSH flag در کدام پکت‌ها set می‌شود: [پاسخ]
- هدف PSH: اطلاع دادن به گیرنده که داده فوری باید تحویل داده شود
- اگر set نشود: داده ممکن است buffered شود

---

### C. تغییر Seq و Ack

**توضیح:**

برای پکت DATA:

- Sequence Number = [توضیح]
- Acknowledgement Number = [توضیح]

برای پکت ACK:

- Sequence Number = [توضیح]
- Acknowledgement Number = [توضیح]

---

## Task 3: بستن اتصال

### A. دو روش بستن TCP

**روش 1 - Graceful Close (4-way handshake):**
[توضیح]

**روش 2 - Abrupt Close (RST):**
[توضیح]

**تفاوت:** [تفاوت کلیدی]

---

### B. روش استفاده شده

**پاسخ:** Graceful Close / Abrupt Close

**توضیح:** [علت انتخاب]

---

### C. پکت‌های بستن اتصال

**Screenshot:** [اسکرین‌شات نشان‌دهنده پکت‌های termination]

**توضیح:**

- پکت اول: [Flag و جهت]
- پکت دوم: [Flag و جهت]
- پکت سوم: [Flag و جهت]
- پکت چهارم: [Flag و جهت]

---

### D. TIME_WAIT تأخیر (امتیاز اضافی)

**مدت زمان:** [تقریباً چند ثانیه]

**علت وجود این تأخیر:**

1. [علت اول]
2. [علت دوم]

---

## Task 4: محاسبه TCP Header Fields

### A. ارسال "IUT" از سمت Client

**Screenshot:** [آخرین پکت در اتصال]

| Field             | مقدار |
| ----------------- | ----- |
| Source Port       | \*    |
| Destination Port  | 65400 |
| Sequence #        | \*    |
| Acknowledgement # | \*    |
| Flags             | \*    |
| Window            | \*    |
| Checksum          | \*    |

---

### B. ارسال "IUT" از سمت Server

| Field             | مقدار |
| ----------------- | ----- |
| Source Port       | 65400 |
| Destination Port  | \*    |
| Sequence #        | \*    |
| Acknowledgement # | \*    |
| Flags             | \*    |
| Window            | \*    |
| Checksum          | \*    |

---

## Task 5: استفاده از hping3

### A. بستن اتصال با RST Flag

**Screenshot:** [خط فرمان و نتیجه]

**دستور استفاده شده:**

```
[دستور hping3 دقیق]
```

---

### B. بستن اتصال با Graceful Close (امتیاز اضافی)

**Screenshot:** [خط فرمان و نتیجه]

**دستور استفاده شده:**

```
[دستور hping3 دقیق]
```

---

## نکات عمومی

- تمام اسکرین‌شات‌ها بخش مرتبط Wireshark را نشان دهند
- توضیحات باید علمی و دقیق باشند
- از اصطلاحات TCP صحیح استفاده کنید
- پاسخ‌های خالی مقداری نخواهند داشت
