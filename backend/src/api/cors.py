def get_cors_config():
    """
    CORS configuration for local development.
    Allows requests from the React dev server.
    """
    return {
        "allow_origins": ["http://localhost:5173"],
        "allow_credentials": True,
        "allow_methods": ["*"],
        "allow_headers": ["*"],
    }
