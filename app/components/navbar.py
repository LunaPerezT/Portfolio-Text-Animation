import reflex as rx


def nav_link(text: str, url: str) -> rx.Component:
    return rx.el.a(
        text,
        href=url,
        class_name="text-sm font-medium text-gray-300 hover:text-white transition-colors duration-200 px-3 py-2 rounded-md hover:bg-slate-800/50",
    )


def navbar() -> rx.Component:
    return rx.el.nav(
        rx.el.div(
            rx.el.div(
                rx.el.a(
                    rx.el.span(
                        "Portfolio",
                        class_name="text-xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-blue-400 to-violet-400",
                    ),
                    href="/",
                    class_name="flex items-center",
                ),
                rx.el.div(
                    nav_link("About", "#about"),
                    nav_link("Projects", "#projects"),
                    nav_link("Skills", "#skills"),
                    nav_link("Contact", "#contact"),
                    class_name="hidden md:flex items-center space-x-4",
                ),
                rx.el.button(
                    rx.icon("menu", class_name="w-6 h-6 text-gray-300"),
                    class_name="md:hidden p-2 rounded-md hover:bg-slate-800",
                ),
                class_name="flex items-center justify-between h-16 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8",
            ),
            class_name="backdrop-blur-md bg-slate-950/80 border-b border-slate-800/50 sticky top-0 z-50",
        )
    )