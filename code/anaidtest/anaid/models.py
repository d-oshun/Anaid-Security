# from django.db import models
# from django.contrib.auth.models import AbstractUser, BaseUserManager 

# class Category(models.Model):
#     id = models.AutoField(primary_key=True)
#     name = models.CharField(max_length=100)
#     risk_score = models.FloatField(default=0.0)
#     def __str__(self):
#         return self.name


# class Data(models.Model):
#     id = models.AutoField(primary_key=True)
#     name = models.CharField(max_length=100, unique=True) 
#     SENSITIVITY_CHOICES = [
#         ('high', 'High'),
#         ('medium', 'Medium'),
#         ('low', 'Low'),
#     ]
#     sensitivity = models.CharField(
#         max_length=10,
#         choices=SENSITIVITY_CHOICES,
#         default='medium',
#     )
#     def __str__(self):
#         return self.name


# class APP(models.Model):
#     id = models.AutoField(primary_key=True)
#     APP_id = models.BigIntegerField(unique=True)
#     name = models.CharField(max_length=100, default='',)
#     category = models.ForeignKey(Category, on_delete=models.CASCADE)
#     data = models.ManyToManyField(Data, related_name='APPs')
#     risk_score = models.FloatField(default=0.0)
#     rel_risk_score = models.FloatField(default=0.0)
#     def __str__(self):
#         return self.name

# class UserManager(BaseUserManager):
#     use_in_migrations = True

#     def _create_user(self, email, password, **extra_fields):
#         """Create and save a User with the given email and password."""
#         if not email:
#             raise ValueError('The given email must be set')
#         email = self.normalize_email(email)
        
#         # Add username handling
#         extra_fields.setdefault('username', None)  # Set username to None by default
#         user = self.model(email=email, **extra_fields)
#         user.set_password(password)
#         user.save(using=self._db)
#         return user
    
#     def create_user(self, email, password=None, **extra_fields):
#         """Create and save a regular User with the given email and password."""
#         extra_fields.setdefault('is_staff', False)
#         extra_fields.setdefault('is_superuser', False)
#         return self._create_user(email, password, **extra_fields)

#     def create_superuser(self, email, password, **extra_fields):
#         """Create and save a SuperUser with the given email and password."""
#         extra_fields.setdefault('is_staff', True)
#         extra_fields.setdefault('is_superuser', True)

#         if extra_fields.get('is_staff') is not True:
#             raise ValueError('Superuser must have is_staff=True.')
#         if extra_fields.get('is_superuser') is not True:
#             raise ValueError('Superuser must have is_superuser=True.')

#         return self._create_user(email, password, **extra_fields)


# class User(AbstractUser):
#     id = models.AutoField(primary_key=True)
#     email = models.EmailField('Email', unique=True)
#     app = models.ManyToManyField(APP, related_name='Users')

#     username = models.CharField(
#         max_length=150,
#         null=True,
#         blank=True,
#         unique=False,  # Remove unique constraint
#         default=None   # Allow null values
#     )

#     USERNAME_FIELD = 'email'
#     REQUIRED_FIELDS = []

#     # Add unique related_name attributes to avoid clashes
#     groups = models.ManyToManyField(
#         'auth.Group',
#         verbose_name='groups',
#         blank=True,
#         help_text='The groups this user belongs to. A user will get all permissions granted to each of their groups.',
#         related_name="anaid_user_groups",  # Unique related_name
#         related_query_name="user",
#     )
#     user_permissions = models.ManyToManyField(
#         'auth.Permission',
#         verbose_name='user permissions',
#         blank=True,
#         help_text='Specific permissions for this user.',
#         related_name="anaid_user_permissions",  # Unique related_name
#         related_query_name="user",
#     )

#     objects = UserManager()


from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager 
from django.contrib.auth.models import User

class Category(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    risk_score = models.FloatField(default=0.0)
    def __str__(self):
        return self.name


class Data(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100, unique=True) 
    SENSITIVITY_CHOICES = [
        ('high', 'High'),
        ('medium', 'Medium'),
        ('low', 'Low'),
    ]
    sensitivity = models.CharField(
        max_length=10,
        choices=SENSITIVITY_CHOICES,
        default='medium',
    )
    def __str__(self):
        return self.name


class APP(models.Model):
    id = models.AutoField(primary_key=True)
    APP_id = models.BigIntegerField(unique=True)
    name = models.CharField(max_length=100, default='',)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    data = models.ManyToManyField(Data, related_name='APPs')
    risk_score = models.FloatField(default=0.0)
    rel_risk_score = models.FloatField(default=0.0)
    def __str__(self):
        return self.name

from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager

class UserManager(BaseUserManager):
    use_in_migrations = True

    # def _create_user(self, email, password, **extra_fields):
    #     """Create and save a User with the given email and password."""
    #     if not email:
    #         raise ValueError('The given email must be set')
    #     email = self.normalize_email(email)
    #     user = self.model(email=email, **extra_fields)
    #     user.set_password(password)
    #     user.save(using=self._db)
    #     return user

    def _create_user(self, email, password, **extra_fields):
        if not email:
            raise ValueError('The given email must be set')
        
        email = self.normalize_email(email)
        extra_fields.setdefault('username', email)  # Use email as username
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_user(self, email, password=None, **extra_fields):
        """Create and save a regular User with the given email and password."""
        extra_fields.setdefault('is_staff', False)
        extra_fields.setdefault('is_superuser', False)
        return self._create_user(email, password, **extra_fields)

    def create_superuser(self, email, password, **extra_fields):
        """Create and save a SuperUser with the given email and password."""
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')

        return self._create_user(email, password, **extra_fields)


class User(AbstractUser):
    id = models.AutoField(primary_key=True)
    email = models.EmailField('Email', unique=True)
    apps = models.ManyToManyField(APP, blank=True, related_name='users')

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    # Add unique related_name attributes to avoid clashes
    groups = models.ManyToManyField(
        'auth.Group',
        verbose_name='groups',
        blank=True,
        help_text='The groups this user belongs to. A user will get all permissions granted to each of their groups.',
        related_name="anaid_user_groups",  # Unique related_name
        related_query_name="user",
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        verbose_name='user permissions',
        blank=True,
        help_text='Specific permissions for this user.',
        related_name="anaid_user_permissions",  # Unique related_name
        related_query_name="user",
    )

    objects = UserManager()
