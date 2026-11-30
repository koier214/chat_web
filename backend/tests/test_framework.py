"""不连接数据库的 HTTP 与 CSRF 边界测试。"""
from django.test import Client, SimpleTestCase


class FrameworkTests(SimpleTestCase):
    def setUp(self):
        """确保测试不会绕过 CSRF 中间件。"""
        self.client = Client(enforce_csrf_checks=True)

    def test_health_does_not_claim_database_readiness(self):
        response = self.client.get("/api/v1/health/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok", "database_checked": False})

    def test_anonymous_me_and_cache(self):
        response = self.client.get("/api/v1/auth/me/")
        self.assertEqual(response.json(), {"user": None})
        self.assertIn("no-store", response.headers["Cache-Control"])

    def test_login_and_logout_reject_missing_csrf(self):
        for endpoint in ("login", "logout"):
            with self.subTest(endpoint=endpoint):
                response = self.client.post(f"/api/v1/auth/{endpoint}/", {}, content_type="application/json")
                self.assertEqual(response.status_code, 403)

    def test_login_checks_json_after_valid_csrf(self):
        self.client.get("/api/v1/auth/csrf/")
        token = self.client.cookies["csrftoken"].value
        for body in ("{", "[]", '{"username": 1, "password": "x"}', "{}"):
            with self.subTest(body=body):
                response = self.client.post("/api/v1/auth/login/", body, content_type="application/json", HTTP_X_CSRFTOKEN=token)
                self.assertEqual(response.status_code, 400)

    def test_login_rejects_untrusted_origin(self):
        self.client.get("/api/v1/auth/csrf/")
        response = self.client.post("/api/v1/auth/login/", {}, content_type="application/json", HTTP_X_CSRFTOKEN=self.client.cookies["csrftoken"].value, HTTP_ORIGIN="https://untrusted.invalid")
        self.assertEqual(response.status_code, 403)

    def test_get_cannot_login_or_logout(self):
        for endpoint in ("login", "logout"):
            self.assertEqual(self.client.get(f"/api/v1/auth/{endpoint}/").status_code, 405)

    def test_media_directory_is_not_public(self):
        self.assertEqual(self.client.get("/media/private.jpg").status_code, 404)
