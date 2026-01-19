from src.utils.constants.people_stack_profile_types import ProfileType 

class ProfileClassifier:
    @staticmethod
    def classify_profile(entry):
        email = entry[0][0]
        details = entry[1][0][0][0] if entry[1] else None
        image_url = details[0] if details and details[0] else None
        profile_id = details[6][0][0] if details and details[6] else None

        if image_url and profile_id:
            profile_type = ProfileType.PROFILE_WITH_IMAGE_AND_ID
        elif image_url:
            profile_type = ProfileType.PROFILE_WITH_IMAGE
        elif profile_id:
            profile_type = ProfileType.PROFILE_WITH_ID
        else:
            profile_type = ProfileType.EMAIL_ONLY

        return {
            'email': email,
            'image_url': image_url,
            'profile_id': profile_id,
            'type': profile_type.value
        }

    @staticmethod
    def classify_profiles(data):
        return [ProfileClassifier.classify_profile(entry) for entry in data]
