from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1196Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1196Result:
    if not key:
        raise ValueError("E_UNIT_1196_INVALID")
    if not value:
        raise ValueError("E_UNIT_1196_INVALID")
    return Unit1196Result(key=key, value=value)
