from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0667Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0667Result:
    if not key:
        raise ValueError("E_UNIT_0667_INVALID")
    if not value:
        raise ValueError("E_UNIT_0667_INVALID")
    return Unit0667Result(key=key, value=value)
