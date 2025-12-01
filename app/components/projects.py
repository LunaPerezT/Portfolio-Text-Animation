import reflex as rx
from typing import TypedDict
from .split_text import split_text


class Project(TypedDict):
    title: str
    description: str
    tags: list[str]
    image: str
    github: str
    demo: str


PROJECTS: list[Project] = [
    {
        "title": "E-Commerce Dashboard",
        "description": "A comprehensive analytics dashboard for online retailers featuring real-time sales tracking, inventory management, and customer insights visualizations.",
        "tags": ["React", "TypeScript", "Tailwind", "Supabase"],
        "image": "/placeholder.svg",
        "github": "#",
        "demo": "#",
    },
    {
        "title": "AI Content Generator",
        "description": "SaaS application that leverages large language models to help marketers generate SEO-optimized blog posts and social media captions in seconds.",
        "tags": ["Python", "OpenAI API", "Next.js", "Stripe"],
        "image": "/placeholder.svg",
        "github": "#",
        "demo": "#",
    },
    {
        "title": "Task Management App",
        "description": "Collaborative project management tool with kanban boards, real-time updates, and team chat functionality designed for remote teams.",
        "tags": ["Vue.js", "Firebase", "Node.js", "Socket.io"],
        "image": "/placeholder.svg",
        "github": "#",
        "demo": "#",
    },
]


def project_card(project: Project, index: int) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.image(
                src=project["image"].to(str),
                alt=project["title"].to(str),
                class_name="w-full h-48 object-cover transition-transform duration-500 group-hover:scale-110",
            ),
            class_name="relative h-48 overflow-hidden border-b border-slate-800",
        ),
        rx.el.div(
            rx.el.h3(
                project["title"],
                class_name="text-xl font-bold text-white mb-2 group-hover:text-blue-400 transition-colors",
            ),
            rx.el.p(
                project["description"],
                class_name="text-gray-400 text-sm leading-relaxed mb-4 line-clamp-3",
            ),
            rx.el.div(
                rx.foreach(
                    project["tags"],
                    lambda tag: rx.el.span(
                        tag,
                        class_name="text-xs font-medium px-2.5 py-1 rounded-full bg-slate-800 text-slate-300 border border-slate-700",
                    ),
                ),
                class_name="flex flex-wrap gap-2 mb-6",
            ),
            rx.el.div(
                rx.el.a(
                    rx.icon("github", class_name="w-5 h-5 mr-2"),
                    "Code",
                    href=project["github"].to(str),
                    class_name="flex items-center text-sm font-medium text-gray-400 hover:text-white transition-colors",
                ),
                rx.el.a(
                    rx.icon("external-link", class_name="w-5 h-5 mr-2"),
                    "Live Demo",
                    href=project["demo"].to(str),
                    class_name="flex items-center text-sm font-medium text-blue-400 hover:text-blue-300 transition-colors ml-6",
                ),
                class_name="flex items-center pt-4 border-t border-slate-800",
            ),
            class_name="p-6",
        ),
        class_name="group bg-slate-900 rounded-xl border border-slate-800 overflow-hidden hover:shadow-2xl hover:shadow-blue-500/10 transition-all duration-300 hover:-translate-y-2",
    )


def projects_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                split_text(
                    "Featured Projects",
                    split_by="chars",
                    animation_type="fade_up",
                    class_name="text-3xl md:text-4xl font-bold text-white text-center mb-4 justify-center",
                    delay_base=40,
                ),
                rx.el.p(
                    "Here are some of the projects I've worked on recently. Each one presented unique challenges and learning opportunities.",
                    class_name="text-gray-400 text-center max-w-2xl mx-auto mb-16",
                ),
            ),
            rx.el.div(
                rx.foreach(PROJECTS, lambda p, i: project_card(p, i)),
                class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8",
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-24",
        ),
        id="projects",
        class_name="bg-slate-950 w-full border-t border-slate-900/50",
    )