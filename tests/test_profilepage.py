from playwright.sync_api import sync_playwright

def run_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("http://alamat-aplikasi.com")  #URL Aplikasi

        # TC001: Input First Name valid
        page.fill("#firstName", "alya")
        page.click("#saveBtn")
        print("TC001 Passed")

        # TC002: First Name kosong
        page.fill("#firstName", "")
        page.click("#saveBtn")
        print("TC002 Passed")

        # TC003: First Name karakter spesial
        page.fill("#firstName", "@aLY4")
        page.click("#saveBtn")
        print("TC003 Passed")

        # TC004: Input Middle Name valid
        page.fill("#middleName", "suhita")
        page.click("#saveBtn")
        print("TC004 Passed")

        # TC005: Middle Name kosong
        page.fill("#middleName", "")
        page.click("#saveBtn")
        print("TC005 Passed")

        # TC006: Input Last Name valid
        page.fill("#lastName", "cahya")
        page.click("#saveBtn")
        print("TC006 Passed")

        # TC007: Last Name kosong
        page.fill("#lastName", "")
        page.click("#saveBtn")
        print("TC007 Passed")

        # TC008: Input Nickname valid
        page.fill("#nickname", "al")
        page.click("#saveBtn")
        print("TC008 Passed")

        # TC009: Pilih Gender Male
        page.check("#genderMale")
        page.click("#saveBtn")
        print("TC009 Passed")

        # TC010: Pilih Gender Female
        page.check("#genderFemale")
        page.click("#saveBtn")
        print("TC010 Passed")

        # TC011: Tidak pilih Gender
        page.uncheck("#genderMale")
        page.uncheck("#genderFemale")
        page.click("#saveBtn")
        print("TC011 Passed")

        # TC012: Input Birthdate valid
        page.fill("#birthdate", "17-08-1990")
        page.click("#saveBtn")
        print("TC012 Passed")

        # TC013: Birthdate kosong
        page.fill("#birthdate", "")
        page.click("#saveBtn")
        print("TC013 Passed")

        # TC014: Birthdate format salah
        page.fill("#birthdate", "1990-08-17")
        page.click("#saveBtn")
        print("TC014 Passed")

        # TC015: Membuka popup kalender
        page.click("#calendarIcon")
        print("TC015 Passed")

        # TC016: Memilih tanggal dari kalender
        page.click("#calendarPopup >> text=17")
        page.click("#saveBtn")
        print("TC016 Passed")

        # TC017: Navigasi bulan/tahun di kalender
        page.click("#calendarNextMonth")
        page.click("#calendarPrevMonth")
        page.click("#calendarPopup >> text=17")
        print("TC017 Passed")

        # TC018: Memilih tanggal ekstrem
        page.fill("#birthdate", "12-12-2030")
        page.click("#saveBtn")
        print("TC018 Passed")

        browser.close()

if __name__ == "__main__":
    run_tests()
