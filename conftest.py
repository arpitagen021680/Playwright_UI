from pathlib import Path

import pytest
from playwright.sync_api import Page
from pytest_html import extras

from pages.google_page import GooglePage
from utils import save_failure_screenshot


@pytest.fixture
def google_page(page: Page) -> GooglePage:
    return GooglePage(page)


def pytest_configure() -> None:
    Path("reports").mkdir(exist_ok=True)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo[object]):
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return

    page = item.funcargs.get("page")
    if page is not None:
        screenshot_path = save_failure_screenshot(page, item.nodeid)
        report.extras = getattr(report, "extras", [])
        report.extras.append(extras.image(str(screenshot_path)))