# M+ Software - Airflow Project

Repository ini berisi tentang proses pembuatan **Custom Module** pada **Odoo**. Pada dasarnya, ketika menginstal Odoo, aplikasi akan berjalan di **`http://localhost:8069/`**, namun kali ini aplikasi akan berjalan pada **`http://localhost:8070/`**. Jika ingin mengubah ke port default nya, maka silahkan ubah code pada file **`docker-compose.yml`** dan ubah baris **`8070:8069`** menjadi **`8069:8069`** atau silahkan ubah menjadi port lainnya.

---


## Project Structure

```
.
├── config/                                 # Folder setting config
│   └── odoo.conf                           # Berisi password master yang akan diinputsaat pertama kali buka app
├── custom-addons/                          # Berisi Custom Module
│   └── openacademy/                        # Costume module openacademy yang sudah dibuat
│       └── __init__.py                     # Menginisialisasi modul, import subpackage models & wizards
│       └── __manfest__.py                  # Deskripsi modul (name, version, dependencies, data, dll)
│       └── demo/                           # Folder demo.xml
│           └── demo.xml                    # berisi data demo (saat pertama kali buka app perlu di centang)
│       └── models/                         # Folder untuk menyimpan semua model Odoo
│           └── __init__.py                 # Import semua file model (course, session, partner)
│           └── models.py                   # Set up models (Course, Session)
│       └── security/                       # file-file yang mengatur akses user
│           └── ir.model.access.csv         # Mendefinisikan akses read, write, create, delete pada model tertentu.
│           └── openacademy_groups.xml      # Mendefinisikan Group akses
│           └── openacademy_rules.xml       # Mendefinisikan Rules akses.
│       └── views/                          # Folder untuk menyimpan semua view XML
│           └── views.xml                   # Semua view: tree, form, search, calendar, wizard, menuitem
│       └── wizards/                        # Folder untuk menyimpan wizard (TransientModel)
│           └── __init__.py                 # Import semua wizard
│           └── wizards.py                  # Set up wizards (add attendees)
├── docker-compose.yaml                     # Docker Compose setup untuk Odoo dan postgresql
└── README.md
```
<hr>

## Requirements

- Docker & Docker Compose
- Python packages 

<hr>

## Setup

1. **Mengambil template default penginstallan Odoo**.

2. **Melakukan Perubahan pada **`docker-compose.yml`** dengan mengubah baris **`8070:8069`** menjadi **`8069:8069`** atau silahkan ubah menjadi port lainnya. **

3. **Build Docker compose**:
```bash
docker-compose up -d
```

4. **Silahkan buka **`http://localhost:8069/`** atau sesuaikan dengan port yang sudah diubah di file docker compose**

5. ***Silahkan buat database baru dengan isi seperti ini***
```bash
master password: mynewmasterpassword, 
db -> my_odoo_db, 
email -> admin, 
password -> password
centang data demo
```

6. **Mengupgrade modul**
- jika mengupdate file Py maka perlu melakukan restart server melalui windows+R -> ketik services.msc -> oke -> cari odoo service -> klik kanan -> restart. Jika menggunakan docker cukup jalankan perintah docker-compose down dan docker-compose up -d setelah itu melakukan upgrade
- jika hanya file xml yang diubah maka bisa langsung ke upgrade:
	1. Akses Odoo (http://localhost:8070).
	2. Pergi ke menu Apps.
	3. Cari Open Academy.
	4. Klik tombol ... (tiga titik) pada modul.
	5. Pilih Upgrade.

7. **Setiap kali restart dan upgrade, perlu clear cache terlebih dahulu (ctrl+shift+R) agar tidak terkena errorbad request**

<hr>

## Usage

1. **Tampilan Utama**
    - Course
    ![Course](UI/Tampilan_Utama/Course.png)
    - Session
    ![Session](UI/Tampilan_Utama/session.png)
2. **Create Course**
    1. Klik Tombol New
    ![Klik Tombol New](UI/Create_Course/1..png)
    2. Lengkapi responsible, title dan description. Lalu Klik Save
    ![Lengkapi responsible, title dan description](UI/Create_Course/2..png)
3. **Create Session**
    1. Click halaman session lalu klik tombol new
    ![Klik Tombol New](UI/Create-Session/1.png)
    2. Input field sesuai kebutuhan dan klik add line
    ![Input fields](UI/Create-Session/2.png)
    3. centang attendees lalu select
    ![Pilih Attendees](UI/Create-Session/3.png)
    4. user akan masuk ke list attendees perhatikan progress bar bertambah
    ![Masuk List](UI/Create-Session/4.png)
    5. Peringatan ini akan muncul jika jumlah peserta yang kita tambahkan melebih number of seats
    ![Over number of seats](UI/Create-Session/5.png)
    6. Peringatan ini muncul jika number of seats diisi dengan negative
    ![Negative Number of Seats](UI/Create-Session/6.png)
4. **Duplicate Course**
    1. Centang course yang inigin di duplicate lalu klik *Action* lalu *duplicate*
    ![Centang Course](UI/Duplicate_Course/1.png)
    2. Course baru akan muncul
    ![List course](UI/Duplicate_Course/2.png)
5. **Advance View**
    1. Jika durasi dibawah 5 hari maka biru
    ![<5 hari](UI/Advance_View/1.png)
    2. Jika durasi antara 6-14 hari maka hitam seperti biasa
    ![5 < hari < 15](UI/Advance_View/2.png)
    3. Jika durasi melebihi 15 hari maka merah
    ![>15 hari](UI/Advance_View/3..png)
    4. Session Calendar
    ![Session Calendar](UI/Advance_View/4.png)
6. **Wizard Add Attendee**
    1. klik button *add attendees*
    ![add](UI/Wizards/1.png)
    2. klik button *add attendees*
    ![klik](UI/Wizards/2.png)
    3. user baru ditambahkan
    ![list](UI/Wizards/3.png)

<hr>