import os
import pytest
from playwright.sync_api import sync_playwright, expect

@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        yield browser
        browser.close()

def test_home_link_from_gift_page(browser):
    page = browser.new_page()

    # Get the absolute path to the HTML files
    base_path = os.path.abspath(os.path.dirname(__name__))
    gift_page_url = f"file://{os.path.join(base_path, 'gift.html')}"
    index_page_url = f"file://{os.path.join(base_path, 'index.html')}"

    page.goto(gift_page_url)

    # Start waiting for new page before clicking the link
    with page.context.expect_page() as new_page_info:
        page.click('a:has-text("HOME")')

    new_page = new_page_info.value

    # Wait for the new page to load
    new_page.wait_for_load_state("networkidle")

    # Assert the URL of the new page
    expect(new_page).to_have_url(index_page_url)

    page.close()
    new_page.close()
