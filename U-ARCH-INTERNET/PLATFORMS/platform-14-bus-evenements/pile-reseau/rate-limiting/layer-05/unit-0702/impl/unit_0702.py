from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0702Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0702Result:
    if not key:
        raise ValueError("E_UNIT_0702_INVALID")
    if not value:
        raise ValueError("E_UNIT_0702_INVALID")
    return Unit0702Result(key=key, value=value)
