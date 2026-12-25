from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0963Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0963Result:
    if not key:
        raise ValueError("E_UNIT_0963_INVALID")
    if not value:
        raise ValueError("E_UNIT_0963_INVALID")
    return Unit0963Result(key=key, value=value)
