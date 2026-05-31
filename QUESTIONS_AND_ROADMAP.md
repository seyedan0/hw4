# تکلیف عملی لایه انتقال - سوال‌نامه و نقشه راه

## فایل‌های توليد شده

✅ `server.py` - برنامه سرور TCP
✅ `client.py` - برنامه کلاینت TCP
✅ `README.md` - راهنمای اجرا
✅ `WIRESHARK_GUIDE.md` - راهنمای تجزیه Wireshark
✅ `ANSWERS_TEMPLATE.md` - قالب پاسخ‌ها
✅ `hping3_GUIDE.sh` - راهنمای hping3

---

## سوال‌نامه تفصیلی

### Task 1: TCP Handshake تجزیه

**لازم:** `pcap1.Q`

**سوالات:**

- A. سه پکت handshake را شناسایی کنید (flags و منظور هر کدام)
- B. مقادیر Seq و Ack در این سه پکت
- C. انواع مختلف Sequence/Ack Numbers (علت و اصلی)
- D. آیا مقادیر در اجرا‌های مختلف تغییر می‌کنند؟ چرا؟

**توضیحات:**

```
TCP Handshake (3-way):
1. Client → Server: SYN (seq=X)
2. Server → Client: SYN-ACK (seq=Y, ack=X+1)
3. Client → Server: ACK (seq=X+1, ack=Y+1)
```

---

### Task 2: تبادل پیام‌ها

**لازم:** `pcap2.Q`

**سوالات:**

- A. برای هر پیام چند پکت ارسال می‌شود؟ Flags هر کدام چیست؟
- B. فلگ PSH کی set می‌شود؟ منظور آن؟ اگر set نشود چه می‌شود؟
- C. نحوه تغییر Seq و Ack در پکت‌های data و پاسخ آن‌ها

**توضیحات:**

```
برای هر پیام:
- Data Packet: Flags = PSH + ACK
- Response ACK: Flags = ACK

Seq/Ack:
- Data: seq=A, ack=B
- ACK: seq=B, ack=A+length(data)
```

---

### Task 3: بستن اتصال

**لازم:** `pcap3.Q`

**سوالات:**

- A. دو روش بستن TCP را توضیح دهید
- B. کدام روش استفاده شده است؟
- C. پکت‌های بستن اتصال را شناسایی کنید
- D. (امتیاز اضافی) مدت TIME_WAIT و علت آن

**توضیحات:**

```
Graceful Close (4-way):
1. Client → Server: FIN + ACK
2. Server → Client: ACK
3. Server → Client: FIN + ACK
4. Client → Server: ACK
(Then: TIME_WAIT ~ 60 seconds)

Abrupt Close:
1. Send: RST flag
2. Connection closes immediately
```

---

### Task 4: محاسبه TCP Header Fields

**لازم:** جدول تکمیل شده

**شرایط:**

- آخرین پکت قبل از ارسال پیام "IUT" داده شده است
- دو سناریو: A (Client ارسال می‌کند)، B (Server ارسال می‌کند)

**فیلدهای ستاره‌دار:**

```
* Source Port
* Destination Port
* Sequence Number
* Acknowledgement Number
* Flags
* Window Size
* Checksum
```

---

### Task 5: استفاده از hping3

**لازم:** `pcap5_A.Q` و `pcap5_B.Q`

**مراحل:**

**الف) ارسال RST packet:**

1. Server و Client را اجرا کنید
2. Wireshark را شروع کنید
3. دستور hping3 برای ارسال RST:
   ```bash
   sudo hping3 -c 1 -R -S <client_port> -p 65400 127.0.0.1
   ```
4. pcap را به صورت `pcap5_A.Q` ذخیره کنید

**ب) (امتیاز اضافی) بستن با Graceful Close:**

1. Server و Client را دوباره اجرا کنید
2. هر مرحله graceful close را دستی انجام دهید:

   ```bash
   # Step 1: FIN + ACK
   sudo hping3 -c 1 -F -A -S <port1> -p 65400 127.0.0.1

   # Step 3: ACK
   sudo hping3 -c 1 -A -S <port1> -p 65400 127.0.0.1
   ```

3. pcap را به صورت `pcap5_B.Q` ذخیره کنید

---

## نقشه راه اجرا

### مرحله 1: آماده‌سازی

- [ ] Wireshark را نصب کنید
- [ ] hping3 را نصب کنید: `sudo apt install hping3`
- [ ] Python 3 را تأیید کنید

### مرحله 2: Task 1 (Handshake)

- [ ] Wireshark را با فیلتر شروع کنید
- [ ] Server اجرا کنید: `python server.py`
- [ ] Client اجرا کنید: `python client.py`
- [ ] اتصال برقرار شود (تا 3 handshake packet دیده شود)
- [ ] Capture را متوقف کنید
- [ ] pcap را به صورت `pcap1.Q` ذخیره کنید
- [ ] سوالات A-D را جواب دهید

### مرحله 3: Task 2 (پیام‌ها)

- [ ] Wireshark را restart کنید
- [ ] Server و Client را اجرا کنید
- [ ] چند پیام مختلف ارسال کنید:
  ```
  Server: سلام چطور می‌تونی؟
  Client: خوب، تو چطور؟
  Server: من خوب‌م
  Client: خوشحالم
  ```
- [ ] Capture را متوقف کنید
- [ ] pcap را به صورت `pcap2.Q` ذخیره کنید
- [ ] سوالات A-C را جواب دهید

### مرحله 4: Task 3 (بستن)

- [ ] Wireshark را restart کنید
- [ ] Server و Client را اجرا کنید
- [ ] کلاینت یا سرور را با Ctrl+C ببندید
- [ ] Capture را متوقف کنید
- [ ] pcap را به صورت `pcap3.Q` ذخیره کنید
- [ ] سوالات A-D را جواب دهید

### مرحله 5: Task 4 (Header Fields)

- [ ] pcap3 را باز کنید
- [ ] آخرین پکت data را بررسی کنید
- [ ] جدول را تکمیل کنید (سناریو A و B)

### مرحله 6: Task 5 (hping3)

- [ ] hping3 را نصب کنید (اگر هنوز نیست)
- [ ] Wireshark را restart کنید
- [ ] Server و Client را اجرا کنید
- [ ] دستور hping3 برای RST:
  ```bash
  sudo hping3 -c 1 -R -S <port> -p 65400 127.0.0.1
  ```
- [ ] pcap را به صورت `pcap5_A.Q` ذخیره کنید
- [ ] (اختیاری) مراحل بستن را تکرار کنید با graceful close
- [ ] pcap را به صورت `pcap5_B.Q` ذخیره کنید

### مرحله 7: تهیه پاسخ PDF

- [ ] تمام اسکرین‌شات‌ها را گردآوری کنید
- [ ] `ANSWERS_TEMPLATE.md` را به عنوان راهنما استفاده کنید
- [ ] پاسخ‌های کامل و دقیق بنویسید
- [ ] یک فایل PDF ایجاد کنید

### مرحله 8: فشرده‌سازی نهایی

- [ ] یک پوشه‌ی جدید بسازید: `HW3_<StudentID>_TransportLayer`
- [ ] فایل‌های زیر را کپی کنید:
  - [ ] `server.py`
  - [ ] `client.py`
  - [ ] `pcap1.Q`
  - [ ] `pcap2.Q`
  - [ ] `pcap3.Q`
  - [ ] `pcap5_A.Q`
  - [ ] `pcap5_B.Q` (اگر انجام دادید)
  - [ ] `answers.pdf`
- [ ] پوشه را فشرده کنید: `HW3_<StudentID>_TransportLayer.zip`
- [ ] در سامانه یکتا ارسال کنید

---

## نکات مهم

⚠️ **نام‌گذاری:** تنها از نام‌های مشخص شده استفاده کنید
⚠️ **محیط:** از loopback interface در Wireshark استفاده کنید
⚠️ **فیلتر:** تنها بسته‌های پورت 65400 را نمایش دهید
⚠️ **توضیحات:** تمام پاسخ‌ها باید کامل، دقیق و شامل اسکرین‌شات باشند
⚠️ **یادگیری:** در حین انجام تکلیف یاد بگیرید، تنها از AI برای کمک استفاده کنید

---

## تماس و کمک

درصورت ابهام:

- با دستیار درس تماس بگیرید: @r_afsharzadeh
- فرم سوالات را تکمیل کنید و ارسال کنید

موفق و پیروز باشید! 🎯
