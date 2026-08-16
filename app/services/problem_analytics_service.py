import requests

from app.services.exceptions import (
    CodeChefUserNotFound,
    CodeChefUnavailable
)


BASE_URL = "https://codechef-stats.tashif.codes"


def get_problem_stats(username: str):

    try:

        response = requests.get(
            f"{BASE_URL}/{username}/stats",
            timeout=10
        )

    except requests.RequestException:

        raise CodeChefUnavailable(
            "Unable to connect to CodeChef stats provider"
        )


    if response.status_code == 404:

        raise CodeChefUserNotFound(
            f"CodeChef user '{username}' not found"
        )


    if response.status_code != 200:

        raise CodeChefUnavailable(
            "CodeChef stats provider returned "
            f"{response.status_code}"
        )


    try:

        result = response.json()

    except ValueError:

        raise CodeChefUnavailable(
            "Invalid response from CodeChef stats provider"
        )


    if result.get("status") != "success":

        raise CodeChefUnavailable(
            "CodeChef stats provider returned "
            "an unsuccessful response"
        )


    return result["data"]


def normalize_problem_stats(username: str):

    data = get_problem_stats(username)


    topics = data.get(
        "topicAnalysis",
        []
    )


    normalized_topics = []


    for topic in topics:

        name = topic.get(
            "topic",
            "Unknown"
        )

        count = topic.get(
            "count",
            0
        )


        normalized_topics.append({

            "topic": str(name),

            "count": int(count)

        })


    normalized_topics.sort(
        key=lambda item: item["count"],
        reverse=True
    )


    difficulty = data.get(
        "byDifficulty",
        {}
    )


    return {

        "username":
            username,

        "total_solved":
            int(
                data.get(
                    "totalSolved",
                    0
                )
            ),

        "topics":
            normalized_topics,

        "difficulty":
            difficulty

    }