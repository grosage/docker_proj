from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(blank=True, default='')
    avatar_initials = models.CharField(max_length=3, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.avatar_initials:
            name = self.user.get_full_name() or self.user.username
            parts = name.split()
            if len(parts) >= 2:
                self.avatar_initials = (parts[0][0] + parts[-1][0]).upper()
            else:
                self.avatar_initials = name[:2].upper()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Profile of {self.user.username}"
