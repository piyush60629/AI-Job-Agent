from browser.login.base_login import BaseLogin


class LinkedInLogin(BaseLogin):

    def login(self, page):
        print("Logging into LinkedIn...")