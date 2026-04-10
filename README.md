# GlowUp Cosmetics - ระบบสั่งซื้อเครื่องสำอางออนไลน์

ระบบเว็บแอปพลิเคชันสั่งซื้อเครื่องสำอางออนไลน์ พัฒนาด้วย Django Framework รองรับ 2 ภาษา (ไทย/อังกฤษ)

---

## สารบัญ

- [1. ความต้องการของระบบ](#1-ความต้องการของระบบ)
- [2. การติดตั้ง Python](#2-การติดตั้ง-python)
- [3. การติดตั้ง Django และ Dependencies](#3-การติดตั้ง-django-และ-dependencies)
- [4. การตั้งค่าโปรเจค](#4-การตั้งค่าโปรเจค)
- [5. การรันเซิร์ฟเวอร์](#5-การรันเซิร์ฟเวอร์)
- [6. การใช้งานเว็บ - ฝั่งลูกค้า](#6-การใช้งานเว็บ---ฝั่งลูกค้า)
- [7. การใช้งานเว็บ - ฝั่งผู้ดูแลระบบ](#7-การใช้งานเว็บ---ฝั่งผู้ดูแลระบบ)
- [8. ระบบ 2 ภาษา](#8-ระบบ-2-ภาษา)
- [9. โครงสร้างโปรเจค](#9-โครงสร้างโปรเจค)

---

## Quick Start (สำหรับรันบนเครื่องใหม่)

### วิธีที่ 1: ใช้ข้อมูลที่มีอยู่แล้ว (แนะนำ)

โปรเจคนี้มีไฟล์ `db.sqlite3` (ฐานข้อมูล) และโฟลเดอร์ `media/products/` (รูปสินค้า) รวมมาด้วยแล้ว ดังนั้น **ไม่ต้อง** รัน migrate หรือ seed ใหม่

```bash
# 1. เปิด Terminal/Command Prompt แล้ว cd เข้าโฟลเดอร์โปรเจค
cd path/to/Django

# 2. ติดตั้ง Dependencies (ต้องมี Python 3.10+ ติดตั้งแล้ว)
pip install -r requirements.txt

# 3. รันเซิร์ฟเวอร์
python manage.py runserver

# 4. เปิดเบราว์เซอร์ไปที่ http://127.0.0.1:8000/
```

> **สำคัญ:** ต้องคัดลอกโฟลเดอร์ทั้งหมดให้ครบ โดยเฉพาะ:
> - `db.sqlite3` — ฐานข้อมูล (ข้อมูลสินค้า, ออเดอร์, ผู้ใช้)
> - `media/products/` — รูปสินค้าทั้งหมด
>
> หากขาดไฟล์เหล่านี้ ข้อมูลจะไม่ตรงกับต้นฉบับและรูปสินค้าจะไม่แสดง

### วิธีที่ 2: เริ่มต้นใหม่ทั้งหมด (ข้อมูลตัวอย่าง)

ใช้วิธีนี้หากต้องการเริ่มจากฐานข้อมูลเปล่า พร้อมข้อมูลตัวอย่าง 10 รายการ (ไม่มีรูปสินค้า)

```bash
cd path/to/Django
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python seed.py
python manage.py runserver
```

> **หมายเหตุ:** หากใช้ Windows แล้ว `pip` หรือ `python` ไม่ทำงาน ให้ลองใช้ `py` แทน เช่น `py -m pip install -r requirements.txt`

---

## 1. ความต้องการของระบบ

| รายการ | เวอร์ชันขั้นต่ำ |
|--------|-----------------|
| Python | 3.10 ขึ้นไป |
| Django | 5.x |
| Pillow | (สำหรับรูปสินค้า) |
| qrcode | (สำหรับ QR ชำระเงิน) |

---

## 2. การติดตั้ง Python

### Windows
1. ดาวน์โหลด Python จาก https://www.python.org/downloads/
2. รันตัวติดตั้ง **เลือก "Add Python to PATH"** ก่อนกด Install Now
3. ตรวจสอบการติดตั้ง:
```bash
python --version
```

### macOS / Linux
```bash
# macOS (ใช้ Homebrew)
brew install python3

# Ubuntu / Debian
sudo apt update
sudo apt install python3 python3-pip
```

---

## 3. การติดตั้ง Django และ Dependencies

เปิด Terminal/Command Prompt แล้วรันคำสั่ง:

```bash
pip install django pillow qrcode
```

หรือหากมีปัญหา path บน Windows:
```bash
"C:\Users\<ชื่อผู้ใช้>\AppData\Local\Programs\Python\Python311\python.exe" -m pip install django pillow qrcode
```

ตรวจสอบว่า Django ติดตั้งสำเร็จ:
```bash
python -m django --version
```

---

## 4. การตั้งค่าโปรเจค

### 4.1 Clone หรือคัดลอกโปรเจค

คัดลอกโฟลเดอร์โปรเจคไปยังตำแหน่งที่ต้องการ แล้ว `cd` เข้าไป:

```bash
cd path/to/Django
```

### 4.2 สร้างฐานข้อมูล (Migration)

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4.3 เพิ่มข้อมูลตัวอย่าง + สร้าง Admin

```bash
python seed.py
```

สคริปต์นี้จะ:
- สร้างบัญชีผู้ดูแลระบบ: **Username:** `admin` / **Password:** `P@ssw0rd`
- เพิ่มสินค้าเครื่องสำอางตัวอย่าง 10 รายการ

### 4.4 ไฟล์ตั้งค่าสำคัญ (`cosmeticshop/settings.py`)

| การตั้งค่า | ค่า | คำอธิบาย |
|-----------|-----|---------|
| `DEBUG` | `True` | โหมดพัฒนา (ปิดเมื่อใช้งานจริง) |
| `LANGUAGE_CODE` | `'th'` | ภาษาเริ่มต้น |
| `TIME_ZONE` | `'Asia/Bangkok'` | เขตเวลา |
| `MEDIA_ROOT` | `media/` | โฟลเดอร์เก็บรูปสินค้า |
| `LOGIN_URL` | `/accounts/login/` | หน้า Login สำหรับลูกค้า |

---

## 5. การรันเซิร์ฟเวอร์

```bash
python manage.py runserver
```

เปิดเบราว์เซอร์ไปที่: **http://127.0.0.1:8000/**

> **หมายเหตุ Windows:** หาก `python` ไม่ทำงาน ให้ใช้ path เต็ม:
> ```bash
> "C:\Users\<ชื่อผู้ใช้>\AppData\Local\Programs\Python\Python311\python.exe" manage.py runserver
> ```

---

## 6. การใช้งานเว็บ - ฝั่งลูกค้า

### 6.1 หน้าแรก (โปรโมชัน)

เข้าถึงได้ที่: `http://127.0.0.1:8000/`

หน้าแรกแสดงโปรโมชันประจำเดือน สินค้าแนะนำ และจุดเด่นของร้าน

![หน้าแรก](screenshots/01_home.png)

---

### 6.2 สมัครสมาชิก

เข้าถึงได้ที่: `http://127.0.0.1:8000/accounts/register/`

กรอกชื่อผู้ใช้ รหัสผ่าน และยืนยันรหัสผ่าน แล้วกดสมัคร

![สมัครสมาชิก](screenshots/03_register.png)

---

### 6.3 เข้าสู่ระบบ

เข้าถึงได้ที่: `http://127.0.0.1:8000/accounts/login/`

![เข้าสู่ระบบ](screenshots/04_login.png)

---

### 6.4 เลือกซื้อสินค้า

เข้าถึงได้ที่: `http://127.0.0.1:8000/products/`

- ค้นหาสินค้าตามชื่อ/แบรนด์ หรือกรองตามหมวดหมู่
- เลือกจำนวนด้วยปุ่ม +/- แล้วกด "ใส่ตะกร้า"
- ระบบตรวจสอบจำนวนสต็อกคงเหลือก่อนเพิ่มตะกร้า

![หน้าสินค้า](screenshots/05_products_logged_in.png)

---

### 6.5 ตะกร้าสินค้า

เข้าถึงได้ที่: `http://127.0.0.1:8000/cart/`

- ดูรายการสินค้าในตะกร้า
- แก้ไขจำนวนหรือลบสินค้าออก
- แสดงจำนวนสต็อกคงเหลือ
- กด "ชำระเงิน" เพื่อไปหน้า Checkout

![ตะกร้าสินค้า](screenshots/06_cart.png)

---

### 6.6 ชำระเงิน (QR Code)

เข้าถึงได้ที่: `http://127.0.0.1:8000/cart/checkout/`

- แสดงสรุปรายการสั่งซื้อและยอดรวม
- แสดง QR Code สำหรับสแกนจ่ายเงิน (จำลอง)
- กด "ยืนยันการชำระเงิน" เพื่อยืนยันคำสั่งซื้อ

![ชำระเงิน](screenshots/07_checkout.png)

---

### 6.7 ติดตามสถานะคำสั่งซื้อ

เข้าถึงได้ที่: `http://127.0.0.1:8000/cart/my-orders/`

หลังชำระเงินเสร็จ ระบบจะพาไปหน้ารายละเอียดคำสั่งซื้อ ซึ่งแสดง:

- **Timeline สถานะ**: ชำระแล้ว → กำลังจัดเตรียม → กำลังจัดส่ง → จัดส่งสำเร็จ
- **เลขพัสดุ** (เมื่อ Admin ใส่ให้)
- รายการสินค้าและยอดรวม

![คำสั่งซื้อของฉัน](screenshots/09_my_orders.png)

![รายละเอียดคำสั่งซื้อ](screenshots/08_order_detail.png)

---

## 7. การใช้งานเว็บ - ฝั่งผู้ดูแลระบบ

### 7.1 เข้าสู่ระบบ Admin

เข้าถึงได้ที่: `http://127.0.0.1:8000/accounts/admin-login/`

| | |
|--|--|
| **Username** | `admin` |
| **Password** | `P@ssw0rd` |

![Admin Login](screenshots/10_admin_login.png)

---

### 7.2 จัดการสินค้า (เพิ่ม / แก้ไข / ลบ)

เข้าถึงได้ที่: `http://127.0.0.1:8000/admin-panel/`

- ดูรายการสินค้าทั้งหมดในตาราง
- ค้นหาตามชื่อ/แบรนด์ และกรองตามหมวดหมู่
- กดปุ่ม **แก้ไข** (ไอคอนดินสอ) เพื่อแก้ไขข้อมูลสินค้า
- กดปุ่ม **ลบ** (ไอคอนถังขยะ) → มี Modal ยืนยันก่อนลบ

![จัดการสินค้า](screenshots/11_admin_dashboard.png)

---

### 7.3 เพิ่มสินค้าใหม่

เข้าถึงได้ที่: `http://127.0.0.1:8000/admin-panel/create/`

กรอกข้อมูล: ชื่อสินค้า, แบรนด์, หมวดหมู่, รายละเอียด, ราคา, สต็อก และอัปโหลดรูปสินค้า

![เพิ่มสินค้า](screenshots/12_admin_add_product.png)

---

### 7.4 จัดการออเดอร์ (อัปเดตสถานะ + เลขพัสดุ)

เข้าถึงได้ที่: `http://127.0.0.1:8000/admin-panel/orders/`

- ดูคำสั่งซื้อทั้งหมดจากลูกค้า
- กรองตามสถานะได้
- อัปเดตสถานะคำสั่งซื้อ: `ชำระแล้ว` → `กำลังจัดเตรียม` → `กำลังจัดส่ง` → `จัดส่งสำเร็จ`
- ใส่เลขพัสดุเพื่อให้ลูกค้าติดตามได้

![จัดการออเดอร์](screenshots/13_admin_orders.png)

---

## 8. ระบบ 2 ภาษา

กดปุ่ม **TH | EN** ที่มุมขวาบนของ Navbar เพื่อสลับภาษา

| ภาษาไทย | English |
|---------|---------|
| ![TH](screenshots/01_home.png) | ![EN](screenshots/14_home_en.png) |

---

## 9. โครงสร้างโปรเจค

```
Django/
├── cosmeticshop/          # ตั้งค่าหลักของโปรเจค
│   ├── settings.py        # การตั้งค่า Django
│   ├── urls.py            # URL routing หลัก
│   └── wsgi.py
├── products/              # App จัดการสินค้า
│   ├── models.py          # Model: Product
│   ├── views.py           # Views: หน้าร้าน + Admin CRUD
│   ├── translations.py    # ข้อความ 2 ภาษา (TH/EN)
│   ├── context_processors.py  # ส่งภาษาไปทุก template
│   └── urls.py
├── cart/                  # App ตะกร้า + คำสั่งซื้อ
│   ├── models.py          # Model: CartItem, Order, OrderItem
│   ├── views.py           # Views: ตะกร้า, ชำระเงิน, ติดตามสถานะ
│   └── urls.py
├── accounts/              # App สมัครสมาชิก + Login
│   ├── views.py           # Views: Register, Login, Admin Login
│   └── urls.py
├── templates/             # HTML Templates (MVT)
│   ├── base.html          # Template หลัก (Navbar, CSS)
│   ├── shop/              # หน้าร้านค้า (home, products)
│   ├── cart/              # ตะกร้า, ชำระเงิน, ติดตามสถานะ
│   ├── accounts/          # Login, Register
│   └── products/          # หน้า Admin (จัดการสินค้า/ออเดอร์)
├── media/products/        # รูปสินค้าที่อัปโหลด
├── screenshots/           # ภาพหน้าจอประกอบ README
├── seed.py                # สคริปต์เพิ่มข้อมูลตัวอย่าง
├── manage.py              # Django CLI
└── db.sqlite3             # ฐานข้อมูล SQLite
```

---

## สรุปฟีเจอร์ทั้งหมด

| ฟีเจอร์                 | รายละเอียด                                        |
|---------              |-----------                                      |
| Django MVT            | Model-View-Template แยกชัดเจน                    |
| ฐานข้อมูล               | Product, CartItem, Order, OrderItem (SQLite)    |
| ค้นหา 2 เงื่อนไข         | ชื่อ/แบรนด์ + หมวดหมู่                              |
| CRUD สินค้า             | เพิ่ม/แก้ไข/ลบ (มี Modal ยืนยันก่อนลบ)                |
| อัปโหลดรูปสินค้า          | รองรับไฟล์รูปภาพ                                  |
| สมัครสมาชิก + Login     | แยก Login ลูกค้า / Admin                          |
| ตะกร้าสินค้า             | เลือกจำนวน, แก้ไข, ลบ, เช็คสต็อก                    |
| ชำระเงิน QR Code        | สร้าง QR Code จำลอง + ปุ่มยืนยัน                     |
| ติดตามสถานะ            | Timeline 4 ขั้นตอน + เลขพัสดุ                      |
| จัดการออเดอร์ (Admin)    | อัปเดตสถานะ + ใส่เลขพัสดุ                           |
| 2 ภาษา (TH/EN)        | สลับได้ทันทีจาก Navbar                             |
| UI Pastel             | Bootstrap 5 + ธีมสี Pastel                         |
