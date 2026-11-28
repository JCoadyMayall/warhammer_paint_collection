from .models import Paint

def get_user_collection(user):
    # Returns users paint collection ordered alphabetically by name.
    return Paint.objects.filter(user=user).order_by("name")