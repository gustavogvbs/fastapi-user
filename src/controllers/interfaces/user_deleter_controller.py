from abc import ABC, abstractmethod


class IUserDeleterController(ABC):
    @abstractmethod
    async def delete(self, user_id: int) -> dict:
        pass
