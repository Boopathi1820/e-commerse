from django.db import models

class TeamSheet(models.Model):

    player_name = models.CharField(max_length=100, null=True)
    total_matches = models.IntegerField(default=0)
    score = models.IntegerField(default=0)
    average = models.FloatField(default=0)

    def save(self, *args, **kwargs):
        if self.total_matches == 0:
            self.average = 0
        else:
            self.average = self.score / self.total_matches

        super().save(*args, **kwargs)

    def __str__(self):

        return(self.player_name)