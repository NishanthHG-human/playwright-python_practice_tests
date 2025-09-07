import time
from playwright.sync_api import Page, expect


def test_new_window(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    with page.expect_popup() as new_window:
        page.locator("a.blinkingText:nth-child(1)").click()
        new_window1 = new_window.value
        text = new_window1.locator(".red").text_content()
        split1 = text.split("at")
        split2 = split1[1].strip().split(" ")
        assert split2[0] == "mentor@rahulshettyacademy.com"
