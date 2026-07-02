from passlib.context import CryptContext
from jose import jwt


SECRET_KEY = "squadup_secret_key"
ALGORITHM = "HS256"


password_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


def hash_password(password):
    password = password[:72]
    return password_context.hash(password)


def verify_password(plain, hashed):
    plain = plain[:72]
    return password_context.verify(
        plain,
        hashed
    )


def create_token(data):
    return jwt.encode(
        data,
        SECRET_KEY,
        algorithm=ALGORITHM
    )