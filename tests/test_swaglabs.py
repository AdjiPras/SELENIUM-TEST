# File: tests/test_swaglabs.py (Final dengan Jeda dan Perbaikan Sinkronisasi)
import pytest
import time
from pages.login_page import MainPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Data Tes yang Valid
VALID_USERNAME = "standard_user"
VALID_PASSWORD = "secret_sauce"

def test_e2e_flow(driver):
    """Menguji alur end-to-end: Login, Add Item ke Cart, dan Navigasi ke Cart."""
    
    # Inisialisasi Page Object
    main_page = MainPage(driver)
    
    # ======================= 1. LOGIN =======================
    main_page.open_login_page()
    time.sleep(3) # Jeda setelah buka halaman
    
    print(f"\n[Langkah 1] Mencoba login dengan user: {VALID_USERNAME}")
    
    # --- Input Username ---
    driver.find_element(*main_page.USERNAME_INPUT).send_keys(VALID_USERNAME)
    time.sleep(3) # Jeda setelah input Username
    
    # --- Input Password ---
    driver.find_element(*main_page.PASSWORD_INPUT).send_keys(VALID_PASSWORD)
    time.sleep(3) # Jeda setelah input Password
    
    # --- Klik Login ---
    driver.find_element(*main_page.LOGIN_BUTTON).click()
    time.sleep(3) # Jeda setelah klik Login
    
    # Tunggu Explicit Wait hingga navigasi selesai ke halaman Inventory
    WebDriverWait(driver, 10).until(
        EC.url_to_be(MainPage.INVENTORY_URL) 
    )
    
    assert main_page.is_login_successful(), "Tes Gagal: Login tidak berhasil."
    print("Login berhasil dan di halaman produk.")
    time.sleep(3) # Jeda visual setelah validasi
    
    # ======================= 2. ADD TO CART =======================
    main_page.add_first_item_to_cart()
    time.sleep(3) # Jeda setelah klik Add to Cart (Penting untuk visualisasi aksi klik)
    
    # Explicit Wait untuk tombol 'Remove'
    try:
        # Menggunakan visibility_of_element_located untuk memastikan tombol terlihat
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(main_page.REMOVE_BTN) 
        )
    except:
        pass # Biarkan assertion di bawah yang menangkap kegagalan jika timeout
        
    assert main_page.is_item_added(), "Tes Gagal: Add to Cart tidak berhasil (Tombol Remove tidak muncul)."
    print("[Langkah 2] Item berhasil ditambahkan ke keranjang.")
    time.sleep(3) # Jeda visual setelah validasi
    
    # ======================= 3. GO TO CART =======================
    main_page.go_to_cart()
    time.sleep(3) # Jeda setelah klik ikon cart
    
    # Validasi URL Cart
    assert "cart.html" in driver.current_url, "Tes Gagal: Navigasi ke Cart Gagal."
    
    # Validasi Item di Cart
    assert main_page.is_item_in_cart(), "Tes Gagal: Item tidak ditemukan di halaman Cart."
    print("[Langkah 3] Berhasil melihat item di dalam keranjang.")

    # JEDA AKHIR
    print("Tes End-to-End LULUS. Menunggu 5 detik sebelum browser ditutup...")
    time.sleep(5)