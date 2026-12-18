from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0374Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0374Result:
    if not key:
        raise ValueError("E_UNIT_0374_INVALID")
    if not value:
        raise ValueError("E_UNIT_0374_INVALID")
    return Unit0374Result(key=key, value=value)
