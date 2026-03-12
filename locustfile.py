import random
from locust import HttpUser, task, between


class RatingSystemUser(HttpUser):
    # Пауза між діями від 1 до 3 секунд (імітація читання сторінки)
    wait_time = between(1, 3)

    @task(4)
    def load_current_leaderboard(self):
        # Користувач заходить на головну (за замовчуванням поточний рік)
        self.client.get("/")

    @task(2)
    def load_previous_leaderboard(self):
        # Користувач вирішив подивитися рейтинг за минулий рік
        self.client.get("/?year=2024-2025")

    @task(3)
    def load_random_teacher_profile(self):
        # Користувач клікає на рандомного викладача з таблиці (ID від 1 до 50)
        teacher_id = random.randint(1, 50)

        # Передаємо name="/teacher/[id]/", щоб Locust групував ці запити в один рядок у статистиці,
        # інакше він створить 50 різних рядків для кожного ID
        with self.client.get(f"/teacher/{teacher_id}/", name="/teacher/[id]/", catch_response=True) as response:
            if response.status_code in [200, 404]:
                response.success()