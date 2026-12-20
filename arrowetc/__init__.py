from importlib.metadata import PackageNotFoundError, version

from .arrowetc import (
    ArrowETC,
    FloatLike,
    HorizontalAlignment,
    Point,
    VerticalAlignment,
)

__all__ = [
    "ArrowETC",
    "FloatLike",
    "HorizontalAlignment",
    "Point",
    "VerticalAlignment",
]

try:
    __version__ = version(__name__)
except PackageNotFoundError:
    __version__ = "unknown"

__all__ = ["ArrowETC"]
