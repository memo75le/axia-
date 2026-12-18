from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1340Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1340Result:
    if not key:
        raise ValueError("E_UNIT_1340_INVALID")
    if not value:
        raise ValueError("E_UNIT_1340_INVALID")
    return Unit1340Result(key=key, value=value)
