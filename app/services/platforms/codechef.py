import requests

from app.services.exceptions import (
    CodeChefUserNotFound,
    CodeChefProfileUnavailable,
    CodeChefRateLimited,
    CodeChefUnavailable
)


BASE_URL = "https://codechef-stats.tashif.codes"


class CodeChefService:

    platform = "codechef"


    def get_codechef_data(
        self,
        username: str
    ):

        try:

            response = requests.get(
                f"{BASE_URL}/{username}/contests",
                timeout=10
            )

        except requests.Timeout:

            raise CodeChefUnavailable(
                "CodeChef data provider timed out"
            )

        except requests.RequestException:

            raise CodeChefUnavailable(
                "Unable to connect to CodeChef data provider"
            )


        if response.status_code == 404:

            raise CodeChefUserNotFound(
                f"CodeChef user '{username}' not found"
            )


        if response.status_code == 403:

            raise CodeChefProfileUnavailable(
                "The CodeChef profile is currently unavailable or restricted"
            )


        if response.status_code == 429:

            raise CodeChefRateLimited(
                "CodeChef data provider is temporarily rate limited. "
                "Please try again later."
            )


        if response.status_code >= 500:

            raise CodeChefUnavailable(
                "CodeChef data provider is temporarily unavailable"
            )


        if response.status_code != 200:

            raise CodeChefUnavailable(
                "CodeChef data provider returned "
                f"{response.status_code}"
            )


        try:

            result = response.json()

        except ValueError:

            raise CodeChefUnavailable(
                "Invalid response from CodeChef data provider"
            )


        if result.get("status") != "success":

            raise CodeChefUnavailable(
                "CodeChef data provider returned "
                "an unsuccessful response"
            )


        if not result.get("data"):

            raise CodeChefUnavailable(
                "CodeChef data provider returned "
                "no profile data"
            )


        return result["data"]


    def normalize_profile(
        self,
        username: str
    ):

        data = self.get_codechef_data(
            username
        )


        history = data.get(
            "history",
            []
        )


        history = sorted(
            history,
            key=lambda contest:
                contest["timestamp"]
        )


        normalized_history = []


        previous_rating = None


        for contest in history:

            rating = int(
                contest["rating"]
            )


            if previous_rating is None:

                rating_change = 0

            else:

                rating_change = (
                    rating -
                    previous_rating
                )


            normalized_history.append({

                "contest_name":
                    contest["name"],

                "date":
                    contest["date"],

                "rating":
                    rating,

                "rating_change":
                    rating_change,

                "rank":
                    contest.get(
                        "ranking"
                    ) or 0

            })


            previous_rating = rating


        return {

            "platform":
                self.platform,

            "username":
                username,

            "current_rating":
                int(data["rating"]),

            "max_rating":
                int(data["maxRating"]),

            "contests_participated":
                int(data["count"]),

            "rating_history":
                normalized_history

        }


codechef_service = CodeChefService()