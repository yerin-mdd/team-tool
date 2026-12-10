from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_GET

from .models import Campaign


def campaign_list(request):
    # DB에서 캠페인을 전부 꺼내 템플릿에 넘깁니다.
    campaigns = Campaign.objects.all()

    # 주소 뒤 ?channel=naver 처럼 채널이 오면 그 채널만 남깁니다.
    # 선택지에 없는 값(오타 등)이 오면 무시하고 전체를 보여줍니다.
    channel = request.GET.get("channel", "")
    valid_channels = dict(Campaign.CHANNEL_CHOICES)
    if channel in valid_channels:
        campaigns = campaigns.filter(channel=channel)
    else:
        channel = ""

    return render(request, "campaigns/campaign_list.html", {
        "campaigns": campaigns,
        "channel_choices": Campaign.CHANNEL_CHOICES,  # 드롭다운 항목
        "selected_channel": channel,                  # 지금 고른 채널 ("" = 전체)
    })


@require_GET  # 조회 전용: GET 이외의 요청은 405로 거절
def campaign_list_api(request):
    # 템플릿 대신 파이썬 dict 목록을 만들어 JSON으로 돌려줍니다.
    results = [
        {
            "id": c.id,
            "name": c.name,
            "channel": c.channel,                          # 저장값 (예: naver)
            "channel_display": c.get_channel_display(),    # 표시명 (예: 네이버)
            "start_date": c.start_date.isoformat(),        # 날짜는 JSON에 없으므로 문자열로
            "budget": c.budget,
            "status": c.status,
            "status_display": c.get_status_display(),
        }
        for c in Campaign.objects.all()
    ]
    return JsonResponse(
        {"count": len(results), "results": results},
        json_dumps_params={"ensure_ascii": False},  # 한글을 \uXXXX 대신 그대로 출력
    )
