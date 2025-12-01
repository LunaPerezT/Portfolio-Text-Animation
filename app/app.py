import reflex as rx
from app.components.navbar import navbar
from app.components.hero import hero_section
from app.components.about import about_section
from app.components.projects import projects_section
from app.components.skills import skills_section
from app.components.contact import contact_section
from app.states.state import State


def index() -> rx.Component:
    return rx.el.div(
        navbar(),
        rx.el.main(
            hero_section(),
            about_section(),
            projects_section(),
            skills_section(),
            contact_section(),
            class_name="bg-slate-950 w-full",
        ),
        class_name="font-['Inter'] bg-slate-950 min-h-screen text-slate-200 selection:bg-blue-500/30 selection:text-blue-200",
    )


app = rx.App(
    stylesheets=["/styles.css"],
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index, route="/")