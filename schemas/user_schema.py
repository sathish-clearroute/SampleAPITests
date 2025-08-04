from dataclasses import asdict, dataclass

@dataclass
class UserSchema:
    id: int
    username: str
    firstName: str
    lastName: str
    email: str
    password: str
    phone: str
    userStatus: int

    def to_dict(self):
        return asdict(self)

@dataclass
class UserResponse:
    code: int
    type: str
    message: str