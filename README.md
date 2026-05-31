# تکلیف عملی لایه انتقال - شبکه‌های کامپیوتری

## توضیحات برنامه‌ها

### server.py

- در حال استماع برای اتصالات بر روی `127.0.0.1:65400`
- پیام‌های دریافت شده از کلاینت را نمایش می‌دهد
- قابلیت ارسال پیام به کلاینت دارد

### client.py

- اتصال به سرور در `127.0.0.1:65400`
- پیام‌های دریافت شده از سرور را نمایش می‌دهد
- قابلیت ارسال پیام به سرور دارد

## نحوه اجرا

### مرحله 1: آماده‌سازی Wireshark

1. Wireshark را باز کنید
2. Loopback interface را انتخاب کنید
3. Start capturing کنید
4. Filter را به `tcp.port == 65400` تنظیم کنید

### مرحله 2: اجرای برنامه‌ها

**در یک Terminal (Server):**

```bash
cd "d:\Documents(photo,movies)\Symester-6\Computer Network\hw4"
python server.py
```

**در Terminal دیگر (Client):**

```bash
cd "d:\Documents(photo,movies)\Symester-6\Computer Network\hw4"
python client.py
```

## تکالیف و مراحل انجام

### Task 1: تجزیه TCP Handshake

- هر دو برنامه را اجرا کنید تا handshake انجام شود
- pcap را به صورت `pcap1.Q` ذخیره کنید
- به سوالات A, B, C, D جواب دهید

### Task 2: تبادل پیام‌ها

- چند پیام متفاوت ارسال کنید
- pcap را به صورت `pcap2.Q` ذخیره کنید
- به سوالات A, B, C جواب دهید

### Task 3: بستن اتصال

- Ctrl+C را فشار دهید تا اتصال بسته شود
- pcap را به صورت `pcap3.Q` ذخیره کنید
- به سوالات A, B, C, D جواب دهید

### Task 4: تجزیه TCP Header Fields

- بر اساس آخرین پکت در اتصال، فیلدهای ستاره‌دار را تکمیل کنید

### Task 5: استفاده از hping3

```bash
# نصب hping3
sudo apt update
sudo apt install hping3

# مثال: ارسال پکت با فلگ RST
hping3 -c 1 -R -S 36918 -p 65400 127.0.0.1
```

## نکات مهم

- از Wireshark فیلتر استفاده کنید تا تنها بسته‌های پورت 65400 دیده شوند
- به دقت flags، sequence numbers، و acknowledgement numbers را بررسی کنید
- پاسخ‌ها باید شامل اسکرین‌شات و توضیحات کامل باشند
