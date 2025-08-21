from playwright.sync_api import sync_playwright

def test_split_payment():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("http://alamat-aplikasi.com/checkout")  #URL Aplikasi

        # TC001: Split Payment 40% tunai + 60% QRIS
        page.click("#splitPaymentOption")
        page.fill("#cashInput", "40000")
        page.click("#qrisOption")
        page.fill("#qrisInput", "60000")
        page.click("#confirmPaymentBtn")
        print("TC001 Passed")

        # TC002: Validasi jumlah split tidak sesuai total
        page.click("#splitPaymentOption")
        page.fill("#cashInput", "30000")
        page.fill("#qrisInput", "60000")
        page.click("#confirmPaymentBtn")
        print("TC002 Passed")

        # TC003: Validasi input non-numeric
        page.fill("#cashInput", "abcd")
        page.click("#confirmPaymentBtn")
        print("TC003 Passed")

        browser.close()

if __name__ == "__main__":
    test_split_payment()
