import os
import base64
import shutil
import subprocess
import pytest
import allure
from pytest_html import extras
from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from test_data.config import LOGIN_URL, VALID_USER, ALLURE_RESULTS_DIR, AUTH_FILE

def clear_allure_results():
    if os.path.exists(ALLURE_RESULTS_DIR):
        shutil.rmtree(ALLURE_RESULTS_DIR)
    os.makedirs(ALLURE_RESULTS_DIR)

def refresh_auth():
    for attempt in range(3):
        try:
            with sync_playwright() as p:
                browser = p.chromium.launch(headless=True)
                page = browser.new_page()
                page.set_default_navigation_timeout(60000)
                page.goto(LOGIN_URL, wait_until="domcontentloaded")
                login = LoginPage(page)
                login.login(VALID_USER["username"], VALID_USER["password"])
                page.wait_for_function("() => !window.location.href.includes('login')", timeout=60000)
                page.context.storage_state(path=AUTH_FILE)
                browser.close()
                return
        except Exception as e:
            if attempt == 2:
                raise e

def pytest_sessionstart(session):
    clear_allure_results()
    refresh_auth()

def pytest_sessionfinish(session, exitstatus):
    subprocess.Popen(["open", "reports/report.html"])

@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        yield browser
        browser.close()

@pytest.fixture(scope="function")
def page(browser):
    context = browser.new_context(storage_state=AUTH_FILE)
    page = context.new_page()
    page.set_default_timeout(15000)
    page.set_default_navigation_timeout(45000)
    yield page
    context.close()

@pytest.fixture(scope="function")
def fresh_page(browser):
    context = browser.new_context()
    page = context.new_page()
    page.set_default_timeout(15000)
    page.set_default_navigation_timeout(45000)
    page.goto(LOGIN_URL, wait_until="domcontentloaded")
    yield page
    context.close()

@pytest.fixture(scope="function")
def logged_in_page(page):
    return page

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call":
        page = item.funcargs.get("logged_in_page") or item.funcargs.get("page") or item.funcargs.get("fresh_page")
        if page:
            try:
                color = "red" if report.failed else "green"
                page.evaluate(f"""
                    ['input', 'button', 'select', '[class*="table"]', '[class*="filter"]', '[class*="tab"]']
                    .forEach(sel => {{
                        document.querySelectorAll(sel).forEach(el => {{
                            el.style.outline = '2px solid {color}';
                        }});
                    }});
                """)
                screenshot = page.screenshot(timeout=30000, full_page=True)
                # Attach to Allure
                status = "PASSED" if report.passed else "FAILED"
                allure.attach(
                    screenshot,
                    name=f"{status} - {item.name}",
                    attachment_type=allure.attachment_type.PNG
                )
                # Attach to pytest-html v4
                screenshot_b64 = base64.b64encode(screenshot).decode("utf-8")
                border_color = "red" if report.failed else "green"
                report.extras = getattr(report, "extras", [])
                report.extras.append(extras.html(
                    f'<img src="data:image/png;base64,{screenshot_b64}" '
                    f'style="width:100%;max-width:900px;border:3px solid {border_color}" />'
                ))
            except:
                pass
