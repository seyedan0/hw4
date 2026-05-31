# 📚 آپلود به GitHub - راهنما

## مرحله 1: ایجاد Repository در GitHub

1. برو به https://github.com/new
2. نام repository: `HW3-TransportLayer` یا هر نامی که دوست داری
3. Description: `Transport Layer Assignment - TCP Client/Server with Wireshark Analysis`
4. اختیار کن: **Public** (برای اینکه بتونی از لینوکس clone کنی)
5. **Create repository** کلیک کن

## مرحله 2: اضافه کردن Remote

بعد از اینکه repository ایجاد شد، GitHub یک URL می‌ده. مثل:
```
https://github.com/YOUR_USERNAME/HW3-TransportLayer.git
```

اجرا کن:
```bash
cd "d:\Documents(photo,movies)\Symester-6\Computer Network\hw4"
git remote add origin https://github.com/YOUR_USERNAME/HW3-TransportLayer.git
git branch -M main
git push -u origin main
```

## مرحله 3: اگر SSH استفاده می‌کنی

اگر SSH configure کرده‌ای:
```bash
git remote add origin git@github.com:YOUR_USERNAME/HW3-TransportLayer.git
git branch -M main
git push -u origin main
```

## مرحله 4: Clone کردن در لینوکس

بعد از push کردن، در لینوکس:
```bash
git clone https://github.com/YOUR_USERNAME/HW3-TransportLayer.git
cd HW3-TransportLayer
python3 server.py
```

---

## اگر Git credentials لازم داشت

### برای GitHub Personal Access Token:

1. GitHub → Settings → Developer settings → Personal access tokens
2. Generate new token
3. Permissions: `repo` را انتخاب کن
4. Copy token
5. هنگام git push، username + token استفاده کن

```bash
git push
# Username: YOUR_USERNAME
# Password: YOUR_PERSONAL_ACCESS_TOKEN
```

---

## چک لیست

- [ ] GitHub account داری
- [ ] Repository ایجاد کردی
- [ ] Remote add کردی
- [ ] Main branch rename کردی
- [ ] Push کردی
- [ ] Public است؟
- [ ] می‌تونی clone کنی؟

---

## وضعیت فعلی

✅ Local git repository: آماده
✅ تمام فایل‌ها: Committed

فقط لازمه:
1. GitHub account (یا GitLab/Gitea)
2. اجرای دستورات بالا
3. Done! ✨

---

## اگر مشکل داشتی:

```bash
# وضعیت repository را ببین
git status

# تاریخ commits را ببین
git log --oneline

# Remote را بررسی کن
git remote -v
```

موفق باشی! 🚀
