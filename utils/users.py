import time
import re
import sqlite3
import secrets
import hashlib
import uuid
from pathlib import Path
from werkzeug.security import generate_password_hash, check_password_hash

BASE_DIR = Path(__file__).resolve().parent.parent

USERNAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]{1,28}[a-z0-9]$")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


class AccountError(Exception):
    """Base error for account related exceptions"""


class UsernameTakenError(AccountError):
    def __init__(self, message: str = "Username is already taken. Please catch this error and have user retry"):
        super().__init__(message)
        pass


class EmailTakenError(AccountError):
    def __init__(self, message: str = "Email is already taken. Please catch this error and have user retry"):
        super().__init__(message)
        pass


class UsernameInvalidError(AccountError):
    def __init__(self,
                 message: str = "Username is invalid. Please catch this error and have user retry or check if correct value is being passed"):
        super().__init__(message)
        pass


class EmailInvalidError(AccountError):
    def __init__(self,
                 message: str = "Email is invalid. Please catch this error and have user retry or check if correct value is being passed"):
        super().__init__(message)
        pass


class PasswordInvalidError(AccountError):
    def __init__(self,
                 message: str = "Password is invalid. Please catch this error and have user retry or check if correct value is being passed"):
        super().__init__(message)
        pass


class PasswordHashError(AccountError):
    def __init__(self, message: str = "Password Hashing Failed"):
        super().__init__(message)
        pass


class AccountDeletionError(AccountError):
    def __init__(self, message: str = "Account deletion failed"):
        super().__init__(message)
        pass


class AccountAuthenticationError(AccountError):
    def __init__(self, message: str = "Account authentication failed"):
        super().__init__(message)
        pass


class InvalidCredentialsError(AccountError):
    def __init__(self, message: str = "Invalid Username or Password"):
        super().__init__(message)
        pass


class InvalidTokenError(AccountError):
    def __init__(self, message: str = "Invalid Token"):
        super().__init__(message)
        pass


class ExpiredSessionError(AccountError):
    def __init__(self, message: str = "Expired Session. Please log back in."):
        super().__init__(message)
        pass


class Users:
    def __init__(self,
                 db_name: str = "popbox.db",
                 schema_name: str = "schema.sql"
                 ):
        """This class is used to interact with the database for account creation.
         On initialization, it will create or fix and connect to the database.

        :param db_name:
        :param schema_name:
        """
        self.db_path = Path.cwd() / db_name
        self.schema_path = Path.cwd() / schema_name
        self.conn = sqlite3.connect(self.db_path)
        self.cur = self.conn.cursor()
        self.conn.executescript(self.schema_path.read_text(encoding="utf-8"))
        self.conn.commit()

    def create_user(self,
                    username: str,
                    password: str,
                    u_id: str | None,
                    email: str | None = None
                    ):
        """
        This function will create a new user in the database.
        Automaticly handles password hashing, credential requirement validation, and creation timestamps.
        Parameter email is optional (for testing or admin purposes).
        Adding user emails is highly recommended for future account recovery.
        :param username:
        :param password:
        :param u_id:
        :param email:
        :raises AccountError: Raises when function runs into a general error.
        :raises UsernameTakenError: Raises when inputted username is taken.
        :raises EmailTakenError: Raises when inputted email is taken.
        :raises UsernameInvalidError: Raises when inputted username does not meet requirements.
        :raises PasswordInvalidError: Raises when inputted password does not meet requirements.
        :raises EmailInvalidError: Raises when inputted email does not meet requirements.
        :return:
        """
        if u_id is None:
            u_id = str(uuid.uuid4())
        def validate_username(username: str = username) -> bool:
            # regex to prevent hyphens from siting at front or back of username (usernames are used for subdomains)
            return USERNAME_RE.fullmatch(username) is not None

        def validate_password(password: str = password) -> bool:
            # Password must be between 8-128 characters long
            return 8 <= len(password) <= 128

        def validate_email(email: str | None = email) -> bool:
            if email is not None:
                return EMAIL_RE.match(email) is not None
            return True

        if (
                validate_password()
                and validate_username()
                and validate_email()
        ):
            # Continue when password, username and email (if any) meets requirements
            password_hash = generate_password_hash(password)
            if check_password_hash(password_hash, password):
                # If password hash is valid, create the account
                # time.time_ns() for 64 bit unix time
                # unix time is called when executing SQL to record when database record is made
                try:
                    self.cur.execute(
                        "INSERT INTO users (id, username, password_hash, email, created_at) VALUES (?, ?, ?, ?, ?)",
                        (u_id, username, password_hash, email, time.time_ns())
                    )
                    self.conn.commit()
                except sqlite3.IntegrityError as e:
                    if "users.username" in str(e):
                        raise UsernameTakenError(f"'{username}' is already taken'")
                    if "users.email" in str(e):
                        raise EmailTakenError(f"'{email}' is already taken'")
                    raise AccountError("Could not create user")
            else:
                raise PasswordHashError("Could not hash password")
        # when user credentials dont meet requirements
        else:
            if not validate_username():
                raise UsernameInvalidError
            if not validate_email():
                raise EmailInvalidError
            if not validate_password():
                raise PasswordInvalidError
        user_folder = BASE_DIR / "user_directory" / str(u_id)
        user_folder.mkdir(parents=True, exist_ok=True)
        return u_id

    def delete_user(self, username: str, password: str) -> None:
        """
        This function automatically handles user deletions
        :param username: Received username
        :param password: Received password
        :raises InvalidCredentialsError: Raises when given username or password is incorrect
        :raises AccountDeletionError: Raises when function fails to delete user. This is a general error.
        :return:
        """
        clean_username = username.strip().lower()
        self.cur.execute(
            "SELECT id, password_hash FROM users WHERE username = ?",
            (clean_username,),
        )
        row = self.cur.fetchone()
        if row is None or not check_password_hash(row[1], password):
            raise InvalidCredentialsError("Invalid username or password")

        user_id = row[0]
        try:
            self.cur.execute("DELETE FROM users WHERE id = ?", (user_id,))
            self.conn.commit()
        except sqlite3.Error as e:
            raise AccountDeletionError(f"Could not delete user '{clean_username}'") from e

    def authenticate_user(self, username: str, password: str) -> tuple[str, int, int]:
        self.cur.execute(
            "SELECT password_hash, id FROM users WHERE username = ?",
            (username.strip().lower(),),
        )
        row = self.cur.fetchone()
        if row is None or not check_password_hash(row[0], password):
            raise InvalidCredentialsError("Invalid username or password")

        user_id = row[1]
        token = secrets.token_urlsafe(32)
        token_hash = hashlib.sha256(token.encode()).hexdigest()
        now = time.time_ns()
        expires_at = now + (30 * 24 * 60 * 60 * 1_000_000_000)

        try:
            self.cur.execute(
                "INSERT INTO sessions (token, user_id, created_at, expires_at) VALUES (?, ?, ?, ?)",
                (token_hash, user_id, now, expires_at),
            )
            self.conn.commit()
            return token, now, expires_at
        except sqlite3.Error as e:
            raise AccountAuthenticationError(f"Could not create session for '{username}'") from e

    def verify_session(self, token: str) -> dict | None:
        token_hash = hashlib.sha256(token.encode()).hexdigest()
        now = time.time_ns()

        self.cur.execute(
            """
            SELECT u.id, u.username, u.email, s.expires_at
            FROM sessions s
            JOIN users u ON u.id = s.user_id
            WHERE s.token = ?
            """,
            (token_hash,),
        )
        row = self.cur.fetchone()
        if row is None:
            raise InvalidTokenError("Invalid token")

        user_id, username, email, expires_at = row
        if now >= expires_at:
            # Clean up expired session
            self.cur.execute("DELETE FROM sessions WHERE token = ?", (token_hash,))
            self.conn.commit()
            raise ExpiredSessionError("Expired Session. Please log in again.")

        return {"id": user_id, "username": username, "email": email}

    def delete_session(self, token: str) -> bool:
        token_hash = hashlib.sha256(token.encode()).hexdigest()

        self.cur.execute(
            "DELETE FROM sessions WHERE token = ?",
            (token_hash,)
        )
        self.conn.commit()
        return self.cur.rowcount > 0

    def disconnect(self):
        self.cur.close()
        self.conn.close()
