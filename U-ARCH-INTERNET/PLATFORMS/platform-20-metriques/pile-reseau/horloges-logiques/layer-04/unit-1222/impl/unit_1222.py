from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1222Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1222Result:
    if not key:
        raise ValueError("E_UNIT_1222_INVALID")
    if not value:
        raise ValueError("E_UNIT_1222_INVALID")
    return Unit1222Result(key=key, value=value)
