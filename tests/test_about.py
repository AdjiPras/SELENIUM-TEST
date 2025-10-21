# File: tests/test_about.py (Dengan Jeda Visual di Setiap Aksi)
import pytest
import time
from pages.login_page import MainPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Data Tes yang Valid (Diperlukan untuk Login)
VALID_USERNAME = "standard_user"
VALID_PASSWORD = "secret_sauce"
EXPECTED_ABOUT_URL_PARTIAL = "saucelabs.com" # URL yang diharapkan dari link About

def test_about_menu_navigation(driver):
    """Menguji navigasi dari halaman Inventory ke halaman About melalui menu sidebar."""
    
    main_page = MainPage(driver)
    
    # ======================= 1. LOGIN =======================
    main_page.open_login_page()
    time.sleep(3) # Jeda setelah buka halaman
    
    print("\n[Langkah 1] Mencoba Login...")
    
    # --- Input Username ---
    driver.find_element(*main_page.USERNAME_INPUT).send_keys(VALID_USERNAME)
    time.sleep(3) # Jeda setelah input Username
    
    # --- Input Password ---
    driver.find_element(*main_page.PASSWORD_INPUT).send_keys(VALID_PASSWORD)
    time.sleep(3) # Jeda setelah input Password
    
    # --- Klik Login ---
    driver.find_element(*main_page.LOGIN_BUTTON).click()
    time.sleep(3) # Jeda setelah klik Login
    
    # Tunggu navigasi ke halaman Inventory
    WebDriverWait(driver, 10).until(
        EC.url_to_be(MainPage.INVENTORY_URL) 
    )
    assert main_page.is_login_successful(), "Tes Gagal: Login tidak berhasil sebelum menguji menu."
    print("[Langkah 1] Berhasil Login ke Halaman Produk.")
    time.sleep(3) # Jeda visual setelah validasi Login
    
    # ======================= 2. NAVIGASI MENU ABOUT =======================
    
    # --- Buka Hamburger Menu ---
    main_page.click_hamburger_menu()
    time.sleep(3) # Jeda setelah klik menu
    
    # Tunggu sidebar muncul dan link 'About' terlihat
    WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located(main_page.ABOUT_LINK)
    )
    print("[Langkah 2] Menu Sidebar berhasil dibuka.")
    time.sleep(3) # Jeda visual sebelum klik About
    
    # --- Klik Link About ---
    main_page.click_about_link()
    time.sleep(3) # Jeda setelah klik About
    
    # Tunggu hingga URL berubah ke halaman Saucelabs
    WebDriverWait(driver, 10).until(
        EC.url_contains(EXPECTED_ABOUT_URL_PARTIAL) 
    )
    
    # ======================= 3. VALIDASI =======================
    assert EXPECTED_ABOUT_URL_PARTIAL in driver.current_url, \
        f"Tes Navigasi Gagal: URL tidak mengarah ke halaman About ({EXPECTED_ABOUT_URL_PARTIAL}). URL saat ini: {driver.current_url}"
    
    print(f"[Langkah 3] Navigasi 'About' berhasil ke URL: {driver.current_url}")
    
    # JEDA AKHIR
    print("Tes Navigasi About LULUS. Menunggu 5 detik sebelum browser ditutup...")
    time.sleep(5)