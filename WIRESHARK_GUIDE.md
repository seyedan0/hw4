# راهنمای تجزیه Wireshark و پاسخ سوالات

## Task 1: TCP Handshake تجزیه

### سوال A: سه پکت Handshake

در Wireshark، سه پکت اول را که بعد از اجرا می‌بینید:

1. **SYN (پکت اول):**
   - From: Client → Server
   - Flags: SYN (0x02)
   - Sequence Number: Initial value (مثل 1000000)
   - Acknowledgement: 0

2. **SYN-ACK (پکت دوم):**
   - From: Server → Client
   - Flags: SYN, ACK (0x12)
   - Sequence Number: Initial value برای سرور
   - Acknowledgement: Client's SEQ + 1

3. **ACK (پکت سوم):**
   - From: Client → Server
   - Flags: ACK (0x10)
   - Sequence Number: Client's previous SEQ + 1
   - Acknowledgement: Server's SEQ + 1

### سوال B: مقادیر Sequence و Ack

- در هر پکت در تب TCP Header، این فیلدها را بررسی کنید

### سوال C: انواع Sequence/Ack Numbers

در Wireshark دو مقدار برای Sequence و Ack وجود دارد:

- **Absolute Sequence Number**: عدد واقعی در هدر TCP
- **Relative Sequence Number**: مقدار نسبت به شروع conversation

علت: Wireshark برای تسهیل تجزیه، اعداد را نسبی نشان می‌دهد

---

## Task 2: تبادل پیام‌ها

### سوال A: تعداد پکت‌ها

- معمولاً برای هر پیام:
  - 1 پکت DATA (از فرستنده)
  - 1 پکت ACK (از گیرنده)

### سوال B: فلگ PSH

- **PSH (Push) Flag** هنگام ارسال data set می‌شود
- هدف: اطلاع دهید که داده باید فوری به برنامه تحویل داده شود
- اگر set نشود: داده ممکن است buffered شود و تأخیر داشته باشد

### سوال C: تغییر Seq و Ack

- **Data Packet:** SEQ = N, ACK = M (که M آخرین received SEQ بود)
- **Response (ACK):** SEQ = M, ACK = N + length(data)

---

## Task 3: بستن اتصال

### سوال A: دو روش بستن TCP

1. **Graceful Close (4-way handshake):**
   - FIN → ACK → FIN → ACK
   - هر دو طرف زمان بسته شدن را تعیین می‌کنند

2. **Abrupt Close (RST):**
   - RST flag ارسال می‌شود
   - فوری اتصال بسته می‌شود

### سوال B: روش استفاده شده

معمولاً Graceful Close (4-way handshake):

- Client: FIN + ACK
- Server: ACK + FIN
- Client: ACK

### سوال D: TIME_WAIT تأخیر

- مدت: معمولاً 2 \* MSL (Maximum Segment Lifetime)
- در لینوکس: حدود 60 ثانیه
- علت:
  1. اطمینان از رسیدن آخرین ACK
  2. جلوگیری از برخورد با بسته‌های تأخیردار قدیمی

---

## Task 4: محاسبه TCP Header Fields

برای پیام "IUT" (3 بایت):

### اگر از سمت Client ارسال شود:

| Field       | مقدار         |
| ----------- | ------------- |
| Source Port | \*            |
| Dest Port   | 65400         |
| Sequence #  | آخرین SEQ + 1 |
| Ack #       | \*            |
| Flags       | PSH, ACK      |
| Payload     | IUT           |

### اگر از سمت Server ارسال شود:

- Source Port: 65400
- Dest Port: \* (port کلاینت)
- Sequence #: آخرین SEQ سرور + 1
- Ack #: آخرین ACK سرور

---

## Task 5: استفاده از hping3

### برای ارسال پکت RST:

```bash
hping3 -c 1 -R -S <source_port> -p 65400 127.0.0.1
```

### برای Graceful Close:

```bash
hping3 -c 1 -F -A -S <port> -p 65400 127.0.0.1
```

Flags:

- `-R`: RST flag
- `-F`: FIN flag
- `-A`: ACK flag
- `-S`: SYN flag
