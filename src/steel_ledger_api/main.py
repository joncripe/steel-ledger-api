from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from steel_ledger_api.database import get_engine
from steel_ledger_api.features.health.routes import router as health_router
from steel_ledger_api.features.hello_there.routes import router as hello_there_router


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    engine = get_engine()
    yield
    engine.dispose()


app = FastAPI(title="The Steel Ledger API", lifespan=lifespan)
app.include_router(health_router)
app.include_router(hello_there_router)
