from dataclasses import dataclass, asdict


@dataclass
class Customer:
    id: str
    name: str
    email: str

    def to_dict(self):
        return asdict(self)
