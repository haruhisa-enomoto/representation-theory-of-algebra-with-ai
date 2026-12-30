"""Autonomous finite boxes for the binary two-simple Cartan search."""

__all__ = [
    "CampaignLimits",
    "CampaignRequest",
    "RankTwoProfile",
    "census_dimension",
    "screen_profile_route1",
]


def __getattr__(name: str):
    """Keep planning/status startup independent of solver-heavy stages."""

    if name in {"CampaignLimits", "CampaignRequest"}:
        from . import models

        value = getattr(models, name)
    elif name in {"RankTwoProfile", "census_dimension"}:
        from . import census

        value = getattr(census, name)
    elif name == "screen_profile_route1":
        from . import route1

        value = route1.screen_profile_route1
    else:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    globals()[name] = value
    return value
