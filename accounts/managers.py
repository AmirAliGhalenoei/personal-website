from django.core.exceptions import ValidationError
from django.contrib.auth.models import UserManager as BaseUserManager


class UserManager(BaseUserManager):
    def create_user(self, username, password, email=None):
        if not username:
            raise ValidationError("Username required!")

        user = self.model(username=username)
        if email:
            user.email = self.normalize_email(email)
        user.set_password(password)

        user.save(using=self._db)
        return user

    def create_superuser(self, username, password, email=None):
        user = self.create_user(username, password, email)
        user.is_staff = True
        user.is_superuser = True

        user.save(using=self._db)
        return user