# File: conftest.py (Dengan Konfigurasi Anti-Pop-up Password)
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options 
from webdriver_manager.chrome import ChromeDriverManager 

@pytest.fixture(scope="function")
def driver():
    # 1. Definisikan Chrome Options
    chrome_options = Options()
    
    # 2. Tambahkan preferensi untuk menonaktifkan pop-up password manager (Solusi 1)
    prefs = {
        "credentials_enable_service": False, 
        "profile.password_manager_enabled": False
    }
    chrome_options.add_experimental_option("prefs", prefs)
    
    # 3. Tambahkan opsi untuk mengabaikan pop-up (Solusi 2, sangat penting)
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation", "save-password-primary"])

    # 4. Inisialisasi WebDriver dengan Service dan Options
    service = Service(ChromeDriverManager().install())
    web_driver = webdriver.Chrome(service=service, options=chrome_options) 

    web_driver.maximize_window()
    yield web_driver 
    web_driver.quit()