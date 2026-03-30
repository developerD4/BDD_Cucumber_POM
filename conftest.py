import os
import pytest
import allure
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="function")
def browser_context():
    """Fresh isolated browser context for every test."""
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            args=[
                '--disable-blink-features=AutomationControlled',
                '--no-default-browser-check',
                '--ignore-certificate-errors',
                '--allow-running-insecure-content',
                '--enable-experimental-web-platform-features',
            ]
        )
        context = browser.new_context(
            ignore_https_errors=True,
            viewport={"width": 1280, "height": 720},
        )
        yield context
        context.close()
        browser.close()


@pytest.fixture
def page(request, browser_context):
    """
    Fresh page per test.
    Teardown:
      1. Saves PNG to screenshots/<test_name>.png
      2. Attaches same PNG to Allure report
    """
    page = browser_context.new_page()
    yield page

    # ── Save screenshot to disk ───────────────────────────────────────────────
    os.makedirs("screenshots", exist_ok=True)
    screenshot_path = f"screenshots/{request.node.name}.png"
    try:
        page.screenshot(path=screenshot_path, full_page=True)
        print(f"\nScreenshot saved → {screenshot_path}")
    except Exception as e:
        print(f"\nFailed to save screenshot: {e}")

    # ── Attach screenshot to Allure ───────────────────────────────────────────
    try:
        with open(screenshot_path, "rb") as f:
            allure.attach(
                f.read(),
                name=f"Screenshot – {request.node.name}",
                attachment_type=allure.attachment_type.PNG,
            )
    except Exception as e:
        print(f"\nFailed to attach screenshot to Allure: {e}")

    page.close()


# ── Failure screenshot hook ───────────────────────────────────────────────────
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        pg = item.funcargs.get("page")
        if pg:
            try:
                allure.attach(
                    pg.screenshot(full_page=True),
                    name="FAILURE – " + item.name,
                    attachment_type=allure.attachment_type.PNG,
                )
            except Exception as e:
                print(f"\nFailed to attach failure screenshot: {e}")
