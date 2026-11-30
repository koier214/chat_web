"""使用 Django 原生视图保护匿名登录请求的 CSRF。"""
import json

from django.contrib.auth import authenticate, login, logout
from django.http import JsonResponse
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import csrf_protect, ensure_csrf_cookie
from django.views.decorators.http import require_GET, require_POST


def user_data(user):
    """只返回当前用户最小信息，不把 staff 标记当成业务授权。"""
    if not user.is_authenticated:
        return None
    return {"id": user.pk, "username": user.get_username()}


@require_GET
@never_cache
@ensure_csrf_cookie
def csrf(request):
    """建立供同域请求使用的 CSRF Cookie。"""
    return JsonResponse({"detail": "CSRF cookie set"})


@require_GET
@never_cache
def me(request):
    """查询当前会话，不对匿名用户披露其他账号信息。"""
    return JsonResponse({"user": user_data(request.user)})


@require_POST
@never_cache
@csrf_protect
def login_view(request):
    """校验 JSON 凭据并建立 Django Session。"""
    if request.content_type != "application/json":
        return JsonResponse({"detail": "请使用 JSON 请求。"}, status=415)
    try:
        payload = json.loads(request.body)
    except (ValueError, UnicodeDecodeError):
        return JsonResponse({"detail": "JSON 格式无效。"}, status=400)
    if not isinstance(payload, dict):
        return JsonResponse({"detail": "请求必须是 JSON 对象。"}, status=400)
    username, password = payload.get("username"), payload.get("password")
    if not isinstance(username, str) or not isinstance(password, str) or not username or not password:
        return JsonResponse({"detail": "请填写用户名和密码。"}, status=400)
    if len(username) > 150 or len(password) > 1024:
        return JsonResponse({"detail": "凭据长度超出限制。"}, status=400)
    user = authenticate(request, username=username, password=password)
    if user is None:
        return JsonResponse({"detail": "用户名或密码错误。"}, status=400)
    login(request, user)
    return JsonResponse({"user": user_data(user)})


@require_POST
@never_cache
@csrf_protect
def logout_view(request):
    """清理当前会话，匿名请求也保持幂等。"""
    logout(request)
    return JsonResponse({"user": None})
