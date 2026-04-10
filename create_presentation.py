"""
สร้าง Presentation สำหรับนำเสนอโปรเจค GlowUp Cosmetics Django E-Commerce
ใช้ template GlowUp Cosmetic.pptx เป็นฐาน + เพิ่มหน้าใหม่
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from lxml import etree
from copy import deepcopy
import os

TEMPLATE = "GlowUp Cosmetic.pptx"
OUTPUT = "GlowUp_Presentation_Final.pptx"
SCREENSHOTS_DIR = "screenshots"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

prs = Presentation(os.path.join(BASE_DIR, TEMPLATE))

# --- Helper Functions ---

def find_textboxes(slide):
    """Find all TextBox shapes in a slide"""
    return [s for s in slide.shapes if s.shape_type == 17]

def set_text(shape, text, font_name=None, font_size=None, bold=None, color=None):
    """Replace text in a shape, preserving original formatting"""
    tf = shape.text_frame
    # Get first run formatting
    orig_font = orig_size = orig_bold = orig_color = None
    for p in tf.paragraphs:
        for r in p.runs:
            orig_font = r.font.name
            orig_size = r.font.size
            orig_bold = r.font.bold
            try: orig_color = r.font.color.rgb
            except: pass
            break
        if orig_font: break

    # Clear all paragraphs except first, then clear first
    while len(tf.paragraphs) > 1:
        p = tf.paragraphs[-1]
        p._p.getparent().remove(p._p)
    # Clear first paragraph
    tf.paragraphs[0].clear()

    # Write new text
    lines = text.split('\n')
    for i, line in enumerate(lines):
        if i == 0:
            para = tf.paragraphs[0]
        else:
            para = tf.add_paragraph()
        run = para.add_run()
        run.text = line
        run.font.name = font_name or orig_font or "Inter"
        run.font.size = font_size or orig_size or Pt(18)
        run.font.bold = bold if bold is not None else (orig_bold if orig_bold is not None else True)
        c = color or orig_color
        if c:
            run.font.color.rgb = c

def add_img(slide, filename, left, top, width, height=None):
    """Add screenshot image to slide"""
    path = os.path.join(BASE_DIR, SCREENSHOTS_DIR, filename)
    if os.path.exists(path):
        if height:
            slide.shapes.add_picture(path, left, top, width, height)
        else:
            slide.shapes.add_picture(path, left, top, width=width)
    else:
        print(f"  Warning: {filename} not found")

def duplicate_slide(prs, slide_index):
    """Duplicate a slide and append it at the end"""
    template_slide = prs.slides[slide_index]
    slide_layout = template_slide.slide_layout
    new_slide = prs.slides.add_slide(slide_layout)

    # Remove default placeholders from new slide
    for ph in list(new_slide.placeholders):
        sp = ph._element
        sp.getparent().remove(sp)

    # Copy all shapes from template
    for shape in template_slide.shapes:
        el = deepcopy(shape._element)
        new_slide.shapes._spTree.append(el)

    # Copy slide background
    if template_slide.background.fill.type is not None:
        new_slide.background._element.attrib.update(
            template_slide.background._element.attrib
        )

    return new_slide

# ============================================================
# Store original slides for duplication reference
# Template has 11 slides (index 0-10)
# ============================================================
original_slides = list(prs.slides)

# ============================================================
# PLAN: 18 slides total
# Slides 1-11: modify existing template slides
# Slides 12-18: duplicate from template and modify
# ============================================================

# ==== SLIDE 1: ปกโปรเจค (Title) ====
s = original_slides[0]
for tb in find_textboxes(s):
    t = tb.text.strip()
    if "THIS MONTH" in t.upper():
        set_text(tb, "GLOWUP COSMETICS")
    elif "MAKEUP SALE" in t.upper():
        set_text(tb, "E-COMMERCE")
    elif "Beautiful Without" in t:
        set_text(tb, "ระบบ E-Commerce สำหรับร้านเครื่องสำอาง ด้วย Django Framework",
                font_size=Pt(28))
    elif "Paucek" in t:
        set_text(tb, "Django Web Application Project")
    elif t == "START":
        set_text(tb, "2025")

# ==== SLIDE 2: บทนำ (Introduction) ====
s = original_slides[1]
for tb in find_textboxes(s):
    t = tb.text.strip()
    if "Introduction" in t:
        set_text(tb, "บทนำ (Introduction)")
    elif "Everyone wants" in t:
        set_text(tb,
            "ในปัจจุบันธุรกิจ E-Commerce เติบโตอย่างรวดเร็ว โดยเฉพาะในอุตสาหกรรม"
            "เครื่องสำอาง ผู้บริโภคต้องการความสะดวกในการซื้อสินค้าออนไลน์ "
            "โปรเจคนี้จึงพัฒนาระบบ E-Commerce สำหรับร้านเครื่องสำอาง "
            "GlowUp Cosmetics ด้วย Django Framework รองรับ 2 ภาษา (ไทย/อังกฤษ) "
            "มีระบบตะกร้าสินค้า การชำระเงินผ่าน QR Code การติดตามคำสั่งซื้อ "
            "และระบบจัดการหลังบ้านสำหรับผู้ดูแลระบบ",
            font_size=Pt(17))
    elif "Exclusive promo" in t:
        set_text(tb, "พัฒนาด้วย Django MVT Architecture Pattern")
    elif "Valid throughout" in t:
        set_text(tb, "รองรับ 2 ภาษา: ไทย และ อังกฤษ สลับได้ทันที")
    elif "Economical solution" in t:
        set_text(tb, "ระบบแยก 2 บทบาท: ลูกค้า และ ผู้ดูแลระบบ")

# ==== SLIDE 3: วัตถุประสงค์ (Objectives) ====
s = original_slides[2]
for tb in find_textboxes(s):
    t = tb.text.strip()
    if "Why is this" in t:
        set_text(tb, "วัตถุประสงค์ (Objectives)")
    elif "This promo not only" in t:
        set_text(tb,
            "พัฒนาเว็บแอปพลิเคชัน E-Commerce สำหรับร้านเครื่องสำอาง "
            "ที่มีระบบจัดการครบวงจร ตั้งแต่การเลือกซื้อสินค้าจนถึง "
            "การติดตามคำสั่งซื้อ พร้อมรองรับการใช้งาน 2 ภาษา",
            font_size=Pt(18))
    elif "Products from top" in t:
        set_text(tb, "พัฒนาระบบ CRUD จัดการสินค้าเครื่องสำอาง 5 หมวดหมู่")
    elif "Limited offer" in t:
        set_text(tb, "พัฒนาระบบตะกร้า ชำระเงิน QR Code และติดตามสถานะ")
    elif "Available for personal" in t:
        set_text(tb, "พัฒนาระบบ Admin Panel + ระบบสองภาษา TH/EN")

# ==== SLIDE 4: ขอบเขตโปรเจค (Scope) ====
s = original_slides[3]
for tb in find_textboxes(s):
    t = tb.text.strip()
    if "Products Offered" in t:
        set_text(tb, "ขอบเขตโปรเจค (Scope)")
    elif t == "Foundation":
        set_text(tb, "ฝั่งลูกค้า")
    elif "$10" in t:
        set_text(tb, "8", font_size=Pt(40))
    elif "Starting from" in t:
        set_text(tb, "Views / ฟังก์ชัน")
    elif t == "Lipstick":
        set_text(tb, "ฝั่งแอดมิน")
    elif "50%" in t:
        set_text(tb, "6", font_size=Pt(40))
    elif "DISCOUNT" in t:
        set_text(tb, "Views / ฟังก์ชัน")
    elif t == "Mascara":
        set_text(tb, "สมัคร/เข้าสู่ระบบ")
    elif "Buy 2 get 1" in t:
        set_text(tb, "4 Views + Auth")

# ==== SLIDE 5: เทคโนโลยี (Technologies) ====
s = original_slides[4]
for tb in find_textboxes(s):
    t = tb.text.strip()
    if "How to Get" in t:
        set_text(tb, "เทคโนโลยีที่ใช้ (Technologies)")
    elif "Taking advantage" in t:
        set_text(tb,
            "Backend: Django 5.x + Python 3.11  |  Frontend: Bootstrap 5.3 + Font Awesome 6.4\n"
            "Database: SQLite3  |  Libraries: Pillow (รูปภาพ), qrcode (QR ชำระเงิน)\n"
            "Authentication: Django Built-in User Model + Session",
            font_size=Pt(17))
    elif "$100" in t:
        set_text(tb, "MVT", font_size=Pt(48))
    elif "Enjoy additional" in t:
        set_text(tb, "Model-View-Template Pattern")
    elif "reallygreatsite.com" in t:
        set_text(tb, "Product, CartItem, Order, OrderItem")
    elif "Visit our website" in t:
        set_text(tb, "4 Models")
    elif "MAKEUPSALE" in t:
        set_text(tb, "15 Templates + base.html")
    elif "Use promo code" in t:
        set_text(tb, "Templates")

# ==== SLIDE 6: สถาปัตยกรรม (Architecture) ====
s = original_slides[5]
for tb in find_textboxes(s):
    t = tb.text.strip()
    if "Customer Testimonials" in t:
        set_text(tb, "สถาปัตยกรรมระบบ (Architecture)")
    elif "97%" in t:
        set_text(tb, "3", font_size=Pt(48))
    elif "Of customers" in t:
        set_text(tb, "Django Apps")
    elif "This promo is very" in t:
        set_text(tb,
            "products app → จัดการสินค้า + Admin CRUD + หน้าร้าน\n"
            "cart app → ตะกร้า, สั่งซื้อ, ชำระเงิน, ติดตามคำสั่งซื้อ\n"
            "accounts app → สมัครสมาชิก, เข้าสู่ระบบ, Admin Login",
            font_size=Pt(17))
    elif "Highly recommended" in t:
        set_text(tb, "URL Routing แยกตาม App: /, /cart/, /accounts/")
    elif "Product as described" in t:
        set_text(tb, "Template Inheritance: base.html → child templates")

# ==== SLIDE 7: Demo หน้าแรก + สินค้า ====
s = original_slides[6]
for tb in find_textboxes(s):
    t = tb.text.strip()
    if "Benefits of this" in t:
        set_text(tb, "Demo: หน้าแรกและสินค้า")
    elif "Affordable prices" in t:
        set_text(tb, "หน้าแรก: แสดงสินค้าแนะนำ 4 ชิ้น + โปรโมชัน")
    elif "The latest collection" in t:
        set_text(tb, "หน้าสินค้า: ค้นหาตามชื่อ/แบรนด์ + กรอง 5 หมวดหมู่")
    elif "Free shipping" in t:
        set_text(tb, "แสดงราคา จำนวนคงเหลือ ปุ่มเพิ่มตะกร้า")
    elif "Genuine products" in t:
        set_text(tb, "รองรับรูปสินค้า + Placeholder เมื่อไม่มีรูป")

# Add screenshot
add_img(s, "01_home.png", Emu(800000), Emu(3800000), Emu(7200000), Emu(4800000))

# ==== SLIDE 8: Demo ตะกร้าและชำระเงิน ====
s = original_slides[7]
for tb in find_textboxes(s):
    t = tb.text.strip()
    if "Economical Shopping" in t:
        set_text(tb, "Demo: ตะกร้าและชำระเงิน")
    elif "Maximize this promo" in t:
        set_text(tb,
            "ระบบตะกร้าสินค้ารองรับการเพิ่ม/ลด/ลบสินค้า ตรวจสอบ Stock "
            "ก่อนสั่งซื้อทุกขั้นตอน ชำระเงินผ่าน QR Code (Demo) "
            "สร้างคำสั่งซื้ออัตโนมัติและหักจำนวน Stock ทันที",
            font_size=Pt(16))
    elif "Make a list" in t:
        set_text(tb, "เพิ่ม/ลดจำนวน + ตรวจสอบ Stock อัตโนมัติ")
    elif "Look for additional" in t:
        set_text(tb, "QR Code Payment (สร้างด้วย qrcode library)")
    elif "Compare products" in t:
        set_text(tb, "สร้าง Order + OrderItems + หัก Stock ทันที")

# Add screenshots
add_img(s, "06_cart.png", Emu(10000000), Emu(1500000), Emu(6500000), Emu(4000000))
add_img(s, "07_checkout.png", Emu(10000000), Emu(5800000), Emu(6500000), Emu(4000000))

# ==== SLIDE 9: Demo ติดตามคำสั่งซื้อ ====
s = original_slides[8]
for tb in find_textboxes(s):
    t = tb.text.strip()
    if "Invite Friends" in t:
        set_text(tb, "Demo: ติดตามคำสั่งซื้อ")
    elif "Enjoy this promo" in t:
        set_text(tb,
            "ลูกค้าดูรายการคำสั่งซื้อทั้งหมดได้ แต่ละคำสั่งซื้อ"
            "แสดง Timeline 4 ขั้นตอน: ชำระแล้ว → จัดเตรียม → "
            "จัดส่ง → สำเร็จ พร้อมแสดงเลข Tracking Number",
            font_size=Pt(17))
    elif "Special bonus" in t:
        set_text(tb, "Timeline แสดงสถานะ 4 ขั้นตอนแบบ Visual")
    elif "Refer friends" in t:
        set_text(tb, "Badge สีตามสถานะ: เหลือง/ฟ้า/น้ำเงิน/เขียว")
    elif "More purchases" in t:
        set_text(tb, "แสดง Tracking Number + วันที่อัปเดตล่าสุด")

add_img(s, "08_order_detail.png", Emu(9500000), Emu(4000000), Emu(6500000), Emu(5500000))

# ==== SLIDE 10: Demo Admin Panel ====
s = original_slides[9]
for tb in find_textboxes(s):
    t = tb.text.strip()
    if "Contact us" in t:
        set_text(tb, "Demo: Admin Panel")
    elif "Don't miss" in t:
        set_text(tb,
            "ผู้ดูแลระบบ (Superuser) เข้าสู่ระบบผ่านหน้า Admin Login แยกต่างหาก "
            "จัดการสินค้า CRUD (เพิ่ม แก้ไข ลบ) พร้อมอัปโหลดรูปภาพ "
            "จัดการคำสั่งซื้อ อัปเดตสถานะ เพิ่มเลข Tracking "
            "Navbar สีเขียวแยกจากหน้าลูกค้าอย่างชัดเจน",
            font_size=Pt(17))
    elif "+123" in t:
        set_text(tb, "CRUD สินค้า")
    elif "Phone Number" in t:
        set_text(tb, "Product Mgmt")
    elif "hello@" in t:
        set_text(tb, "อัปเดตสถานะ + Tracking")
    elif t == "Email":
        set_text(tb, "Order Mgmt")
    elif "@reallygreatsite" in t:
        set_text(tb, "Django Superuser Check")
    elif "Social Media" in t:
        set_text(tb, "Authentication")

# ==== SLIDE 11: (keep as decorative transition — add Thank You later) ====
# We'll modify slide 11 last

# ============================================================
# NOW ADD NEW SLIDES by duplicating existing ones
# ============================================================

# ==== SLIDE 12: Demo Admin Dashboard (duplicate slide 7 layout) ====
s12 = duplicate_slide(prs, 6)  # copy layout from slide 7
for tb in find_textboxes(s12):
    t = tb.text.strip()
    if "Benefits of this" in t or "Demo:" in t:
        set_text(tb, "Demo: จัดการสินค้า (Admin)")
    elif "Affordable" in t or "หน้าแรก" in t:
        set_text(tb, "ตาราง: รูปภาพ, ชื่อ, แบรนด์, หมวด, ราคา, คงเหลือ")
    elif "The latest" in t or "หน้าสินค้า" in t:
        set_text(tb, "ค้นหา + กรองหมวดหมู่ในหน้า Admin")
    elif "Free shipping" in t or "แสดงราคา" in t:
        set_text(tb, "เพิ่มสินค้าใหม่พร้อมอัปโหลดรูปภาพ (Pillow)")
    elif "Genuine" in t or "รองรับรูป" in t:
        set_text(tb, "แก้ไข/ลบสินค้า ด้วยปุ่ม Action ในแต่ละแถว")

add_img(s12, "11_admin_dashboard.png", Emu(800000), Emu(3800000), Emu(7200000), Emu(4800000))

# ==== SLIDE 13: Demo Admin Orders (duplicate slide 8 layout) ====
s13 = duplicate_slide(prs, 7)
for tb in find_textboxes(s13):
    t = tb.text.strip()
    if "Economical" in t or "Demo:" in t:
        set_text(tb, "Demo: จัดการคำสั่งซื้อ (Admin)")
    elif "Maximize" in t or "ระบบตะกร้า" in t:
        set_text(tb,
            "Admin สามารถดูคำสั่งซื้อทั้งหมด กรองตามสถานะ "
            "อัปเดตสถานะคำสั่งซื้อ (ชำระแล้ว→จัดเตรียม→จัดส่ง→สำเร็จ) "
            "และเพิ่มเลข Tracking Number สำหรับลูกค้าติดตามพัสดุ",
            font_size=Pt(16))
    elif "Make a list" in t or "เพิ่ม/ลด" in t:
        set_text(tb, "กรองคำสั่งซื้อตามสถานะ 4 ระดับ")
    elif "Look for" in t or "QR Code" in t:
        set_text(tb, "อัปเดตสถานะ: paid → preparing → shipped → delivered")
    elif "Compare" in t or "สร้าง Order" in t:
        set_text(tb, "เพิ่ม/แก้ไข Tracking Number ให้ลูกค้า")

add_img(s13, "13_admin_orders.png", Emu(10000000), Emu(1500000), Emu(6500000), Emu(4000000))
add_img(s13, "12_admin_add_product.png", Emu(10000000), Emu(5800000), Emu(6500000), Emu(4000000))

# ==== SLIDE 14: ระบบสองภาษา (duplicate slide 5 layout) ====
s14 = duplicate_slide(prs, 4)
for tb in find_textboxes(s14):
    t = tb.text.strip()
    if "How to Get" in t or "เทคโนโลยี" in t:
        set_text(tb, "ระบบสองภาษา (Bilingual)")
    elif "Taking advantage" in t or "Backend:" in t:
        set_text(tb,
            "ไฟล์ translations.py เก็บข้อความ 150+ keys แยก TH/EN\n"
            "Context Processor ฉีดตัวแปร {{ t }} เข้าทุก template อัตโนมัติ\n"
            "สลับภาษาผ่าน URL /lang/th/ หรือ /lang/en/ เก็บใน Session",
            font_size=Pt(17))
    elif "$100" in t or "MVT" in t:
        set_text(tb, "150+", font_size=Pt(42))
    elif "Enjoy additional" in t or "Model-View" in t:
        set_text(tb, "Translation Keys ทั้งหมด")
    elif "reallygreatsite" in t or "Product, Cart" in t:
        set_text(tb, "สลับ TH ↔ EN ผ่าน Session ทันที")
    elif "Visit our" in t or "4 Models" in t:
        set_text(tb, "Session Switch")
    elif "MAKEUPSALE" in t or "15 Templates" in t:
        set_text(tb, "{{ t.key_name }} ในทุก Template")
    elif "Use promo" in t or "Templates" == t:
        set_text(tb, "Template Tag")

add_img(s14, "01_home.png", Emu(1200000), Emu(6000000), Emu(5500000), Emu(3500000))
add_img(s14, "14_home_en.png", Emu(7200000), Emu(6000000), Emu(5500000), Emu(3500000))

# ==== SLIDE 15: Authentication & Security (duplicate slide 2 layout) ====
s15 = duplicate_slide(prs, 1)
for tb in find_textboxes(s15):
    t = tb.text.strip()
    if "Introduction" in t or "บทนำ" in t:
        set_text(tb, "ระบบ Authentication")
    elif "Everyone wants" in t or "ในปัจจุบัน" in t:
        set_text(tb,
            "ใช้ Django Built-in User Model แบ่ง 2 บทบาท: ลูกค้า (User ปกติ) "
            "และ Admin (Superuser) มีหน้า Login แยกกัน "
            "Admin views ป้องกันด้วย @user_passes_test(is_superuser) "
            "ทุก form มี CSRF Protection และตรวจสอบ ownership ของ CartItem",
            font_size=Pt(17))
    elif "Exclusive" in t or "พัฒนาด้วย" in t:
        set_text(tb, "Django Built-in User + Session Authentication")
    elif "Valid throughout" in t or "รองรับ 2 ภาษา" in t:
        set_text(tb, "Admin Login แยก + Superuser Check ทุก View")
    elif "Economical" in t or "ระบบแยก 2" in t:
        set_text(tb, "CSRF Protection + User Ownership Validation")

add_img(s15, "04_login.png", Emu(11000000), Emu(2500000), Emu(5500000), Emu(4000000))
add_img(s15, "10_admin_login.png", Emu(11000000), Emu(6800000), Emu(5500000), Emu(3000000))

# ==== SLIDE 16: Database Design (duplicate slide 3 layout) ====
s16 = duplicate_slide(prs, 2)
for tb in find_textboxes(s16):
    t = tb.text.strip()
    if "Why is this" in t or "วัตถุประสงค์" in t:
        set_text(tb, "Database Design (ERD)")
    elif "This promo not only" in t or "พัฒนาเว็บ" in t:
        set_text(tb,
            "Product → name, brand, category (5 choices), price, stock, image\n"
            "CartItem → FK(User), FK(Product), quantity [unique_together]\n"
            "Order → FK(User), total_price, status (4 choices), tracking_number\n"
            "OrderItem → FK(Order), FK(Product), quantity, price (snapshot)",
            font_size=Pt(16))
    elif "Products from top" in t or "พัฒนาระบบ CRUD" in t:
        set_text(tb, "Product ← CartItem → User (ตะกร้าสินค้า)")
    elif "Limited offer" in t or "พัฒนาระบบตะกร้า" in t:
        set_text(tb, "Order ← OrderItem → Product (คำสั่งซื้อ)")
    elif "Available for" in t or "พัฒนาระบบ Admin" in t:
        set_text(tb, "User → Order, CartItem (ความสัมพันธ์ FK)")

# ==== SLIDE 17: สรุปผล (duplicate slide 5 layout) ====
s17 = duplicate_slide(prs, 5)
for tb in find_textboxes(s17):
    t = tb.text.strip()
    if "Customer" in t or "สถาปัตยกรรม" in t:
        set_text(tb, "สรุปผลการพัฒนา")
    elif "97%" in t or "3" == t:
        set_text(tb, "100%", font_size=Pt(40))
    elif "Of customers" in t or "Django Apps" in t:
        set_text(tb, "ฟีเจอร์ครบตามวัตถุประสงค์")
    elif "This promo is very" in t or "products app" in t:
        set_text(tb,
            "พัฒนาระบบ E-Commerce ครบวงจร: 4 Models, 18 Views, "
            "15 Templates, 24 URL Routes, 150+ Translation Keys "
            "รองรับ 2 ภาษา มีระบบ Admin Panel จัดการสินค้าและคำสั่งซื้อ",
            font_size=Pt(17))
    elif "Highly recommended" in t or "URL Routing" in t:
        set_text(tb, "ตัวเลขสำคัญ: 4 Models | 18 Views | 15 Templates")
    elif "Product as described" in t or "Template Inheritance" in t:
        set_text(tb, "ระบบพร้อมใช้งาน: สมัคร ซื้อ ชำระ ติดตาม จัดการ")

# ==== SLIDE 18: ปัญหา/ข้อเสนอแนะ + Thank You (duplicate slide 9 layout) ====
s18 = duplicate_slide(prs, 9)
for tb in find_textboxes(s18):
    t = tb.text.strip()
    if "Contact us" in t or "Demo:" in t:
        set_text(tb, "Thank You")
    elif "Don't miss" in t or "ผู้ดูแล" in t:
        set_text(tb,
            "ข้อเสนอแนะเพื่อพัฒนาต่อ:\n"
            "• เพิ่มระบบชำระเงินจริง (PromptPay API)\n"
            "• เพิ่มระบบรีวิวสินค้าและให้คะแนน\n"
            "• Deploy ขึ้น Production Server\n"
            "• เพิ่ม Unit Test และ Integration Test",
            font_size=Pt(17))
    elif "+123" in t or "CRUD" in t:
        set_text(tb, "Q & A")
    elif "Phone Number" in t or "Product Mgmt" in t:
        set_text(tb, "ถาม-ตอบ")
    elif "hello@" in t or "อัปเดต" in t:
        set_text(tb, "GlowUp Cosmetics E-Commerce")
    elif t == "Email" or "Order Mgmt" in t:
        set_text(tb, "Project")
    elif "@reallygreatsite" in t or "Django Superuser" in t:
        set_text(tb, "Django + Bootstrap 5 + SQLite3")
    elif "Social Media" in t or "Authentication" == t:
        set_text(tb, "Tech Stack")

# ==== Modify original SLIDE 11 as transition/divider ====
s11 = original_slides[10]
# Add a big centered textbox
txBox = s11.shapes.add_textbox(Emu(4000000), Emu(1500000), Emu(10000000), Emu(3000000))
tf = txBox.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.alignment = PP_ALIGN.CENTER
run = p.add_run()
run.text = "Demo Screenshots"
run.font.name = "Montserrat"
run.font.size = Pt(56)
run.font.bold = True
run.font.color.rgb = RGBColor(0x9D, 0x24, 0x3F)

p2 = tf.add_paragraph()
p2.alignment = PP_ALIGN.CENTER
r2 = p2.add_run()
r2.text = "ภาพหน้าจอจากระบบจริง"
r2.font.name = "Inter"
r2.font.size = Pt(28)
r2.font.bold = True
r2.font.color.rgb = RGBColor(0x36, 0x21, 0x26)

# Add a few sample screenshots in a grid on slide 11
add_img(s11, "02_products.png", Emu(1500000), Emu(5000000), Emu(5000000), Emu(3200000))
add_img(s11, "05_products_logged_in.png", Emu(7000000), Emu(5000000), Emu(5000000), Emu(3200000))
add_img(s11, "09_my_orders.png", Emu(12500000), Emu(5000000), Emu(5000000), Emu(3200000))

# ============================================================
# Save the final presentation
# ============================================================
output_path = os.path.join(BASE_DIR, OUTPUT)
prs.save(output_path)
print(f"Presentation saved to: {output_path}")
print(f"Total slides: {len(prs.slides)}")
print("\nSlide order:")
print("  1. ปกโปรเจค (Title)")
print("  2. บทนำ (Introduction)")
print("  3. วัตถุประสงค์ (Objectives)")
print("  4. ขอบเขตโปรเจค (Scope)")
print("  5. เทคโนโลยีที่ใช้ (Technologies)")
print("  6. สถาปัตยกรรมระบบ (Architecture)")
print("  7. Demo: หน้าแรกและสินค้า + Screenshot")
print("  8. Demo: ตะกร้าและชำระเงิน + Screenshots")
print("  9. Demo: ติดตามคำสั่งซื้อ + Screenshot")
print(" 10. Demo: Admin Panel Overview")
print(" 11. Demo Screenshots (รวมภาพ)")
print(" 12. Demo: จัดการสินค้า (Admin) + Screenshot")
print(" 13. Demo: จัดการคำสั่งซื้อ (Admin) + Screenshots")
print(" 14. ระบบสองภาษา (Bilingual) + Screenshots TH/EN")
print(" 15. ระบบ Authentication + Screenshots Login")
print(" 16. Database Design (ERD)")
print(" 17. สรุปผลการพัฒนา")
print(" 18. Thank You / Q&A + ข้อเสนอแนะ")
