from django.db import models

class Question(models.Model):
    text = models.TextField()
    option_a = models.CharField(max_length=255)
    option_b = models.CharField(max_length=255)
    option_c = models.CharField(max_length=255, blank=True, null=True)
    option_d = models.CharField(max_length=255, blank=True, null=True)
    correct_option = models.CharField(max_length=1)  # "A"/"B"/"C"/"D"
    difficulty = models.FloatField(default=0.5)   # 0 = easy, 1 = hard
    topic = models.CharField(max_length=100, default="General")

    def __str__(self):
        return self.text[:70]

class Attempt(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    user_id = models.IntegerField(default=1)  # simple integer user id
    is_correct = models.BooleanField()
    timestamp = models.DateTimeField(auto_now_add=True)
    time_taken = models.FloatField(null=True, blank=True)
