# Laporan Praktikum Pemrograman Web - Pertemuan 7

## Category & Product REST API

### Identitas Praktikan

- Nama: Afrilia Dwi Amnesti
- NIM: 123140079
- Program Studi: Teknik Informatika

## 1. Deskripsi Aplikasi

Category & Product REST API merupakan aplikasi backend
untuk mengelola data kategori dan produk.

Aplikasi ini menggunakan framework Pyramid dan database
PostgreSQL dengan SQLAlchemy sebagai ORM.

Sistem memiliki dua model utama, yaitu Category dan Product.

## 2. Relasi Model

Aplikasi menerapkan relasi One-to-Many.

Satu kategori dapat memiliki banyak produk,
sedangkan satu produk hanya memiliki satu kategori.

Relasi tersebut menggunakan foreign key category_id
pada tabel products yang mengarah ke tabel categories.

## 3. Teknologi

- Python
- Pyramid
- PostgreSQL
- SQLAlchemy
- Alembic
- Marshmallow
- Pytest
- WebTest

## 4. Instalasi

Buat virtual environment:

```bash
python -m venv venv
