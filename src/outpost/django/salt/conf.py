from appconf import AppConf
from django.conf import settings


class SaltAppConf(AppConf):
    MANAGEMENT_URL = "http://localhost"
    MANAGEMENT_USER = __package__
    MANAGEMENT_PASSWORD = None
    MANAGEMENT_PERMISSIONS = [".*"]
    EVENTS_RETRY = 60
    PUBLIC_KEY = """
-----BEGIN PGP PUBLIC KEY BLOCK-----

-----END PGP PUBLIC KEY BLOCK-----
    """
    FILE_STORAGE = None
    LDAP_ATTRIBUTE_MAP = {
        "uidNumber": ["{user.pk}"],
        "gidNumber": ["{user.pk}"],
        "gecos": ["{user.displayname}"],
        "homeDirectory": ["/home/{user.username}"],
        "loginShell": ["/usr/sbin/nologin"],
    }

    class Meta:
        prefix = "salt"
