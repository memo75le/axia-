from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0749Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0749Result:
    if not key:
        raise ValueError("E_UNIT_0749_INVALID")
    if not value:
        raise ValueError("E_UNIT_0749_INVALID")
    return Unit0749Result(key=key, value=value)
