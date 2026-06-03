from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Expense(models.Model):

    CATEGORY_CHOICES = (
        ("Alimentation", "Alimentation"),
        ("Transport", "Transport"),
        ("Logement", "Logement"),
        ("Sante", "Santé"),
        ("Education", "Education"),
        ("Loisirs", "Loisirs"),
        ("Abonnements", "Abonnements"),
        ("Shopping", "Shopping"),
        ("Epargne", "Epargne"),
        ("Business", "Business"),
        ("Autre", "Autre"),
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="expenses"
    )

    title = models.CharField(max_length=255)

    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        default="Autre"
    )

    expense_date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-expense_date", "-id"]

    def __str__(self):
        return f"{self.title} - {self.amount}"