import reflex as rx

from portafolio import data
from portafolio.styles.styles import BASE_STYLE, STYLESHEETS
from portafolio.views.showcase import (
    approach, contact, footer, hero, navigation, profile, projects,
)

DATA = data.data


def index() -> rx.Component:
    return rx.box(
        rx.link("Saltar al contenido", href="#contenido", class_name="skip-link"),
        navigation(DATA),
        rx.el.main(
            hero(DATA),
            projects(DATA),
            approach(DATA),
            profile(DATA),
            contact(DATA),
            id="contenido",
            class_name="page-width",
        ),
        rx.box(footer(DATA), class_name="page-width"),
        lang="es",
        class_name="portfolio",
    )


app = rx.App(
    # This portfolio is static and is deployed without a Python backend.
    enable_state=False,
    html_lang="es",
    stylesheets=STYLESHEETS,
    style=BASE_STYLE,
    theme=rx.theme(
        appearance="dark",
        accent_color="jade",
        radius="large",
        gray_color="sage",
    )
)

title = DATA.title
description = DATA.description
image = DATA.image

app.add_page(
    index,
    title=title,
    description=description,
    image=image,
    meta=[
        {"property": "og:title", "content": title},
        {"property": "og:description", "content": description},
        {"property": "og:image", "content": image},
        {"property": "og:type", "content": "website"},
        {"property": "og:locale", "content": "es_ES"},
        {"name": "twitter:card", "content": "summary"},
        {"name": "theme-color", "content": "#101412"},
    ]
)
