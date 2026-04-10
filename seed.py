import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cosmeticshop.settings')
django.setup()

from django.contrib.auth.models import User
from products.models import Product

# Create admin user: admin / P@ssw0rd
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', '', 'P@ssw0rd')
    print('Created admin user')

# Seed products
Product.objects.all().delete()
data = [
    ('Vitamin C Serum', 'Garnier', 'skincare', 'เซรั่มวิตามินซี ลดจุดด่างดำ ผิวกระจ่างใส', 359, 25),
    ('Cleansing Water', 'Biore', 'skincare', 'คลีนซิ่งทำความสะอาดเครื่องสำอาง อ่อนโยน', 199, 40),
    ('Sunscreen SPF50', 'Anessa', 'skincare', 'กันแดดเนื้อบางเบา กันน้ำ ไม่อุดตัน', 890, 15),
    ('Matte Lipstick', 'MAC', 'makeup', 'ลิปสติกเนื้อแมท สีสวยติดทนนาน', 750, 30),
    ('Oil Control Powder', 'Coty', 'makeup', 'แป้งฝุ่นคุมมัน ผิวเรียบเนียนตลอดวัน', 290, 50),
    ('Waterproof Mascara', 'Maybelline', 'makeup', 'มาสคาร่ากันน้ำ ขนตายาวหนาเด้ง', 299, 35),
    ('Daisy Perfume', 'Marc Jacobs', 'perfume', 'น้ำหอมกลิ่นดอกไม้ หอมสดชื่นติดทน', 2500, 10),
    ('Body Lotion', 'Vaseline', 'bodycare', 'โลชั่นบำรุงผิวเนียนนุ่ม ชุ่มชื้น 24 ชม.', 189, 60),
    ('Anti Hair Loss Shampoo', 'Pantene', 'haircare', 'แชมพูสูตรเข้มข้น ลดผมร่วง บำรุงราก', 259, 45),
    ('Night Cream', 'Olay', 'skincare', 'ครีมบำรุงผิวหน้าก่อนนอน ลดริ้วรอย', 599, 20),
]

for name, brand, cat, desc, price, stock in data:
    Product.objects.create(name=name, brand=brand, category=cat, description=desc, price=price, stock=stock)

print(f'Added {Product.objects.count()} products')
