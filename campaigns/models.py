from django.db import models


class Campaign(models.Model):
    # 채널·상태는 정해진 값 중에서 고르도록 선택지로 둡니다.
    CHANNEL_CHOICES = [
        ("naver", "네이버"),
        ("google", "구글"),
        ("meta", "메타"),
        ("kakao", "카카오"),
        ("youtube", "유튜브"),
        ("etc", "기타"),
    ]
    STATUS_CHOICES = [
        ("planned", "준비중"),
        ("active", "진행중"),
        ("paused", "일시중지"),
        ("ended", "종료"),
    ]

    name = models.CharField("캠페인명", max_length=100)
    channel = models.CharField("채널", max_length=20, choices=CHANNEL_CHOICES)
    start_date = models.DateField("시작일")
    budget = models.PositiveIntegerField("예산(원)")
    status = models.CharField("상태", max_length=20, choices=STATUS_CHOICES, default="planned")
    # 기존 캠페인에는 빈칸("")이 들어가고, admin에서도 비워 둔 채 저장할 수 있습니다.
    manager = models.CharField("담당자", max_length=50, blank=True, default="")

    class Meta:
        verbose_name = "캠페인"
        verbose_name_plural = "캠페인"
        ordering = ["-start_date"]  # 최근 시작한 캠페인이 위로

    def __str__(self):
        return self.name
