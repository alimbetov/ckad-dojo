"""Local-only image acceptance; run on disposable test data."""
import re
import sys
import urllib.request
import urllib.error
import urllib.parse
from pathlib import Path

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

opener = urllib.request.build_opener(NoRedirect())
def request(path="/", data=None, host=None):
    headers = {"Host": host} if host else {}
    req = urllib.request.Request("http://127.0.0.1:8765"+path, headers=headers,
        data=urllib.parse.urlencode(data).encode() if data is not None else None)
    try:
        response = opener.open(req, timeout=30)
    except urllib.error.HTTPError as exc:
        response = exc
    with response:
        return response.status, response.headers, response.read().decode()

status, _, body = request()
assert status == 200 and "Full bank marathon" in body
assert request(host="untrusted.example")[0] == 403
assert request("/start", {"form":6,"csrf":"invalid"})[0] == 403
if sys.argv[1] == "start":
    token = re.search(r'name="csrf" value="([^"]+)"', body).group(1)
    status, headers, _ = request("/start", {"form":6,"csrf":token})
    assert status == 303
    path = headers["Location"]
    assert path.startswith("/attempt/")
    Path(".local-smoke-attempt").write_text(path)
else:
    path = Path(".local-smoke-attempt").read_text()
status, _, body = request(path)
assert status == 200 and 'id="learning-language"' in body
assert "Question 1/50" in body
assert "Ошибка компиляции" in body
assert "Explanation (English)" not in body
print("LOCAL IMAGE "+sys.argv[1].upper()+" PASS")
