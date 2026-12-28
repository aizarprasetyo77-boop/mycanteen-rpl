# Kebutuhan & User Story — MyCanteen

## Functional Requirements
- **FR-01 (Tambah Item):** Sebagai pembeli, saya ingin menambahkan item menu ke keranjang agar total pesanan terhitung otomatis.
- **FR-02 (Strategi Diskon):** Sebagai sistem/kasir, saya ingin menerapkan aturan diskon (tanpa diskon, diskon persentase) tanpa mengubah kode `Cart` (menerapkan OCP & DIP).

## Non-Functional Requirements
- **NFR-01 (Kualitas & CI):** Setiap Pull Request wajib menjalankan unit test otomatis melalui pipeline CI sebelum di-merge.

## Acceptance Criteria
- Subtotal item dihitung dari `price * qty`.
- Total keranjang tidak pernah bernilai negatif meskipun diskon melebihi 100%.
- Seluruh unit test lulus di GitHub Actions.
