from .utils import log
import asyncio

class Jammer:
    def __init__(self, name):
        self.name = name
        self.task = None

    async def start(self):
        raise NotImplementedError

    async def stop(self):
        if self.task:
            self.task.cancel()
            try:
                await self.task
            except asyncio.CancelledError:
                pass
        log(f"{self.name} detenido.")

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        asyncio.create_task(self.stop())