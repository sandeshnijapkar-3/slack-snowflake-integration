from django.http import JsonResponse, HttpResponseForbidden
from django.views.decorators.csrf import csrf_exempt

from .utils.slack_verifier import verify_slack_request
from .services.auth_service import is_authorized
from .services.command_parser import parse_command, CommandError
from .services.password_service import generate_password
from .services.snowflake_service import onboard_user, reset_password, delete_user

@csrf_exempt
def slack_commands(request):
    if request.method != "POST":
        return JsonResponse({"text": "Invalid request"}, status=405)

    if not verify_slack_request(request):
        return HttpResponseForbidden("Invalid Slack signature")

    user_id = request.POST.get("user_id")
    text = request.POST.get("text", "")

    if not is_authorized(user_id):
        return JsonResponse({
            "response_type": "ephemeral",
            "text": "Not authorized"
        })

    try:
        cmd = parse_command(text)
    except CommandError as e:
        return JsonResponse({
            "response_type": "ephemeral",
            "text": str(e)
        })

    if cmd["action"] == "onboard_user":
        pwd = generate_password()
        onboard_user(cmd["username"], cmd["role"], pwd)
        return JsonResponse({
            "response_type": "ephemeral",
            "text": f"✅ User created\nUsername: {cmd['username']}\nTemp Password: {pwd}"
        })

    if cmd["action"] == "reset_password":
        pwd = generate_password()
        reset_password(cmd["username"], pwd)
        return JsonResponse({
            "response_type": "ephemeral",
            "text": f"✅ Password reset\nUsername: {cmd['username']}\nTemp Password: {pwd}"
        })
    
    if cmd["action"] == "delete_user":
        # pwd = generate_password()
        delete_user(cmd["username"])
        return JsonResponse({
            "response_type": "ephemeral",
            "text": f"✅ Deleted\nUsername: {cmd['username']}"
        })