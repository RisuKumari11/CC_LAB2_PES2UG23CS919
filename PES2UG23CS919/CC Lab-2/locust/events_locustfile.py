from locust import HttpUser, task, between

class EventsUser(HttpUser):
    wait_time = between(1, 2)

    def on_start(self):
        self.user_param = {"user": "locust_user"}

    @task
    def view_events(self):
        with self.client.get(
            "/events",
            params=self.user_param,
            name="/events",
            catch_response=True
        ) as response:
            if response.status_code != 200:
                response.failure(f"Unexpected status: {response.status_code}")