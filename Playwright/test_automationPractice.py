
from playwright.sync_api import Page, expect,Playwright
from Configurations.constants import Constants

def test_verify_pwlocators(playwright: Playwright):

    browser = playwright.chromium.launch(   
        headless=False,     
        args=["--start-maximized"]
    )

    context = browser.new_context(no_viewport=True)

    page = context.new_page()
    page.goto("https://automationexercise.com/products")

    page.wait_for_timeout(Constants.mini_timeout)

    # Verify logo using alt text
    logo = page.get_by_alt_text("Website for automation practice")
    expect(logo).to_be_visible()

    # Verify page heading using text
    testContent = page.get_by_text("All Products")
    expect(testContent.first).to_be_visible()

    # Verify product search textbox using placeholder
    search = page.get_by_placeholder("Search Product").fill("Tshirt")
    # Verify search button using role

    searchButton = page.locator("#submit_search")
    expect(searchButton).to_be_visible()
    page.wait_for_timeout(3000)
    page.locator("#submit_search").click()
    page.wait_for_timeout(3000)
    productImage = page.locator('img[src="/get_product_picture/2"]')
    productImage.scroll_into_view_if_needed()
    productImage.hover()
    page.wait_for_timeout(3000)
    page.goto("")
    