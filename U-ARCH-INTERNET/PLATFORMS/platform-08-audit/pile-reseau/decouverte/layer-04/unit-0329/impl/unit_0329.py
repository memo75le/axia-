from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0329Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0329Result:
    if not key:
        raise ValueError("E_UNIT_0329_INVALID")
    if not value:
        raise ValueError("E_UNIT_0329_INVALID")
    return Unit0329Result(key=key, value=value)
