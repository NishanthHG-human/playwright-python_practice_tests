import time

from playwright.sync_api import Page, Playwright, expect


def test_playwright_basics(playwright):
    browser = playwright.chromium.launch(headless = False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com")



def test_playwright_page(page:Page):
    page.goto("https://rahulshettyacademy.com")

def test_testcase1(page: Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("learning@123")
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("button", name= "Sign In").click()
    expect(page.get_by_text("Incorrect username/password.")).to_be_visible()

def test_firefox(playwright: Playwright):
    browser= playwright.firefox.launch(headless = False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("learning@123")
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("button", name="Sign In").click()
    expect(page.get_by_text("Incorrect username/password.")).to_be_visible()
    time.sleep(5)

def test_cart_checkout(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("learning")
    page.get_by_role("combobox").select_option("teach")
    page.get_by_role("checkbox").check()
    page.get_by_role("button", name= "Sign In").click()
    page.locator("app-card").filter(has_text="iphone X").get_by_role("button").click()
    page.locator("app-card").filter(has_text="Nokia Edge").get_by_role("button").click()
    page.locator(".nav-link.btn.btn-primary").click()
    expect(page.locator(".media-body")).to_have_count(2)
