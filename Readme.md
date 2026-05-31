# Midnight Blog

Aplikasi blog sederhana berbasis Django yang terdiri dari halaman publik dan dashboard admin.

## Fitur

### Halaman Publik

* Home
* Daftar Artikel
* Detail Artikel
* Tentang Kami
* Kontak

### Dashboard Admin

* Login Admin
* Tambah Artikel
* Edit Artikel
* Hapus Artikel
* Kelola Kategori

## Teknologi

* Python
* Django
* SQLite
* Tailwind CSS

## Instalasi

1. Clone repository

```bash
git clone https://github.com/Thahiramskji/midnight-blog.git
```

2. Masuk ke folder project

```bash
cd midnight-blog
```

3. Buat virtual environment

```bash
python -m venv env
```

4. Aktifkan virtual environment

Windows:

```bash
env\Scripts\activate
```

5. Install dependency

```bash
pip install django pillow
```

6. Jalankan migration

```bash
python manage.py migrate
```

7. Jalankan server

```bash
python manage.py runserver
```

8. Buka browser

```text
http://127.0.0.1:8000/
```

## Admin

Akses dashboard admin:

```text
http://127.0.0.1:8000/admin/
```
