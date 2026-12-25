from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1261Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1261Result:
    if not key:
        raise ValueError("E_UNIT_1261_INVALID")
    if not value:
        raise ValueError("E_UNIT_1261_INVALID")
    return Unit1261Result(key=key, value=value)
