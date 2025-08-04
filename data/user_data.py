from schemas.user_schema import UserSchema

CREATE_USER_PAYLOAD = UserSchema(
    id=0,
    username="testuser",
    firstName="Test",
    lastName="User",
    email="test@example.com",
    password="password123",
    phone="1234567890",
    userStatus=0
)