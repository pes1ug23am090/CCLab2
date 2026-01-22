from locust import HttpUser, task, between
import random

class EventsUser(HttpUser):
    wait_time = between(1, 3)
    
    def on_start(self):
        """Initialize test data for each user"""
        self.users = [f"locust_user_{i}" for i in range(1, 11)]
    
    @task(3)
    def view_events(self):
        """View events page - most common action"""
        user = random.choice(self.users)
        with self.client.get(
            "/events",
            params={"user": user},
            catch_response=True,
            name="/events"
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Failed with status {response.status_code}")
    
    @task(1)
    def view_events_invalid_user(self):
        """Test with invalid/empty user parameter"""
        with self.client.get(
            "/events",
            params={"user": ""},
            catch_response=True,
            name="/events?user=empty"
        ) as response:
            if response.status_code in [200, 400, 422]:
                response.success()
            else:
                response.failure(f"Unexpected status {response.status_code}")
