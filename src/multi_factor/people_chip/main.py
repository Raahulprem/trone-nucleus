from src.multi_factor.people_chip.people_stack_api import PeopleStackAPI
from src.multi_factor.people_chip.profile_classifier import ProfileClassifier

class ProfileManager:
    @staticmethod
    def fetch_and_classify_profiles(emails):
        status_code, response_text = PeopleStackAPI.lookup(emails)
        if status_code == 200:
            # Assuming the response text needs to be parsed (JSON or similar)
            import json
            response_data = json.loads(response_text)
            classified_profiles = ProfileClassifier.classify_profiles(response_data)
            return classified_profiles
        else:
            print(f"Error fetching profiles: Status code {status_code}")
            return []


if __name__ == "__main__":
    emails = ["example1@example.com", "example2@example.com"]
    profiles = ProfileManager.fetch_and_classify_profiles(emails)
    print(profiles)
