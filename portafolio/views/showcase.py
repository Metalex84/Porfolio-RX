"""Static, data-driven presentation of selected work."""

import reflex as rx

from portafolio.data import Capability, Data, Info


def action(
    label: str,
    href: str,
    icon: str = "arrow-up-right",
    primary: bool = False,
    context: str = "",
) -> rx.Component:
    external = href.startswith("https://")
    return rx.link(
        label,
        rx.icon({"github": "code-xml", "linkedin": "contact-round"}.get(icon, icon), size=17),
        href=href,
        is_external=external,
        rel="noopener noreferrer" if external else None,
        aria_label=f"{label}: {context}" if context else label,
        class_name="action action-primary" if primary else "action",
    )


def section_heading(number: str, title: str, description: str) -> rx.Component:
    return rx.box(
        rx.text(number, class_name="eyebrow"),
        rx.heading(title, as_="h2", class_name="section-title"),
        rx.text(description, class_name="section-description"),
        class_name="section-heading",
    )


def navigation(data: Data) -> rx.Component:
    return rx.el.header(
        rx.el.nav(
            rx.link(
                rx.text("ag", as_="span", class_name="monogram"),
                rx.text("Alejandro González", as_="span", class_name="brand-name"),
                href="#inicio",
                class_name="brand",
                aria_label="Alejandro González, inicio",
            ),
            rx.box(
                rx.link("Proyectos", href="#proyectos"),
                rx.link("Enfoque", href="#enfoque"),
                rx.link("Sobre mí", href="#sobre-mi"),
                rx.link("Hablemos", href="#contacto", class_name="nav-contact"),
                class_name="nav-links",
            ),
            aria_label="Navegación principal",
            class_name="navigation page-width",
        ),
        class_name="site-header",
    )


def hero(data: Data) -> rx.Component:
    return rx.el.section(
        rx.box(
            rx.text(data.skill, class_name="eyebrow"),
            rx.heading(data.headline, as_="h1", class_name="hero-title"),
            rx.text(data.introduction, class_name="hero-intro"),
            rx.box(
                action("Explorar proyectos", "#proyectos", "arrow-down", True),
                action("Ver mi GitHub", data.media.github, "github"),
                class_name="actions",
            ),
            rx.text("Web / Backend / Android / IA aplicada", class_name="hero-footnote"),
            class_name="hero-copy",
        ),
        rx.box(
            rx.box(
                rx.image(
                    src=data.avatar,
                    alt="Retrato de Alejandro González",
                    class_name="portrait",
                ),
                rx.box(
                    rx.text(data.name, class_name="portrait-name"),
                    rx.text(
                        rx.icon("map-pin", size=14),
                        data.location,
                        class_name="location",
                    ),
                    class_name="portrait-caption",
                ),
                class_name="portrait-frame",
            ),
            rx.box(
                rx.icon("code-xml", size=21),
                rx.box(
                    rx.text("Construir. Entender. Compartir.", class_name="note-title"),
                    rx.text("Mi forma de aprender y de enseñar.", class_name="muted"),
                ),
                class_name="hero-note",
            ),
            class_name="hero-aside",
        ),
        id="inicio",
        class_name="hero",
    )


def tags(project: Info) -> rx.Component:
    return rx.box(
        *[rx.text(tech.name, as_="span", class_name="tech-tag")
          for tech in project.technologies],
        class_name="tags",
    )


def project_card(project: Info, number: int) -> rx.Component:
    image = [
        rx.box(
            rx.image(
                src=project.image,
                alt=project.image_alt,
                loading="lazy",
                class_name="project-image",
            ),
            class_name="project-image-frame",
        )
    ] if project.image else []
    links = [action("Código", project.github, "github", context=project.title)]
    if project.url:
        links.insert(0, action("Probar aplicación", project.url, primary=True, context=project.title))
    return rx.el.article(
        rx.box(
            rx.text(f"{number:02d} / {project.category}", class_name="eyebrow"),
            rx.icon(project.icon, size=22),
            class_name="project-topline",
        ),
        rx.box(
            rx.box(
                rx.heading(project.title, as_="h3", class_name="project-title"),
                rx.text(project.subtitle, class_name="project-subtitle"),
                rx.text(project.description, class_name="muted project-description"),
                tags(project),
                class_name="project-intro",
            ),
            *image,
            class_name="project-overview",
        ),
        rx.box(
            rx.text("EL RETO", class_name="detail-label"),
            rx.text(project.challenge, class_name="muted"),
            class_name="project-challenge",
        ),
        rx.el.details(
            rx.el.summary("Dentro del proyecto", class_name="project-summary"),
            rx.box(
                rx.text("IMPLEMENTACIÓN", class_name="detail-label"),
                rx.text(project.implementation, class_name="muted"),
                rx.text("ALCANCE", class_name="detail-label"),
                rx.text(project.scope, class_name="muted"),
                class_name="project-details",
            ),
            class_name="technical-details",
        ),
        rx.box(*links, class_name="actions project-actions"),
        class_name="project-card featured" if project.featured else "project-card",
    )


def experiment(project: Info) -> rx.Component:
    return rx.el.article(
        rx.icon(project.icon, size=23, class_name="accent-icon"),
        rx.text(project.category, class_name="eyebrow"),
        rx.heading(project.title, as_="h3", class_name="small-title"),
        rx.text(project.description, class_name="muted"),
        tags(project),
        action("Explorar código", project.github, context=project.title),
        class_name="experiment-card",
    )


def projects(data: Data) -> rx.Component:
    cases = [project for project in data.projects if project.challenge]
    experiments = [project for project in data.projects if not project.challenge]
    return rx.el.section(
        section_heading(
            "01 / TRABAJO SELECCIONADO",
            "Menos promesas. Más proyectos.",
            "Una selección para conocer qué construyo, cómo lo resuelvo y hasta dónde llega cada propuesta.",
        ),
        rx.box(
            *[project_card(project, number) for number, project in enumerate(cases, 1)],
            class_name="projects-grid",
        ),
        rx.box(
            rx.heading("También hay sitio para explorar.", as_="h3", class_name="small-title"),
            rx.text("Fundamentos, curiosidad y alguna necesidad muy personal.", class_name="muted"),
            class_name="experiments-heading",
        ),
        rx.box(*[experiment(project) for project in experiments], class_name="experiments-grid"),
        rx.box(
            rx.text("Aquí hay una selección. El resto vive en GitHub.", class_name="muted"),
            action("Todos los repositorios", f"{data.media.github}?tab=repositories", "github"),
            class_name="repository-link",
        ),
        id="proyectos",
        class_name="content-section",
    )


def capability_card(capability: Capability) -> rx.Component:
    return rx.el.article(
        rx.icon(capability.icon, size=25, class_name="accent-icon"),
        rx.heading(capability.title, as_="h3", class_name="small-title"),
        rx.text(capability.description, class_name="muted"),
        rx.text(capability.tools, class_name="capability-tools"),
        action(capability.evidence, capability.url),
        class_name="capability-card",
    )


def approach(data: Data) -> rx.Component:
    return rx.el.section(
        section_heading(
            "02 / ENFOQUE TÉCNICO",
            "Las herramientas cambian. La curiosidad, no.",
            "No se trata de coleccionar logotipos, sino de elegir herramientas para construir algo que tenga sentido.",
        ),
        rx.box(
            *[capability_card(capability) for capability in data.capabilities],
            class_name="capabilities-grid",
        ),
        id="enfoque",
        class_name="content-section",
    )


def profile(data: Data) -> rx.Component:
    return rx.el.section(
        section_heading(
            "03 / MÁS ALLÁ DEL CÓDIGO",
            "Programo. Enseño. Conecto puntos.",
            "La docencia no sustituye mi faceta de desarrollador: la pone a prueba.",
        ),
        rx.box(
            rx.box(
                rx.text(data.about, class_name="profile-text"),
                rx.box(
                    rx.text("AHORA / IA Y DATOS", class_name="eyebrow"),
                    rx.text(data.now, class_name="muted"),
                    class_name="learning-note",
                ),
                action("Mi trayectoria, en LinkedIn", data.media.linkedin, "linkedin"),
            ),
            rx.box(
                rx.heading("Lo que intento llevar a cada proyecto", as_="h3", class_name="small-title"),
                *[
                    rx.box(
                        rx.text(f"0{index}", as_="span", class_name="principle-number"),
                        rx.text(principle),
                        class_name="principle",
                    )
                    for index, principle in enumerate(data.principles, 1)
                ],
                class_name="principles",
            ),
            class_name="profile-grid",
        ),
        id="sobre-mi",
        class_name="content-section",
    )


def contact(data: Data) -> rx.Component:
    return rx.el.section(
        rx.text("04 / SIGUIENTE CONVERSACIÓN", class_name="eyebrow"),
        rx.heading("¿Construimos algo que merezca la pena?", as_="h2", class_name="contact-title"),
        rx.text(
            "Una idea de producto, un reto técnico o una colaboración. "
            "Cuéntame qué quieres resolver y empezamos por ahí.",
            class_name="section-description",
        ),
        rx.box(
            action("Escríbeme", f"mailto:{data.media.email}", "mail", True),
            action("LinkedIn", data.media.linkedin, "linkedin"),
            action("GitHub", data.media.github, "github"),
            class_name="actions",
        ),
        rx.link(data.media.email, href=f"mailto:{data.media.email}", class_name="contact-email"),
        id="contacto",
        class_name="contact-section",
    )


def footer(data: Data) -> rx.Component:
    return rx.el.footer(
        rx.text(f"{data.name} / Metalex84", class_name="muted"),
        rx.text("Hecho con Python y Reflex. El código sigue en GitHub.", class_name="muted"),
        rx.link("Volver arriba ↑", href="#inicio"),
        class_name="site-footer",
    )
