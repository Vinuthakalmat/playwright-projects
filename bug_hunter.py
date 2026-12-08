from playwright.sync_api import sync_playwright

URL = "https://the-internet.herokuapp.com/broken_images"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto(URL)

    bugs = 0
    for image in page.locator("img").all():
        # a broken image has no width
        if image.evaluate("img => img.naturalWidth === 0"):
            print("BUG:", image.get_attribute("src"))
            bugs += 1

    print("Total broken images:", bugs)
    browser.close()