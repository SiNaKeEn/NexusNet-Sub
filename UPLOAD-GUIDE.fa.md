<div align="center">

# 📤 راهنمای آپلود NexusNet Sub روی گیت‌هاب

</div>

این راهنما برای آپلود نسخه‌ی **3.6.2** روی اکانت گیت‌هاب نوشته شده تا توضیحات، عکس‌ها و نصب ترمینال همه درست کار کنند.

---

## ۱) قبل از آپلود

- محتویات **داخل پوشه‌ی `NexusNet-Sub`** را آپلود کن، نه خود پوشه‌ی والد را.
- این ساختار باید حفظ شود:

```
├─ README.md            ← توضیحات انگلیسی (صفحه‌ی اصلی مخزن)
├─ README.fa.md         ← توضیحات فارسی
├─ UPLOAD-GUIDE.fa.md   ← همین راهنما
├─ install.sh
├─ nxt-sub
├─ xui-nexusnet.html
├─ pasarguard-nexusnet.html
├─ SHA256SUMS
├─ build.py · build.mjs
├─ src/
├─ docs/                ← همه‌ی عکس‌ها باید آپلود شوند
└─ NexusNet-Sub-3.6.2.zip
```

> عکس‌های README با مسیر `docs/...` لود می‌شوند. اگر پوشه‌ی `docs` را آپلود نکنی، عکس‌ها در گیت‌هاب نمایش داده نمی‌شوند.

---

## ۲) آپلود با مرورگر گیت‌هاب

1. در گیت‌هاب یک مخزن جدید بساز (Public).
2. اگر مخزن از قبل هست، واردش شو.
3. روی **Add file ← Upload files** بزن.
4. تمام فایل‌ها و پوشه‌های **داخل** `NexusNet-Sub` را بکش و رها کن (پوشه‌های `src` و `docs` هم باید آپلود شوند).
5. در قسمت Commit message بنویس: `Release 3.6.2` و روی **Commit changes** بزن.
6. مطمئن شو نام شاخه (Branch) یکی از این‌هاست: `main`، `master`، `Template` یا `Themes`. اسکریپت‌های 3.6.2 خودشان هر چهار شاخه را امتحان می‌کنند.

اگر خواستی با Git آپلود کنی:

```bash
cd NexusNet-Sub
git init
git add .
git commit -m "NexusNet Sub 3.6.2"
git branch -M main
git remote add origin https://github.com/USERNAME/NexusNet-Sub.git
git push -u origin main
```

---

## ۳) توضیحات پیشنهادی مخزن (About)

**Description (انگلیسی):**

> Beautiful, fast, CDN-free subscription page themes for 3x-ui (Sanaei) and PasarGuard — liquid-glass orb, live countdown, one-tap app import, PasarGuard panel apps, offline installer.

**Description (فارسی):**

> صفحه‌ی اشتراک شیک و سریع برای 3x-ui و پاسارگارد با کره‌ی شیشه‌ای، شمارش معکوس زنده، افزودن یک‌لمسی برنامه‌ها، خواندن برنامه‌های پیشنهادی از خود پاسارگارد و نصب‌کننده‌ی آفلاین.

**Topics (موضوع‌ها):**

```
3x-ui, x-ui, pasarguard, subscription, subscription-page, v2ray, vless, vmess, dark-theme, rtl, persian, pwa, no-cdn, bash, installer
```

**Website:** اگر صفحه‌ی معرفی یا کانال تلگرام داری، لینکش را بگذار.

---

## ۴) عکس‌ها و بنر

این عکس‌ها داخل `docs/` هستند و در README اصلی نمایش داده می‌شوند:

| فایل | کاربرد |
|---|---|
| `docs/banner.png` | بنر بالای README |
| `docs/xui_blue.png` · `docs/xui_unlimited.png` · `docs/xui_red.png` | حالت عادی، نامحدود و قرمز |
| `docs/pg.png` | صفحه‌ی پاسارگارد |
| `docs/light.png` | تم روشن |
| `docs/apps.png` | لیست برنامه‌های پیش‌فرض |
| `docs/apps_pg.png` | برنامه‌های پاسارگارد از تنظیمات پنل (جدید در 3.6.2) |
| `docs/configs.png` | بخش کانفیگ‌ها |
| `docs/terminal_menu.png` · `docs/terminal_settings.png` | مدیر ترمینال `nxt-sub` |

> بعد از آپلود، README اصلی را در حالت Preview ببین تا از نمایش عکس‌ها مطمئن شوی.

---

## ۵) انتشار نسخه (Release)

1. در گیت‌هاب برو به **Releases ← Draft a new release**.
2. Tag: `v3.6.2` · Title: `NexusNet Sub 3.6.2`.
3. فایل `NexusNet-Sub-3.6.2.zip` را پیوست کن.
4. توضیحات Release را از `CHANGELOG.md` بخش 3.6.2 کپی کن.
5. اگر می‌خواهی `--ref v3.6.2` کار کند، تگ `v3.6.2` را بساز.

---

## ۶) اگر آدرس مخزن یا نام کاربری‌ات فرق دارد

در `README.md`، `README.fa.md`، `install.sh` و `nxt-sub` آدرس زیر تکرار شده:

```
https://raw.githubusercontent.com/SiNaKeEn/NexusNet-Sub/Themes
```

- اگر مخزن خودت با نام کاربری `SiNaKeEn` است، همین درست است.
- اگر نام کاربری یا مخزن فرق دارد، `SiNaKeEn/NexusNet-Sub` را در این فایل‌ها با آدرس خودت عوض کن.
- برای نصب بدون تغییر فایل هم می‌شود موقتاً این‌طور داد:

```bash
NXT_BASE=https://raw.githubusercontent.com/USERNAME/REPO/main sudo -E bash install.sh
```

---

## ۷) تست بعد از آپلود

```bash
# ۱) دانلود اسکریپت نصب از مخزن خودت
curl -fsSL https://raw.githubusercontent.com/USERNAME/REPO/main/install.sh -o install.sh

# ۲) نصب ترمینال
sudo bash install.sh version

# ۳) نصب قالب پاسارگارد
sudo nxt-sub install pg

# ۴) بررسی سلامت
sudo nxt-sub doctor
```

اگر همه‌ی مراحل درست بود، در گیت‌هاب بالای مخزن هم README با عکس‌ها و بنر نمایش داده می‌شود و کاربران می‌توانند با یک دستور نصب کنند.
