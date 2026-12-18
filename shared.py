
from dataclasses import dataclass


MONEY_TRANSFER_TASK_QUEUE_NAME = "TRANSFER_MONEY_TASK_QUEUE"

@dataclass
class PayementDetails:
    source_amount: str
    target_amount: str
    amount:int
    reference_id: str

# @@@SNIPEND

    
    