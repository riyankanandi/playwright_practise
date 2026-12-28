from playwright.async_api import Page, expect ,async_playwright
import pytest
@pytest.mark.asyncio
async def test_verifyPageTitle():
    async with async_playwright() as p:
      browser = await p.chromium.launch() #this will return a promise
      mypage = await browser.new_page()
      await mypage.goto("https://www.google.com/")
      pagetitle=await mypage.title()
      print(pagetitle) 
      await expect(mypage).to_have_title("Google")