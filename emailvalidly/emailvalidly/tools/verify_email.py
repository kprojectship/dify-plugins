import json
import re
from http.client import HTTPSConnection, HTTPException
from dify_plugin import Tool


def verify(key, email, event_id, deep=False):
    if not isinstance(email, str) or len(email) > 254 or not re.fullmatch(r"[^\s@]+@[^\s@]+", email):
        raise ValueError("Supply one address without spaces.")
    if not isinstance(event_id, str) or not re.fullmatch(r"[A-Za-z0-9_-]{8,100}", event_id):
        raise ValueError("Use an 8–100 character event ID with letters, numbers, underscores or hyphens.")
    if not isinstance(deep, bool):
        raise ValueError("Deep check must be true or false.")
    if not isinstance(key, str) or not re.fullmatch(r"[!-~]+", key):
        raise ValueError("Check your workspace API key.")
    conn = HTTPSConnection("www.emailvalidly.com", timeout=45)
    try:
        conn.request("POST", "/v1/verify", body=json.dumps({"email": email, "deep": deep}),
                     headers={"Content-Type": "application/json", "Authorization": "Bearer " + key,
                              "Idempotency-Key": event_id})
        res = conn.getresponse()
        if res.status in (401, 403):
            raise ValueError("Check your API key and plan permissions.")
        if res.status == 409:
            raise ValueError("This event is pending or conflicts with a prior request. Retry unchanged inputs only.")
        if res.status != 200:
            raise ValueError(f"Verification returned HTTP {res.status}. Check your allowance and request.")
        data = json.loads(res.read(262144))
        if not isinstance(data, dict) or data.get("status") not in (
            "valid", "likely_valid", "risky", "unknown", "invalid"
        ):
            raise ValueError("Unexpected verification response.")
        return data
    except (OSError, HTTPException, json.JSONDecodeError, UnicodeError):
        raise ValueError("Verification unavailable. Reuse the same event ID for retries.") from None
    finally:
        conn.close()


class VerifyEmailTool(Tool):
    def _invoke(self, tool_parameters):
        result = verify(self.runtime.credentials.get("api_key"), tool_parameters.get("email"),
                        tool_parameters.get("event_id"), tool_parameters.get("deep", False))
        yield self.create_json_message(result)
        yield self.create_text_message(result["status"])
