from browser.browser_manager import BrowserManager


def main():
    browser = BrowserManager()

    browser.start()

    browser.open("https://www.google.com")

    input("Press Enter to close the browser...")

    browser.close()


if __name__ == "__main__":
    main()