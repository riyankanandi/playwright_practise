 
import pytest
from playwright.sync_api import Page, expect
from Configurations.constants import Constants
def test_verify_css_locators(page: Page):
    page.goto(Constants.page_url_demoWebShop)

    #tag id
    # page.locator("#small-searchterms").fill("T-Shirts")
    # page.wait_for_timeout(3000)

    page.locator("input.search-box-text").fill("T-Shirts")
    page.wait_for_timeout(Constants.mini_timeout)


