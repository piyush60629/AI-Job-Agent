from abc import ABC, abstractmethod


class BaseLogin(ABC):

    @abstractmethod
    def login(self, page):
        pass