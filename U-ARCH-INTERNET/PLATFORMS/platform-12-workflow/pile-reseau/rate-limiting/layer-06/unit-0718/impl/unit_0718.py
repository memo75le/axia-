from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0718Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0718Result:
    if not key:
        raise ValueError("E_UNIT_0718_INVALID")
    if not value:
        raise ValueError("E_UNIT_0718_INVALID")
    return Unit0718Result(key=key, value=value)
