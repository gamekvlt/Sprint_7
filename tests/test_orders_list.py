import allure

from src.clients.orders_client import OrdersClient


@allure.feature("Orders")
@allure.story("List orders")
class TestOrdersList:

    @allure.title("Orders list returns orders array")
    def test_orders_list_returns_orders_list(self):
        client = OrdersClient()

        resp = client.list()

        assert resp.status_code == 200
        body = resp.json()
        assert "orders" in body
        assert isinstance(body["orders"], list)
