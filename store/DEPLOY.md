# Deploy TTshop ฟรีบน PythonAnywhere

เว็บจะอยู่ที่ `https://<username>.pythonanywhere.com`
(แทน `<username>` ด้วยชื่อผู้ใช้ PythonAnywhere ของคุณทุกจุดในไฟล์นี้)

---

## 1. สมัครบัญชี
1. ไปที่ https://www.pythonanywhere.com/registration/register/beginner/
2. สมัครแบบ **Beginner (ฟรี)** ไม่ต้องใช้บัตรเครดิต

## 2. ดึงโค้ดและติดตั้ง (แท็บ **Consoles → Bash**)

copy ไปวางทีละบล็อก:

```bash
git clone https://github.com/Nakab20000/TTshop.git
cd ~/TTshop/store

python3.13 -m venv ~/.venvs/ttshop
source ~/.venvs/ttshop/bin/activate
pip install -r requirements.txt

python manage.py migrate
python manage.py collectstatic --noinput
mkdir -p media
```

สร้างบัญชีแอดมิน (ใช้ login ที่ `/admin-login/`):

```bash
python manage.py createsuperuser
```

สร้าง Secret key แล้ว **copy เก็บไว้** ใช้ในขั้นที่ 3:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

## 3. ตั้งค่าเว็บ (แท็บ **Web**)

1. กด **Add a new web app** → Next → เลือก **Manual configuration** (ห้ามเลือก "Django") → เลือก **Python 3.13**
2. หัวข้อ **Virtualenv** ใส่: `/home/<username>/.venvs/ttshop`
3. หัวข้อ **Code**:
   - Source code: `/home/<username>/TTshop/store`
   - Working directory: `/home/<username>/TTshop/store`
4. กดลิงก์ **WSGI configuration file** แล้ว **ลบของเดิมทั้งหมด** วางโค้ดนี้แทน (แก้ `<username>` และ `<SECRET_KEY>`):

```python
import os
import sys

path = '/home/<username>/TTshop/store'
if path not in sys.path:
    sys.path.insert(0, path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'store.settings'
os.environ['DJANGO_SECRET_KEY'] = '<SECRET_KEY>'
os.environ['DJANGO_DEBUG'] = 'False'
os.environ['DJANGO_ALLOWED_HOSTS'] = '<username>.pythonanywhere.com'
os.environ['DJANGO_CSRF_TRUSTED_ORIGINS'] = 'https://<username>.pythonanywhere.com'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

   กด **Save**

5. หัวข้อ **Static files** เพิ่ม 2 แถว:

| URL | Directory |
|---|---|
| `/static/` | `/home/<username>/TTshop/store/staticfiles` |
| `/media/` | `/home/<username>/TTshop/store/media` |

6. หัวข้อ **Security** เปิด **Force HTTPS**
7. กดปุ่มเขียว **Reload** ด้านบน แล้วเปิด `https://<username>.pythonanywhere.com`

---

## (ถ้าต้องการ) ย้ายสินค้าและรูปที่มีในเครื่องขึ้นไป

ฐานข้อมูลและรูปไม่ได้อยู่ใน GitHub (เพื่อไม่ให้ข้อมูลแอดมินหลุดสู่สาธารณะ) ถ้าอยากได้สินค้าเดิม:

1. แท็บ **Files** → ไปที่ `/home/<username>/TTshop/store/`
2. อัปโหลด `c:\demoapp2\store\db.sqlite3` ทับไฟล์เดิม (บัญชีแอดมินในเครื่องก็จะใช้ได้ด้วย)
3. เข้าโฟลเดอร์ `media/` → สร้างโฟลเดอร์ `products` → อัปโหลดรูปจาก `c:\demoapp2\store\media\products\`
4. แท็บ **Web** → **Reload**

---

## อัปเดตเว็บหลังแก้โค้ด

1. ในเครื่อง: `git add -A`, `git commit -m "..."` แล้ว `git push`
2. ใน Bash console ของ PythonAnywhere:

```bash
cd ~/TTshop && git pull
source ~/.venvs/ttshop/bin/activate
cd store
python manage.py migrate
python manage.py collectstatic --noinput
```

3. แท็บ **Web** → **Reload**

## ข้อควรรู้ (บัญชีฟรี)
- ต้องเข้าไปกด **"Run until 3 months from today"** ในแท็บ Web ทุก 3 เดือน ไม่งั้นเว็บจะถูกปิด
- ถ้าเว็บขึ้น error ให้ดูที่แท็บ Web → **Error log**
