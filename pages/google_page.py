from playwright.sync_api import Page, expect


class GooglePage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.search_box = page.get_by_role("combobox", name="Search")

    def open(self) -> None:
        self.page.goto("https://www.google.com/")

    def search(self, query: str) -> None:
        self.search_box.fill(query)

    def expect_homepage(self) -> None:
        expect(self.page.get_by_role("img", name="Google")).to_be_visible()
        expect(self.page.locator("body")).to_contain_text("Google")

    def expect_search_box_visible(self) -> None:
        expect(self.search_box).to_be_visible()

    def open_sign_in(self) -> None:
        self.page.get_by_role("link", name="Sign in").click()

    def expect_sign_in_form(self) -> None:
        expect(self.page.get_by_role("textbox", name="Email or phone")).to_be_visible()