from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0268Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0268Result:
    if not key:
        raise ValueError("E_UNIT_0268_INVALID")
    if not value:
        raise ValueError("E_UNIT_0268_INVALID")
    return Unit0268Result(key=key, value=value)
