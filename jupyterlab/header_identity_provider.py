from jupyter_server.auth import IdentityProvider, User

# Edit this dictionary to customize the name and initials for known users
known_users = {
    # "johndoe": {
    #     "name": "John Doe",
    #     "initials": "JD",
    # },
}

class HeaderIdentityProvider(IdentityProvider):
    def get_user(self, handler):
        # X-Forwarded-User
        username = handler.request.headers.get("X-Forwarded-User")
        if not username:
            return None
        
        name = known_users[username]["name"] if username in known_users else username
        avatar_url = f"https://github.com/{username}.png"
        initials = known_users[username]["initials"] if username in known_users else username[0:2].upper()
        
        return User(username=username, name=name, avatar_url=avatar_url, initials=initials)