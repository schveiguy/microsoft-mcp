from fastmcp.server.auth.providers.azure import AzureProvider
import os

azureAuth = AzureProvider(
        # NOTE: id and secrets and everything else should come from env
        # required_scopes=["User.Read", "email", "profile", "email"],
        required_scopes=["openid", "profile"],
        base_url=os.getenv("BASE_URL", "http://localhost:8000")
        )
