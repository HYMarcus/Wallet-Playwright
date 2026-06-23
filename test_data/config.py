import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://secure-core-vt.crm-alpha.com"

LOGIN_URL = f"{BASE_URL}/login"
HOME_URL = f"{BASE_URL}/home"
WALLET_URL = f"{BASE_URL}/wallet"
DEPOSIT_URL = f"{BASE_URL}/wallet/deposit?defaultCurrency="
WITHDRAWAL_URL = f"{BASE_URL}/wallet/withdrawal?defaultCurrency="
TRANSFER_URL = f"{BASE_URL}/transferFunds"
HISTORY_URL = f"{BASE_URL}/wallet/history"

VALID_USER = {
    "username": os.environ.get("TEST_USERNAME", ""),
    "password": os.environ.get("TEST_PASSWORD", "")
}

INVALID_USER = {
    "username": "wronguser@test.com",
    "password": "wrongpassword"
}

ALLURE_RESULTS_DIR = "reports/allure-results"
AUTH_FILE = "auth.json"
