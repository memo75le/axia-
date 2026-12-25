from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0769Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0769Result:
    if not key:
        raise ValueError("E_UNIT_0769_INVALID")
    if not value:
        raise ValueError("E_UNIT_0769_INVALID")
    return Unit0769Result(key=key, value=value)
