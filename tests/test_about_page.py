from playwright.sync_api import Page
import pytest

# @pytest.mark.about_page
def test_about_page_is_live(page: Page):
    page.goto("http://localhost:8000/")
    AboutLink = page.get_by_text("About")
    with page.expect_navigation() as navigation_info:
         AboutLink.click()
    response = navigation_info.value
    assert response.status != 404
