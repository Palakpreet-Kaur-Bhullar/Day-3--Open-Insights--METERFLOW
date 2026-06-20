import uuid
from core.models.customer import Customer


class CustomerService:
    def __init__(self):
        self._store: dict[str, Customer] = {}

    def list_all(self) -> list[dict]:
        return [c.to_dict() for c in self._store.values()]

    def get(self, customer_id: str) -> dict | None:
        customer = self._store.get(customer_id)
        return customer.to_dict() if customer else None

    def create(self, data: dict) -> dict:
        customer_id = str(uuid.uuid4())
        customer = Customer(
            id=customer_id,
            name=data["name"],
            email=data["email"],
        )
        self._store[customer_id] = customer
        return customer.to_dict()

    def delete(self, customer_id: str) -> bool:
        if customer_id not in self._store:
            return False
        del self._store[customer_id]
        return True
