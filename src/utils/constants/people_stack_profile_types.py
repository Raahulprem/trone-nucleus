from enum import Enum

class ProfileType(Enum):
    PROFILE_WITH_IMAGE_AND_ID = 'Profile with Image and ID'
    PROFILE_WITH_IMAGE = 'Profile with Image'
    PROFILE_WITH_ID = 'Profile with ID'
    EMAIL_ONLY = 'Email Only'