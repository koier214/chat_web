from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """预留后续账号扩展，不新增未确定的业务字段。"""

    class Meta:
        verbose_name = "用户"
        verbose_name_plural = "用户"
