from locust import HttpUser, task, between

class V1(HttpUser):
    wait_time = between(1, 3)
    @task
    def book(self): self.client.post("/v1/bookings")

class V2(HttpUser):
    wait_time = between(1, 3)
    @task
    def book(self): self.client.post("/v2/bookings")