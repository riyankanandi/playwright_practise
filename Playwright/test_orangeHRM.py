from playwright.sync_api import Page,expect
from Configurations.constants import Constants

def test_orangeHRMLogin(page:Page):
    page.goto(Constants.page_url_orange)
    name=page.get_by_placeholder("Username").fill("Admin")
    password=page.get_by_placeholder("Password").fill("admin123")
    page.wait_for_timeout(4000)
    loginButton = page.get_by_role("button", name="Login")
    loginButton.click()
    page.wait_for_timeout(4000)