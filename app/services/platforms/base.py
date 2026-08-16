from abc import ABC, abstractmethod


class PlatformService(ABC):

    @abstractmethod
    def normalize_profile(
        self,
        username: str
    ):
        pass