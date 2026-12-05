from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://automationexercise.com/")
    print(page.title())
    page.wait_for_timeout(5000)
    page.wait_for_selector('//a[text()=" Signup / Login"]').click()
    page.wait_for_timeout(5000)
    page.wait_for_selector('(//input[@name="email"])[1]').fill("valli1005v@gmail.com")    
    page.wait_for_selector('//input[@name="password"]').fill("Tinku@12345")
    page.wait_for_selector('(//button[@type="submit"])[1]').click()
    page.wait_for_timeout(5000)
    