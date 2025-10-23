import uuid
from uuid import UUID

from pydantic import BaseModel, field_validator
from rich import print


class User(BaseModel):
    name: str
    id: str|None = None

    @field_validator("id")
    def validate_id(cls, user_id: str | None) -> str | None:
        try:
            user_id = uuid.UUID(user_id, version=4)
            print(f"{user_id} is valid")
            return user_id
        except ValueError:
            print(f"{user_id} is invalid")
            return None


users = [
    User(name="alpha", id=str(uuid.uuid4())),
    User(name="beta"),
    User(name="omega", id="invalid"),
]
res: list[User] = [user for user in users]
print (*res, sep="\n")
