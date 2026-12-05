from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://demo.automationtesting.in/Register.html")
    print(page.title())
    page.locator('//input[@placeholder="First Name"]').type("Valli")
    page.locator('//input[@placeholder="Last Name"]').type("V")
    page.wait_for_selector('//textarea[@class="form-control ng-pristine ng-untouched ng-valid"]').fill("H77 Anbu Nagar, Perumalpuram, Tirunelveli-627007")
    page.locator('//input[@type="email"]').type("valli1005v@gmail.com")
    page.locator('//input[@type="tel"]').type("8767654676")
    page.locator('//input[@value="FeMale"]').click()
    page.locator('//input[@id="checkbox1"]').click()
    page.locator('//select[@id="Skills"]').select_option("Python")
    page.set_input_files('//input[@type="file"]', "C://PythonLearningNotes//Exercise.txt")
    page.locator('//span[@role="combobox"]').click()
    page.locator('//input[@role="textbox"]').type("India")
    
    page.locator('//input[@role="textbox"]').press("Enter")
    page.locator('//select[@id="yearbox"]').select_option("1994")
    page.locator('//select[@placeholder="Month"]').select_option("May")
    page.locator('//select[@id="daybox"]').select_option("10")
    page.screenshot(path="D://Screenshots//demo.png")
    page.wait_for_timeout(5000)













    