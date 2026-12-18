from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0337Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0337Result:
    if not key:
        raise ValueError("E_UNIT_0337_INVALID")
    if not value:
        raise ValueError("E_UNIT_0337_INVALID")
    return Unit0337Result(key=key, value=value)
