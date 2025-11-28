from __future__ import annotations
from core.pipelines.alpha_pipeline import AlphaPipeline
from core.utils.logger import log
from .queue import Task, InMemoryQueue, consume


alpha = AlphaPipeline()
queue = InMemoryQueue()


def handle_task(task: Task) -> None:
    if task.name != "scan_mint":
        log("warning", "unknown_task", name=task.name)
        return
    mint = task.payload.get("mint")
    symbol = task.payload.get("symbol")
    result = alpha.run(mint, symbol=symbol)
    log("info", "task_result", mint=mint, alpha=result["alpha_score"])


if __name__ == "__main__":
    # example bootstrap
    queue.push(Task(name="scan_mint", payload={"mint": "LATX_MOCK_MINT", "symbol": "LATX"}))
    consume(queue, handle_task)
