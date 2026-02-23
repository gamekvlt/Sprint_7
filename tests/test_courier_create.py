import allure
import pytest

from src.helpers.random_data import new_courier_payload


@allure.feature("Courier")
@allure.story("Create courier")
class TestCourierCreate:

    @allure.title("Courier can be created")
    def test_courier_can_be_created(self, courier_client, courier_cleanup):
        payload = new_courier_payload()
        courier_cleanup(payload)

        resp = courier_client.create(payload)

        assert resp.status_code == 201
        assert resp.json() == {"ok": True}

    @allure.title("Cannot create duplicate courier")
    def test_cannot_create_duplicate_courier(self, courier_client, registered_courier):
        # registered_courier is a setup step (created + scheduled for cleanup in fixture)
        resp = courier_client.create(registered_courier)

        assert resp.status_code == 409

    @allure.title("Create courier requires login")
    def test_create_requires_login(self, courier_client):
        payload = new_courier_payload()
        payload.pop("login")
        resp = courier_client.create(payload)
        assert resp.status_code == 400

    @allure.title("Create courier requires password")
    def test_create_requires_password(self, courier_client):
        payload = new_courier_payload()
        payload.pop("password")
        resp = courier_client.create(payload)
        assert resp.status_code == 400

    @allure.title("Creating courier with existing login returns error")
    def test_create_existing_login_returns_error(self, courier_client, registered_courier):
        payload2 = new_courier_payload()
        payload2["login"] = registered_courier["login"]

        resp = courier_client.create(payload2)

        assert resp.status_code == 409
