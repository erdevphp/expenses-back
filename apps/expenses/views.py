from rest_framework import viewsets
from .models import Expense
from .serializers import ExpenseSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.decorators import action


class ExpenseViewSet(viewsets.ModelViewSet):
    serializer_class = ExpenseSerializer

    def get_queryset(self):
        return Expense.objects.filter(
            user=self.request.user
        )

    def perform_create(self, serializer):
        serializer.save(
            user=self.request.user
        )

    @action(detail=False, methods=["get"])
    def calendar(self, request):
        expenses = Expense.objects.filter(user=request.user)

        grouped = {}

        for e in expenses:
            date = e.expense_date.strftime("%Y-%m-%d")

            if date not in grouped:
                grouped[date] = {
                    "date": date,
                    "total": 0,
                    "expenses": []
                }

            grouped[date]["expenses"].append({
                "id": e.id,
                "title": e.title,
                "amount": float(e.amount),
                "category": e.category
            })

            grouped[date]["total"] += float(e.amount)

        return Response(list(grouped.values()))
