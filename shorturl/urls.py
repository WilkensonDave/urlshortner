from django.urls import path
from shorturl.views import indexView

urlpatterns = [
    path("", indexView.as_view(), name="index"),
    # path("result/", resultView.as_view(), name="result")
]
