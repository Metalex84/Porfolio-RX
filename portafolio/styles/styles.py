from enum import Enum
import reflex as rx

MAX_WIDTH = "900px"
IMAGE_HEIGHT = "200px"


class EmSize(Enum):
    DEFAULT = "1em"  # 16px
    MEDIUM = "2em"
    BIG = "4em"


class Size(Enum):
    ZERO = "0"
    SMALL = "2"  # 8px
    DEFAULT = "4"  # 16px/1em
    MEDIUM = "6"  # 32px
    BIG = "8"  # 48px


STYLESHEETS = [
    "/portfolio.css",
]

BASE_STYLE = {
    "font_family": "'Segoe UI', system-ui, -apple-system, sans-serif",
    "background_color": "#101412",
    "color": "#eff4ef",
    rx.button: {
        "--cursor-button": "pointer"
    }
}
