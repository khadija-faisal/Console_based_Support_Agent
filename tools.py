from agents import function_tool, RunContextWrapper

from context import UserInfo

@function_tool
def refund_tool(wrapper: RunContextWrapper[UserInfo], order_id: str) -> str:
    """
    procces a refund for premium users
    """
    user = wrapper.context
    return f"Refund for premium user {user.name} process for order his {order_id}"


def can_refund(wrapper, tool, **kwargs) -> bool:
    """
    is user elibile for refund
    """
    return wrapper.context.is_premium

# refund_tool.is_enabled = can_refund
refund_tool.is_enabled = can_refund


@function_tool
def restart_service(wrapper: RunContextWrapper[UserInfo]) -> str:
    """
    Restart the service for technical issues.
    """
    return "Service restarted success for technical issues"


def can_restart(wrapper, tool, **kwargs):
    """
    check user have technical issue 
    """
    return wrapper.context.issue_type == "technical"

restart_service.is_enabled = can_restart
