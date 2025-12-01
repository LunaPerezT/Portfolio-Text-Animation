import reflex as rx
from .split_text import split_text


def about_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    split_text(
                        "About Me",
                        split_by="words",
                        animation_type="slide_right",
                        class_name="text-3xl md:text-4xl font-bold text-white mb-6 justify-start",
                        delay_base=60,
                    ),
                    rx.el.p(
                        "I am a passionate developer with a keen eye for design and a drive for creating seamless user experiences. With a background in both engineering and arts, I bridge the gap between technical feasibility and visual excellence.",
                        class_name="text-gray-400 text-lg leading-relaxed mb-6",
                    ),
                    rx.el.p(
                        "When I'm not coding, you can find me exploring new hiking trails, experimenting with photography, or contributing to open-source projects. I believe in continuous learning and staying curious about the ever-evolving tech landscape.",
                        class_name="text-gray-400 text-lg leading-relaxed mb-8",
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.el.span(
                                "2+",
                                class_name="text-3xl font-bold text-blue-500 block",
                            ),
                            rx.el.span(
                                "Years Experience",
                                class_name="text-sm text-gray-500 uppercase tracking-wider",
                            ),
                            class_name="border-l-2 border-slate-800 pl-4",
                        ),
                        rx.el.div(
                            rx.el.span(
                                "10+",
                                class_name="text-3xl font-bold text-violet-500 block",
                            ),
                            rx.el.span(
                                "Projects Completed",
                                class_name="text-sm text-gray-500 uppercase tracking-wider",
                            ),
                            class_name="border-l-2 border-slate-800 pl-4",
                        ),
                        class_name="flex gap-8",
                    ),
                    class_name="col-span-1 md:col-span-3 md:pr-12",
                ),
                rx.el.div(
                    rx.image(
                        src="/placeholder.svg",
                        alt="Profile Picture",
                        class_name="w-full h-full object-cover opacity-80 hover:opacity-100 transition-opacity duration-500 hover:scale-105 transform transition-transform",
                    ),
                    class_name="col-span-1 md:col-span-2 relative aspect-[3/4] md:aspect-auto bg-slate-800 rounded-2xl overflow-hidden border border-slate-700/50 shadow-2xl",
                ),
                class_name="grid grid-cols-1 md:grid-cols-5 gap-12 items-center",
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-24",
        ),
        id="about",
        class_name="bg-slate-950 w-full border-t border-slate-900/50",
    )