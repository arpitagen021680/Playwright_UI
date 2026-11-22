import re
from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://fake-json-api.mock.beeceptor.com/users")
