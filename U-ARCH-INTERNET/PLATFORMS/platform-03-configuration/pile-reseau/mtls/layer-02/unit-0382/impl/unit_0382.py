from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0382Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0382Result:
    if not key:
        raise ValueError("E_UNIT_0382_INVALID")
    if not value:
        raise ValueError("E_UNIT_0382_INVALID")
    return Unit0382Result(key=key, value=value)
