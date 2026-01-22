from locust import HttpUser, task, between
import random

class MyEventsUser(HttpUser):
    wait_time = between(1, 3)
    
    def on_start(self):
        """Initialize test data and register user with some events"""
        self.users = [f"locust_user_{i}" for i in range(1, 11)]
        self.current_user = random.choice(self.users)
    
    @task(3)
    def view_my_events(self):
        """View my events page - primary action"""
        with self.client.get(
            "/my-events",
            params={"user": self.current_user},
            catch_response=True,
            name="/my-events"
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Failed with status {response.status_code}")
    
    @task(1)
    def view_my_events_different_user(self):
        """Test with different users to simulate varied load"""
        user = random.choice(self.users)
        with self.client.get(
            "/my-events",
            params={"user": user},
            catch_response=True,
            name="/my-events?user=random"
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Failed with status {response.status_code}")
