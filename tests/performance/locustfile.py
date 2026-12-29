"""Performance test: visitors browse the public pages."""
from locust import HttpUser, between, task


class Visitor(HttpUser):
    """A visitor who reads the lists and the details."""

    wait_time = between(1, 2)

    @task(3)
    def home(self):
        """Open the home page."""
        self.client.get('/')

    @task(3)
    def lettings(self):
        """Open the list, then one letting."""
        self.client.get('/lettings/')
        self.client.get('/lettings/1/')

    @task(1)
    def profiles(self):
        """Open the list, then one profile."""
        self.client.get('/profiles/')
        self.client.get('/profiles/HeadlinesGazer/')
