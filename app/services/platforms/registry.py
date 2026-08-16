from app.services.platforms.codechef import (
    codechef_service
)


PLATFORMS = {

    "codechef":
        codechef_service
}


def get_platform(
    platform: str
):

    platform = platform.lower()

    service = PLATFORMS.get(
        platform
    )

    if service is None:

        raise ValueError(
            f"Unsupported platform: {platform}"
        )

    return service