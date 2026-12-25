from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1167Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1167Result:
    if not key:
        raise ValueError("E_UNIT_1167_INVALID")
    if not value:
        raise ValueError("E_UNIT_1167_INVALID")
    return Unit1167Result(key=key, value=value)
