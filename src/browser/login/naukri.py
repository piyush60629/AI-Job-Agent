from browser.login.base_login import BaseLogin


class NaukriLogin(BaseLogin):

    def login(self, page):
        print("Logging into Naukri...")