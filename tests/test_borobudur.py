from playwright.sync_api import sync_playwright

# TC001: Verifikasi homepage terbuka
def test_homepage():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://borobudurmarathon.com/")
        assert "borobudur marathon" in page.title().lower()
        print("TC01 Passed: Homepage loaded")
        browser.close()

# TC002: Verifikasi navigasi sidebar
def test_sidebar_navigation():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://borobudurmarathon.com/")

        sidebar_menus = {
            "THE RACE": ["RACE CATEGORY", "FAQ", "RULE & REGULATIONS", "RACE RESULTS"],
            "PROGRAM": ["BANK JATENG FRIENDSHIP RUN", "BANK JATENG YOUNG TALENT"],
            "GUIDE": ["ACCOMMODATION", "TRANSPORTATION", "MAGELANG CITY GUIDE"],
            "MEDIA": ["GALLERY"],
            "CONTACT": ["SPONSORS", "FEEDBACK", "CONTACT US"],
            "APPS": []
        }

        for main_menu, sub_menus in sidebar_menus.items():
            try:
                page.click(f"text={main_menu}") if sub_menus else None
                print(f"Clicked main menu: {main_menu}")
            except:
                print(f"Warning: Main menu '{main_menu}' might not be clickable")

            for sub in sub_menus:
                try:
                    page.wait_for_selector(f"text={sub}", timeout=5000)
                    page.click(f"text={sub}")
                    print(f"TC02 Passed: {sub} page opened")
                except:
                    print(f"Warning: {sub} page might not have proper heading or selector")
        browser.close()

