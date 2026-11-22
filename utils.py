import re
from pathlib import Path

from playwright.sync_api import Page


def save_failure_screenshot(page: Page, test_name: str) -> Path:
    screenshot_dir = Path("reports") / "screenshots"
    screenshot_dir.mkdir(parents=True, exist_ok=True)

    safe_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", test_name).strip("._")
    screenshot_path = screenshot_dir / f"{safe_name or 'test_failure'}.png"
    page.screenshot(path=str(screenshot_path), full_page=True)
    return screenshot_path