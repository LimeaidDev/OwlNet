import time
import re
import sqlite3
from pathlib import Path
from werkzeug.security import generate_password_hash, check_password_hash

USERAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]{1,28}[a-z0-9]$")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+]$")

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
    def __init__(self, message: str = "Username is invalid. Please catch this error and have user retry or check if correct value is being passed"):
        super().__init__(message)
        pass

class EmailInvalidError(AccountError):
    def __init__(self, message: str = "Email is invalid. Please catch this error and have user retry or check if correct value is being passed"):
        super().__init__(message)
        pass

class PasswordInvaidError(AccountError):
    def __init__(self, message: str = "Password is invalid. Please catch this error and have user retry or check if correct value is being passed"):
        super().__init__(message)
        pass

class PasswordHashError(AccountError):
    def __init__(self, message: str = "Password Hashing Failed"):
        super().__init__(message)
        pass

class users:
    def __init__(self, db_name: str ="owlnet.db", schema_name: str ="schema.sql"):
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

    def create_user(self, username: str, password: str, email: str | None = None):
        """
        This function will create a new user in the database.
        Automaticly handles password hashing, credential requirement validation, and creation timestamps.
        Parameter email is optional (for testing or admin purposes).
        Adding user emails is highly recommended for future account recovery.
        :param username:
        :param password:
        :param email:
        :return:
        """
        # use time.time_ns() for 64 bit unix time
        created_at = time.time_ns()
        def validate_username(username: str = username) -> bool:
            # regex to prevent hyphens from siting at front or back of username (usernames are used for subdomains)
            return USERAME_RE.fullmatch(username) is not None

        def validate_password(password: str = password) -> bool:
            # Password must be between 8-128 characters long
            return 8 <= len(password) <= 128

        def validate_email(email: str | None = email) -> bool:
            if email is not None:
                return EMAIL_RE.fullmatch(email) is not None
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
                        "INSERT INTO users (username, password_hash, email, created_at) VALUES (?, ?, ?, ?)",
                        (username, password_hash, email, time.time_ns())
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
                print(repr(username), USERAME_RE.pattern, USERAME_RE.fullmatch(username))
                raise UsernameInvalidError
            if not validate_email():
                raise EmailInvalidError
            if not validate_password():
                raise PasswordInvaidError

        return self.cur.lastrowid

    def delete_user(self, username: str, password: str):
        # TODO: come back to finnish
        return


