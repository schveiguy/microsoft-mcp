from fastmcp.server.auth.providers.azure import AzureProvider

azureAuth = AzureProvider(
        # NOTE: id and secrets and everything else should come from env
        required_scopes: ["User.Read", "email", "profile", "email"]
        )
