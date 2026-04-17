from django import db
from django.contrib.auth import (
    check_password_with_timing_attack_mitigation,
    get_user_model,
)

UserModel = get_user_model()


def check_password(environ, username, password):
    """
    Authenticate against Django's auth database.

    mod_wsgi docs specify None, True, False,
    as return value depending
    on whether the user exists and authenticates.

    Return None if the user does not exist or inactive,
    return False if the user exists but
    password is not correct, and return True otherwise.

    """

    # db connection state is managed similarly to the wsgi handler
    # as mod_wsgi may call these functions outside of a request/response cycle

    db.reset_queries()
    try:
        try:
            user = UserModel._default_manager.get_by_natural_key(username)
        except UserModel.DoesNotExist:
            user = None

        if user and not user.is_active:
            user = None

        return check_password_with_timing_attack_mitigation(user, password)

    finally:
        db.close_old_connections()


def groups_for_user(environ, username):
    """
    Authorize a user based on groups
    """
    db.reset_queries()
    try:
        try:
            user = UserModel._default_manager.get_by_natural_key(username)
        except UserModel.DoesNotExist:
            return []
        if not user.is_active:
            return []
        return [group.name.encode() for group in user.groups.all()]
    finally:
        db.close_old_connections()
