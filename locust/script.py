from locust import HttpUser, TaskSet, task
class UserTasks(TaskSet):

    @task
    def index(self):
        self.client.get("/2026/05/04/panteao/")
        
    # /2026/05/04/coliseu/
    # /2026/05/04/lorem-ipsum/
    # /2026/05/04/panteao/

class WebsiteUser(HttpUser):
    tasks = [UserTasks]