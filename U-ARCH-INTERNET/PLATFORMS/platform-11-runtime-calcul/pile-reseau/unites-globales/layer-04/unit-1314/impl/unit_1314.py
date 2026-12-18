from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1314Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1314Result:
    if not key:
        raise ValueError("E_UNIT_1314_INVALID")
    if not value:
        raise ValueError("E_UNIT_1314_INVALID")
    return Unit1314Result(key=key, value=value)
