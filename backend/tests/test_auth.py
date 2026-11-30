"""需要专用 MySQL 测试数据库的真实会话测试。"""
from django.contrib.auth import get_user_model
from django.test import Client, TestCase


class SessionTests(TestCase):
    def test_login_rotation_session_and_logout(self):
        """验证令牌轮换、会话读取与退出后的匿名状态。"""
        get_user_model().objects.create_user(username="test_user", password="test-only-password")
        client = Client(enforce_csrf_checks=True)
        client.get("/api/v1/auth/csrf/")
        before = client.cookies["csrftoken"].value
        response = client.post("/api/v1/auth/login/", {"username": "test_user", "password": "test-only-password"}, content_type="application/json", HTTP_X_CSRFTOKEN=before)
        self.assertEqual(response.status_code, 200)
        after = client.cookies["csrftoken"].value
        self.assertNotEqual(before, after)
        self.assertEqual(client.get("/api/v1/auth/me/").json()["user"]["username"], "test_user")
        self.assertEqual(client.post("/api/v1/auth/logout/", HTTP_X_CSRFTOKEN=before).status_code, 403)
        self.assertEqual(client.post("/api/v1/auth/logout/", HTTP_X_CSRFTOKEN=after).status_code, 200)
        self.assertIsNone(client.get("/api/v1/auth/me/").json()["user"])
