import reflex as rx
from .split_text import split_text


def skill_badge(name: str, icon: str) -> rx.Component:
    return rx.el.div(
        rx.icon(icon, class_name="w-6 h-6 text-blue-400 mb-2"),
        rx.el.span(name, class_name="font-medium text-gray-200"),
        class_name="flex flex-col items-center justify-center p-4 bg-slate-900 rounded-xl border border-slate-800 hover:border-blue-500/50 hover:bg-slate-800 transition-all duration-300",
    )


def skill_category(title: str, skills: list[tuple[str, str]]) -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            title,
            class_name="text-xl font-semibold text-white mb-6 flex items-center before:content-[''] before:block before:w-1 before:h-6 before:bg-blue-500 before:mr-3 before:rounded-full",
        ),
        rx.el.div(
            rx.foreach(skills, lambda s: skill_badge(s[0], s[1])),
            class_name="grid grid-cols-2 gap-4",
        ),
        class_name="bg-slate-900/30 p-6 rounded-2xl border border-slate-800/50",
    )


def skills_section() -> rx.Component:
    frontend_skills = [
        ("React", "layout-template"),
        ("TypeScript", "file-code"),
        ("Tailwind", "palette"),
        ("Next.js", "globe"),
    ]
    backend_skills = [
        ("Python", "terminal"),
        ("Node.js", "server"),
        ("PostgreSQL", "database"),
        ("GraphQL", "network"),
    ]
    tools_skills = [
        ("Git", "git-branch"),
        ("Docker", "container"),
        ("Figma", "pen-tool"),
        ("AWS", "cloud"),
    ]
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                split_text(
                    "Technical Skills",
                    split_by="chars",
                    animation_type="pop_in",
                    class_name="text-3xl md:text-4xl font-bold text-white text-center mb-4 justify-center",
                    delay_base=50,
                ),
                rx.el.p(
                    "A snapshot of the technologies and tools I use to build digital products.",
                    class_name="text-gray-400 text-center max-w-2xl mx-auto mb-16",
                ),
            ),
            rx.el.div(
                skill_category("Frontend Development", frontend_skills),
                skill_category("Backend & Database", backend_skills),
                skill_category("Tools & Deployment", tools_skills),
                class_name="grid grid-cols-1 md:grid-cols-3 gap-8",
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-24",
        ),
        id="skills",
        class_name="bg-slate-950 w-full border-t border-slate-900/50",
    )