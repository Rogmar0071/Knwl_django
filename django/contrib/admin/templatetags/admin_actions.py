from django.template import Library

from .base import InclusionAdminNode

register = Library()


def admin_actions(context):
    """
    Track the number of times the action field has been rendered on the page,
    so we know which value to use.
    """
    context["action_index"] = context.get("action_index", -1) + 1
    return context


@register.tag(name="admin_actions")
def admin_actions_tag(parser, token):
    return InclusionAdminNode(
        "admin_actions", parser, token, func=admin_actions, template_name="actions.html"
    )
