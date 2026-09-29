from django.db import models


class ClassroomLayout(models.Model):
    room = models.OneToOneField(
        "academics.Room",
        on_delete=models.CASCADE,
        related_name="classroom_layout",
    )
    rows = models.PositiveSmallIntegerField()
    columns = models.PositiveSmallIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def total_benches(self):
        return self.rows * self.columns

    def __str__(self):
        return f"Layout - {self.room.code}"


class Bench(models.Model):
    classroom_layout = models.ForeignKey(
        ClassroomLayout,
        on_delete=models.CASCADE,
        related_name="benches",
    )
    row_number = models.PositiveSmallIntegerField()
    column_number = models.PositiveSmallIntegerField()
    label = models.CharField(max_length=20)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=[
                    "classroom_layout",
                    "row_number",
                    "column_number",
                ],
                name="unique_bench_position_per_layout",
            ),
            models.UniqueConstraint(
                fields=["classroom_layout", "label"],
                name="unique_bench_label_per_layout",
            ),
        ]

    def __str__(self):
        return f"{self.classroom_layout.room.code} - {self.label}"
