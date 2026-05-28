import asyncio
import json

import redis.asyncio as redis

from backend.shared.app.config import get_settings


async def run_worker() -> None:
    settings = get_settings()
    client = redis.from_url(settings.redis_url, decode_responses=True)
    print("worker started")
    while True:
        item = await client.blpop("maos:tasks", timeout=5)
        if not item:
            await asyncio.sleep(0.1)
            continue
        _, payload = item
        task = json.loads(payload)
        print(f"processing task: {task.get('task_id')}")


if __name__ == "__main__":
    asyncio.run(run_worker())
