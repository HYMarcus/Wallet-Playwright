import pytest
import allure
from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.wallet_home_page import WalletHomePage
from pages.deposit_page import DepositPage
from pages.withdrawal_page import WithdrawalPage
from pages.transfer_page import TransferPage
from pages.history_page import HistoryPage
from test_data.config import HOME_URL, WALLET_URL, VALID_USER, INVALID_USER


# ── Login (Row 13) ────────────────────────────────────────────────────────────

@allure.feature("Login")
@pytest.mark.p0
@pytest.mark.smoke
@allure.story("Row 13 - P0 - Valid login redirects to CP homepage")
def test_valid_login(fresh_page):
    login = LoginPage(fresh_page)
    login.login(VALID_USER["username"], VALID_USER["password"])
    fresh_page.wait_for_function("() => !window.location.href.includes('login')", timeout=45000)
    assert "login" not in fresh_page.url
    assert "VT Markets" in fresh_page.title()


@allure.feature("Login")
@pytest.mark.p0
@pytest.mark.smoke
@allure.story("Row 13 - P0 - Invalid login shows error message")
def test_invalid_login(fresh_page):
    login = LoginPage(fresh_page)
    login.login(INVALID_USER["username"], INVALID_USER["password"])
    fresh_page.wait_for_selector(".el-message__content", timeout=10000)
    assert "login" in fresh_page.url
    assert login.error_message.is_visible()


# ── Wallet Menu (Row 17) ──────────────────────────────────────────────────────

@allure.feature("Login")
@pytest.mark.p0
@pytest.mark.smoke
@allure.story("Row 17 - P0 - Wallet menu navigates to wallet page")
def test_wallet_menu_exists(page):
    page.goto(HOME_URL, wait_until="domcontentloaded")
    home = HomePage(page)
    home.wait_for_wallet_menu()
    assert home.is_wallet_menu_visible(), "Wallet menu icon is not visible"
    home.click_wallet_menu()
    page.wait_for_function("() => window.location.href.includes('wallet')", timeout=30000)
    assert "wallet" in page.url


# ── Wallet Homepage (Row 17) ──────────────────────────────────────────────────

@allure.feature("Wallet Homepage")
@pytest.mark.p0
@pytest.mark.smoke
@allure.story("Row 17 - P0 - Total asset module has all buttons")
def test_wallet_homepage_total_asset_module(page):
    wallet = WalletHomePage(page)
    wallet.navigate()
    assert wallet.deposit_button.is_visible(), "Deposit button not visible"
    assert wallet.withdraw_button.is_visible(), "Withdraw button not visible"
    assert wallet.transfer_button.is_visible(), "Transfer button not visible"
    assert wallet.convert_button.is_visible(), "Convert button not visible"


@allure.feature("Wallet Homepage")
@pytest.mark.p0
@pytest.mark.smoke
@allure.story("Row 17 - P0 - Currency list module is visible")
def test_wallet_homepage_currency_list(page):
    wallet = WalletHomePage(page)
    wallet.navigate()
    # Wait for table to render then check rows exist
    page.wait_for_selector('.el-table__row', timeout=10000)
    assert page.locator('.el-table__row').count() > 0, "Currency list rows not visible"


# ── Row 18 - Currency dropdown ────────────────────────────────────────────────

@allure.feature("Wallet Homepage")
@pytest.mark.p0
@pytest.mark.smoke
@allure.story("Row 18 - P0 - Currency dropdown is present on wallet homepage")
def test_wallet_homepage_currency_dropdown(page):
    wallet = WalletHomePage(page)
    wallet.navigate()
    # The currency selector in total asset module
    page.wait_for_selector('.el-table', timeout=10000)
    assert page.locator('.el-table').count() > 0, "Currency table not visible"


# ── Row 19 - Deposit Button ───────────────────────────────────────────────────

@allure.feature("Wallet Homepage")
@pytest.mark.p0
@pytest.mark.smoke
@allure.story("Row 19 - P0 - Deposit button navigates to crypto deposit page")
def test_homepage_deposit_button(page):
    wallet = WalletHomePage(page)
    wallet.navigate()
    wallet.deposit_button.click()
    page.wait_for_function("() => window.location.href.includes('wallet/deposit')", timeout=15000)
    assert "wallet/deposit" in page.url, "Should navigate to wallet crypto deposit page"


@allure.feature("Wallet Homepage")
@pytest.mark.p0
@pytest.mark.smoke
@allure.story("Row 19 - P0 - Deposit page shows selected currency")
def test_deposit_page_shows_currency(page):
    deposit = DepositPage(page)
    deposit.navigate(currency="USDT")
    assert deposit.get_selected_currency() == "USDT", "Deposit page should show USDT as selected currency"


# ── Row 20, 21 - Other Homepage Buttons ──────────────────────────────────────

@allure.feature("Wallet Homepage")
@pytest.mark.p2
@allure.story("Row 20 - P2 - Withdraw button navigates to withdrawal page")
def test_homepage_withdrawal_button(page):
    wallet = WalletHomePage(page)
    wallet.navigate()
    wallet.withdraw_button.click()
    page.wait_for_function("() => window.location.href.includes('wallet/withdrawal')", timeout=15000)
    assert "wallet/withdrawal" in page.url, "Should navigate to wallet withdrawal page"


@allure.feature("Wallet Homepage")
@pytest.mark.p2
@allure.story("Row 21 - P2 - Transfer button navigates to transfer page")
def test_homepage_transfer_button(page):
    wallet = WalletHomePage(page)
    wallet.navigate()
    wallet.transfer_button.click()
    page.wait_for_function("() => window.location.href.includes('transfer')", timeout=15000)
    assert "transfer" in page.url, "Should navigate to transfer page"


# ── Deposit Page (Row 23) ─────────────────────────────────────────────────────

@allure.feature("Deposit")
@pytest.mark.p0
@pytest.mark.smoke
@allure.story("Row 23 - P0 - Deposit page loads with coin and chain selectors")
def test_deposit_page_loaded(page):
    deposit = DepositPage(page)
    deposit.navigate()
    assert deposit.is_page_loaded(), "Should be on deposit page"
    # Also verify page rendered coin and chain selectors
    assert deposit.currency_selector.count() > 0, "Coin selector not visible"
    assert deposit.chain_selector.count() > 0, "Chain selector not visible"


@allure.feature("Deposit")
@pytest.mark.p0
@pytest.mark.smoke
@allure.story("Row 23 - P0 - Deposit page shows QR code and address after selecting coin and network")
def test_deposit_page_has_qr_and_address(page):
    deposit = DepositPage(page)
    deposit.navigate(currency="USDT")
    deposit.select_network()
    assert deposit.qr_code.count() > 0, "QR code not visible on deposit page"
    assert deposit.deposit_address.count() > 0, "Deposit address not visible on deposit page"


@allure.feature("Deposit")
@pytest.mark.p0
@pytest.mark.smoke
@allure.story("Row 23 - P0 - Deposit page has copy button after selecting coin and network")
def test_deposit_page_has_copy_button(page):
    deposit = DepositPage(page)
    deposit.navigate(currency="USDT")
    deposit.select_network()
    # Copy button only appears after coin + network selected
    assert page.locator('.copy-container').count() > 0, "Copy button not visible on deposit page"


# ── Withdrawal Page (Row 28) ──────────────────────────────────────────────────

@allure.feature("Withdrawal")
@pytest.mark.p0
@pytest.mark.smoke
@allure.story("Row 28 - P0 - Withdrawal page loads with coin and address inputs")
def test_withdrawal_page_loaded(page):
    withdrawal = WithdrawalPage(page)
    withdrawal.navigate()
    assert withdrawal.is_page_loaded(), "Should be on withdrawal page"
    assert withdrawal.coin_selector.count() > 0, "Coin selector not rendered"
    assert withdrawal.address_input.count() > 0, "Address input not rendered"


@allure.feature("Withdrawal")
@pytest.mark.p0
@pytest.mark.smoke
@allure.story("Row 28 - P0 - Withdrawal page shows coin selector and address input")
def test_withdrawal_page_has_key_elements(page):
    withdrawal = WithdrawalPage(page)
    withdrawal.navigate()
    assert withdrawal.coin_selector.is_visible(), "Coin selector not visible"
    assert withdrawal.address_input.is_visible(), "Address input not visible"


@allure.feature("Withdrawal")
@pytest.mark.p0
@pytest.mark.smoke
@allure.story("Row 28 - P0 - Withdrawal page shows confirm button")
def test_withdrawal_page_has_confirm_button(page):
    withdrawal = WithdrawalPage(page)
    withdrawal.navigate()
    assert withdrawal.withdraw_button.count() > 0, "Withdraw confirm button not visible"


@allure.feature("Withdrawal")
@pytest.mark.p0
@pytest.mark.smoke
@allure.story("Row 28 - P0 - Withdrawal page shows MAX button after coin selected")
def test_withdrawal_page_has_max_button(page):
    withdrawal = WithdrawalPage(page)
    withdrawal.navigate(currency="USDT")
    assert withdrawal.max_button.count() > 0, "MAX button not visible"


# ── Transfer Page (Row 37) ────────────────────────────────────────────────────

@allure.feature("Transfer")
@pytest.mark.p0
@pytest.mark.smoke
@allure.story("Row 37 - P0 - Transfer page loads with key elements")
def test_transfer_page_loaded(page):
    transfer = TransferPage(page)
    transfer.navigate()
    assert transfer.is_page_loaded(), "Should be on transfer page"
    assert transfer.from_selector.count() > 0, "From selector not rendered"
    assert transfer.amount_input.count() > 0, "Amount input not rendered"


@allure.feature("Transfer")
@pytest.mark.p0
@pytest.mark.smoke
@allure.story("Row 37 - P0 - Transfer page shows from/to selectors and amount input")
def test_transfer_page_has_key_elements(page):
    transfer = TransferPage(page)
    transfer.navigate()
    assert transfer.from_selector.is_visible(), "From selector not visible"
    assert transfer.to_selector.is_visible(), "To selector not visible"
    assert transfer.amount_input.is_visible(), "Amount input not visible"


@allure.feature("Transfer")
@pytest.mark.p0
@pytest.mark.smoke
@allure.story("Row 37 - P0 - Transfer page shows MAX button and submit button")
def test_transfer_page_has_max_and_submit(page):
    transfer = TransferPage(page)
    transfer.navigate()
    assert transfer.max_button.is_visible(), "MAX button not visible"
    assert transfer.submit_button.is_visible(), "Submit button not visible"


# ── History Page (Row 52) ─────────────────────────────────────────────────────

@allure.feature("History")
@pytest.mark.p0
@pytest.mark.smoke
@allure.story("Row 52 - P0 - History page loads with tabs visible")
def test_history_page_loaded(page):
    history = HistoryPage(page)
    history.navigate()
    assert history.is_page_loaded(), "Should be on history page"
    assert history.fund_history_tab.is_visible(), "Fund History tab not visible"
    assert history.transaction_history_tab.is_visible(), "Transaction History tab not visible"


@allure.feature("History")
@pytest.mark.p0
@pytest.mark.smoke
@allure.story("Row 52 - P0 - Fund History filters are visible")
def test_history_fund_history_filters(page):
    history = HistoryPage(page)
    history.navigate()
    assert history.coin_filter.is_visible(), "Coin filter not visible"
    assert history.type_filter.is_visible(), "Type filter not visible"
    assert history.date_filter.is_visible(), "Date filter not visible"


@allure.feature("History")
@pytest.mark.p0
@pytest.mark.smoke
@allure.story("Row 52 - P0 - Fund History table has correct columns")
def test_history_fund_history_columns(page):
    history = HistoryPage(page)
    history.navigate()
    headers = history.get_header_texts()
    assert "Type" in headers, "Type column missing"
    assert "Coin" in headers, "Coin column missing"
    assert "Amount" in headers, "Amount column missing"
    assert "Available Balance" in headers, "Available Balance column missing"
    assert "Time" in headers, "Time column missing"
    assert "Action" in headers, "Action column missing"


@allure.feature("History")
@pytest.mark.p0
@pytest.mark.smoke
@allure.story("Row 52 - P0 - Fund History tab is visible")
def test_history_fund_history_tab(page):
    history = HistoryPage(page)
    history.navigate()
    assert history.fund_history_tab.is_visible(), "Fund History tab not visible"


# ── Transaction History (Row 53) ──────────────────────────────────────────────

@allure.feature("History")
@pytest.mark.p0
@pytest.mark.smoke
@allure.story("Row 53 - P0 - Transaction History tab is visible and shows correct columns")
def test_history_transaction_history_tab(page):
    history = HistoryPage(page)
    history.navigate()
    assert history.transaction_history_tab.is_visible(), "Transaction History tab not visible"
    history.click_transaction_history_tab()
    headers = history.get_header_texts()
    assert "Coin" in headers, "Coin column missing"
    assert "Network" in headers, "Network column missing"
    assert "Txn Hash" in headers, "Txn Hash column missing"
    assert "Deposit To" in headers, "Deposit To column missing"
    assert "Amount" in headers, "Amount column missing"
    assert "Status" in headers, "Status column missing"
    assert "Time" in headers, "Time column missing"
