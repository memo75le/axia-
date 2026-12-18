from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0768Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0768Result:
    if not key:
        raise ValueError("E_UNIT_0768_INVALID")
    if not value:
        raise ValueError("E_UNIT_0768_INVALID")
    return Unit0768Result(key=key, value=value)
