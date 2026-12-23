from typing import Any
from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError


class EmailvalidlyProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        # There is no free verification probe. Check credentials on first use.
        key = credentials.get("api_key")
        if not isinstance(key, str) or not key.isascii() or not key.isprintable() or not key or " " in key:
            raise ToolProviderCredentialValidationError("Enter a workspace API key without whitespace.")
