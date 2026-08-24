def add_user(user, username, **kwargs):
    """Add a new user to the users dictionary using keyword arguments."""
    print(f"{user}\n {username}")
    for key,value in kwargs.items():
        print(f"{key}:{value}")



