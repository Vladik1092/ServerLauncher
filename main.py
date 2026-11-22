import os
import sys
import certifi
import requests
from urllib3.util.retry import Retry
from requests.adapters import HTTPAdapter


# Настройка сертификатов
if getattr(sys, 'frozen', False):
    base_path = sys._MEIPASS
    cacert_path = os.path.join(base_path, 'certifi', 'cacert.pem')
    if os.path.exists(cacert_path):
        os.environ['SSL_CERT_FILE'] = cacert_path
        os.environ['REQUESTS_CA_BUNDLE'] = cacert_path
else:
    os.environ['SSL_CERT_FILE'] = certifi.where()
    os.environ['REQUESTS_CA_BUNDLE'] = certifi.where()

# Патч для автоматических повторов при таймауте
old_send = HTTPAdapter.send
def new_send(self, request, **kwargs):
    if kwargs.get("timeout") is None:
        kwargs["timeout"] = (10, 30)  # 10 сек на подключение, 30 сек на чтение
    return old_send(self, request, **kwargs)

HTTPAdapter.send = new_send

from ui import create_window

if __name__ == "__main__":
    create_window()