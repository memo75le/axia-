from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0766Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0766Result:
    if not key:
        raise ValueError("E_UNIT_0766_INVALID")
    if not value:
        raise ValueError("E_UNIT_0766_INVALID")
    return Unit0766Result(key=key, value=value)
