from locust import HttpUser, task, between

class MyEventsUser(HttpUser):
    wait_time = between(1, 2)

    def on_start(self):
        self.params = {"user": "locust_user"}

    @task
    def view_my_events(self):
        with self.client.get(
            "/my-events",
            params=self.params,
            name="/my-events",
            catch_response=True
        ) as response:
            if response.status_code != 200:
                response.failure(f"Unexpected status: {response.status_code}")
