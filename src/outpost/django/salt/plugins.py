from .conf import settings
from . import models


def rfc2307(target, username, usergroup):
    model = {
        "BE": models.StaffUser,
        "S": models.StudentUser,
        "E": models.ExternalUser,
    }.get(usergroup)
    if not model:
        return
    try:
        user = model.objects.get(person__username=username)
    except model.DoesNotExist:
        return
    if not user.systemuser_set.filter(system__ldap=target).exists():
        return
    return {
        k: [sv.format(user=user) for sv in v]
        for k, v in settings.SALT_LDAP_ATTRIBUTE_MAP.items()
    }
