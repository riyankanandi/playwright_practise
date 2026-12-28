from playwright.sync_api import Page, expect
from Configurations.constants import Constants
def test_verifyPageUrl(page: Page):
    page.goto(Constants.base_url)
    myurl=page.url
    print(myurl)
    expect(page).to_have_url(Constants.base_url)

def test_verifyPageTitle(page: Page):
    page.goto(Constants.base_url)
    pagetitle=page.title()
    print(pagetitle)
    expect(page).to_have_title(Constants.page_title)