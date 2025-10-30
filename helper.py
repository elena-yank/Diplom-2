from methods.user_methods import UsersMethods

def get_user_access_token(user_data):
    """Get user access token for authentication"""
    email = user_data['email']
    password = user_data['password']
    return UsersMethods.get_user_accessToken(email, password)