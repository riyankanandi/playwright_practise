from playwright.sync_api import Page, expect
from Configurations.constants import Constants
#page.getByAltText()
def test_verify_pwlocators(page:Page):
     page.goto("https://demo.nopcommerce.com/") 
     page.wait_for_timeout(Constants.mini_timeout)
     logo=page.get_by_alt_text("nopCommerce demo store")
     # expect(logo).to_be_visible()
     # page.wait_for_timeout(50000)
     testContent=page.get_by_text("Welcome to our store")
     # expect(testContent).to_be_visible()
     page.goto(Constants.base_url)
     expect(page.get_by_role("link", name="Images")).to_be_visible()


