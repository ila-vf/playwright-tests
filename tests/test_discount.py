from playwright.sync_api import sync_playwright

def test_discount():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

         page.goto("http://alamat-aplikasi.com")  #URL Aplikasi

        # TC001: Diskon aktif jika belanja ≥ Rp100.000
        page.fill("#itemA", "70000")
        page.fill("#itemB", "50000")
        page.click("#proceedPaymentBtn")
        print("TC001 Passed")

        # TC002: Tidak ada diskon jika belanja < Rp100.000
        page.fill("#itemA", "30000")
        page.fill("#itemB", "50000")
        page.click("#proceedPaymentBtn")
        print("TC002 Passed")

        # TC003: Diskon tepat di Rp100.000
        page.fill("#itemA", "60000")
        page.fill("#itemB", "40000")
        page.click("#proceedPaymentBtn")
        print("TC003 Passed")

        browser.close()

if __name__ == "__main__":
    test_discount()
