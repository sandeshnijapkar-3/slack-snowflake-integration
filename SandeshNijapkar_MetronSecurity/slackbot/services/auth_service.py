from django.conf import settings


def is_authorized(slack_user_id):
    return slack_user_id in settings.AUTHORIZED_SLACK_USERS
