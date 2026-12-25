from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1016Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1016Result:
    if not key:
        raise ValueError("E_UNIT_1016_INVALID")
    if not value:
        raise ValueError("E_UNIT_1016_INVALID")
    return Unit1016Result(key=key, value=value)
