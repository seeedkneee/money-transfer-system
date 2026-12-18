
import asyncio

from temporalio.worker import Worker

from activities import BankingActivities
from shared import MONEY_TRANSFER_TASK_QUEUE_NAME
try:
    from workflow import MoneyTransfer
except ModuleNotFoundError:
    from .workflow import MoneyTransfer


async def get_client():
    """Load the Temporal client provider from this script's directory."""
    from importlib import import_module

    try:
        module = import_module("client_provider")
    except ModuleNotFoundError:
        module = import_module(".client_provider", __package__)

    return await module.get_temporal_client()


async def main() -> None:
    client = await get_client()

    activities = BankingActivities()
    worker = Worker(
        client,
        task_queue=MONEY_TRANSFER_TASK_QUEUE_NAME,
        workflows=[MoneyTransfer],
        activities=[activities.withdraw, activities.deposit, activities.refund],
    )
    await worker.run()


if __name__ == "__main__":
    asyncio.run(main())
    