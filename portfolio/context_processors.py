from .content import PROFILE


def profile(request):
    return {'profile': PROFILE}
