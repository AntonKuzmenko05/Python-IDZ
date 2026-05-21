# файл test_security.py
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from security_utils import validate_password

# 1. Позитивний сценарій: пароль відповідає всім вимогам
def test_valid_password():
    assert validate_password("Super_User_2026") == True

# 2. Критерій довжини: пароль занадто короткий (менше 8 символів)
def test_password_too_short():
    assert validate_password("Ab1") == False

# 3. Критерій цифр: пароль містить лише літери (без цифр)
def test_password_no_digits():
    assert validate_password("SuperUserPass") == False

# 4a. Критерій заборонених слів: пароль містить "Admin" (з великої літери)
def test_password_contains_admin_capitalized():
    assert validate_password("Admin12345") == False

# 4b. Критерій заборонених слів: пароль містить "admin" у середині
def test_password_contains_admin_in_middle():
    assert validate_password("root_admin_pass1") == False