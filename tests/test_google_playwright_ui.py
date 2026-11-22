from pages.google_page import GooglePage


def test_google_homepage_and_sign_in(google_page: GooglePage) -> None:
    google_page.open()
    google_page.expect_homepage()
    google_page.search("what is playwright")
    google_page.expect_search_box_visible()
    google_page.open_sign_in()
    google_page.expect_sign_in_form()
