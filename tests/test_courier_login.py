import allure

from src.helpers.random_data import new_courier_payload


@allure.feature("Courier")
@allure.story("Login courier")
class TestCourierLogin:

    @allure.title("Courier can login and returns id")
    def test_courier_can_login_and_returns_id(self, courier_client, registered_courier):
        resp = courier_client.login({
            "login": registered_courier["login"],
            "password": registered_courier["password"],
        })

        assert resp.status_code == 200
        body = resp.json()
        assert "id" in body and isinstance(body["id"], int)

    @allure.title("Login requires login field")
    def test_login_requires_login(self, courier_client, registered_courier):
        resp = courier_client.login({
            "password": registered_courier["password"],
        })
        assert resp.status_code == 400

    @allure.title("Login requires password field")
    def test_login_requires_password(self, courier_client, registered_courier):
        resp = courier_client.login({
            "login": registered_courier["login"],
        })
        assert resp.status_code == 400

    @allure.title("Wrong password returns error")
    def test_login_wrong_credentials_returns_error(self, courier_client, registered_courier):
        resp = courier_client.login({
            "login": registered_courier["login"],
            "password": "wrong_password",
        })
        assert resp.status_code == 404

    @allure.title("Nonexistent user returns error")
    def test_login_nonexistent_user_returns_error(self, courier_client):
        resp = courier_client.login({
            "login": "nonexistent_user_12345",
            "password": "nope",
        })
        assert resp.status_code == 404
