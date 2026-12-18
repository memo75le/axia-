from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0807Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0807Result:
    if not key:
        raise ValueError("E_UNIT_0807_INVALID")
    if not value:
        raise ValueError("E_UNIT_0807_INVALID")
    return Unit0807Result(key=key, value=value)
