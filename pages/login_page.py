# File: pages/login_page.py (Semua Locator menggunakan By.XPATH)
from selenium.webdriver.common.by import By

class MainPage:
    
    # --- 1. Konstanta/URL ---
    LOGIN_URL = "https://www.saucedemo.com/"
    INVENTORY_URL = "https://www.saucedemo.com/inventory.html" 

    # --- 2. Locators (XPATH) ---
    # Login
    USERNAME_INPUT = (By.XPATH, "//input[@id='user-name']")
    PASSWORD_INPUT = (By.XPATH, "//input[@id='password']")
    LOGIN_BUTTON = (By.XPATH, "//input[@id='login-button']")
    ERROR_MESSAGE = (By.XPATH, "//h3[@data-test='error']")

    # Inventory/Produk
    APP_LOGO = (By.XPATH, "//div[@class='app_logo']")
    ADD_TO_CART_BTN = (By.XPATH, "//button[text()='Add to cart']")
    REMOVE_BTN = (By.XPATH, "//button[text()='Remove']")
    
    # Cart (Keranjang)
    CART_ICON = (By.XPATH, "//a[@class='shopping_cart_link']")
    CART_ITEM_NAME = (By.XPATH, "//div[@class='inventory_item_name']")
    
    # Menu Sidebar
    HAMBURGER_MENU = (By.XPATH, "//button[@id='react-burger-menu-btn']")
    ABOUT_LINK = (By.XPATH, "//a[@id='about_sidebar_link']")

    def __init__(self, driver):
        self.driver = driver

    # --- 3. Method Login ---
    def open_login_page(self):
        """Membuka halaman login."""
        self.driver.get(self.LOGIN_URL)

    def login(self, username, password):
        """Melakukan aksi login."""
        self.driver.find_element(*self.USERNAME_INPUT).send_keys(username)
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password)
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def get_error_message(self):
        """Mendapatkan teks pesan kesalahan saat login gagal."""
        try:
            return self.driver.find_element(*self.ERROR_MESSAGE).text
        except:
            return None

    # --- 4. Method Inventory ---
    def is_login_successful(self):
        """Memeriksa apakah elemen logo di halaman produk (setelah login) terlihat."""
        try:
            return self.driver.find_element(*self.APP_LOGO).is_displayed()
        except:
            return False

    def add_first_item_to_cart(self):
        """Mengklik tombol Add to Cart untuk item pertama."""
        self.driver.find_element(*self.ADD_TO_CART_BTN).click()
        
    def is_item_added(self):
        """Memeriksa apakah tombol 'Remove' muncul setelah Add to Cart."""
        try:
            return self.driver.find_element(*self.REMOVE_BTN).is_displayed()
        except:
            return False

    # --- 5. Method Cart ---
    def go_to_cart(self):
        """Mengklik ikon keranjang untuk navigasi ke halaman Cart."""
        self.driver.find_element(*self.CART_ICON).click()
        
    def is_item_in_cart(self):
        """Memverifikasi apakah ada item di dalam keranjang."""
        try:
            return self.driver.find_element(*self.CART_ITEM_NAME).is_displayed()
        except:
            return False
            
    # --- 6. Method Menu Sidebar ---
    def click_hamburger_menu(self):
        """Mengklik tombol menu sidebar (hamburger menu)."""
        self.driver.find_element(*self.HAMBURGER_MENU).click()
        
    def click_about_link(self):
        """Mengklik link 'About' di menu sidebar."""
        self.driver.find_element(*self.ABOUT_LINK).click()