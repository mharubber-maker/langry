import uuid

from uuid_extensions import uuid7


def generate_uuid() -> str:
    """
    Generate a UUIDv7 string.
    UUIDv7 is preferred over UUIDv4 as it is time-ordered,
    which provides better database indexing performance.
    """
    return str(uuid7())


def is_valid_uuid(val: str) -> bool:
    try:
        uuid.UUID(str(val))
        return True
    except ValueError:
        return False
