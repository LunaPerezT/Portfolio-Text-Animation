import reflex as rx
from .split_text import split_text


def hero_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.span(
                    "Available for work",
                    class_name="relative inline-flex rounded-full h-2 w-2 bg-green-500 mr-2 animate-pulse",
                ),
                "Welcome to my portfolio",
                class_name="inline-flex items-center px-3 py-1 rounded-full border border-slate-700/50 bg-slate-800/50 text-xs font-medium text-blue-200 mb-8 backdrop-blur-sm",
            ),
            rx.el.div(
                split_text(
                    "Creative Developer",
                    split_by="chars",
                    animation_type="blur_in",
                    delay_base=40,
                    duration="0.8s",
                    class_name="text-4xl md:text-6xl lg:text-7xl font-bold tracking-tight text-white mb-4 justify-center",
                ),
                split_text(
                    "& UI/UX Designer",
                    split_by="chars",
                    animation_type="blur_in",
                    delay_base=40,
                    start_delay=300,
                    duration="0.8s",
                    class_name="text-4xl md:text-6xl lg:text-7xl font-bold tracking-tight text-gray-400 mb-8 justify-center",
                ),
            ),
            rx.el.p(
                "I build exceptional digital experiences that blend aesthetic design with robust engineering.",
                class_name="text-lg md:text-xl text-gray-400 max-w-2xl mx-auto leading-relaxed mb-12 opacity-0 animate-fade-up",
                style={"animation_delay": "1000ms", "animation_fill_mode": "forwards"},
            ),
            rx.el.div(
                rx.el.a(
                    rx.el.button(
                        "View Projects",
                        class_name="px-8 py-3 bg-blue-600 hover:bg-blue-500 text-white rounded-full font-medium transition-all duration-200 hover:scale-105 shadow-lg shadow-blue-500/25",
                    ),
                    href="#projects",
                ),
                rx.el.a(
                    rx.el.button(
                        "Contact Me",
                        class_name="px-8 py-3 bg-slate-800 hover:bg-slate-700 text-white border border-slate-700 rounded-full font-medium transition-all duration-200 hover:scale-105",
                    ),
                    href="#contact",
                ),
                class_name="flex flex-col sm:flex-row gap-4 justify-center opacity-0 animate-fade-up",
                style={"animation_delay": "1200ms", "animation_fill_mode": "forwards"},
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-32 flex flex-col items-center text-center min-h-[90vh] justify-center relative z-10",
        ),
        rx.el.div(
            class_name="absolute top-0 left-0 w-full h-full overflow-hidden -z-10 pointer-events-none"
        ),
        rx.el.div(
            class_name="absolute top-[-10%] left-[-10%] w-[40%] h-[40%] rounded-full bg-blue-600/10 blur-[120px]"
        ),
        rx.el.div(
            class_name="absolute bottom-[-10%] right-[-10%] w-[40%] h-[40%] rounded-full bg-violet-600/10 blur-[120px]"
        ),
        class_name="relative w-full overflow-hidden",
        id="home",
    )