import reflex as rx
from app.states.contact_state import ContactState
from .split_text import split_text


def contact_input(name: str, placeholder: str, type: str = "text") -> rx.Component:
    return rx.el.div(
        rx.el.label(
            name.capitalize(),
            html_for=name,
            class_name="block text-sm font-medium text-gray-400 mb-2",
        ),
        rx.el.input(
            name=name,
            id=name,
            type=type,
            placeholder=placeholder,
            class_name="w-full px-4 py-3 bg-slate-900 border border-slate-800 rounded-lg text-white placeholder-gray-500 focus:outline-none focus:ring-2 focus:ring-blue-500/50 focus:border-blue-500 transition-all duration-200",
        ),
        class_name="mb-6",
    )


def contact_textarea(name: str, placeholder: str) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            name.capitalize(),
            html_for=name,
            class_name="block text-sm font-medium text-gray-400 mb-2",
        ),
        rx.el.textarea(
            name=name,
            id=name,
            placeholder=placeholder,
            rows=5,
            class_name="w-full px-4 py-3 bg-slate-900 border border-slate-800 rounded-lg text-white placeholder-gray-500 focus:outline-none focus:ring-2 focus:ring-blue-500/50 focus:border-blue-500 transition-all duration-200 resize-none",
        ),
        class_name="mb-8",
    )


def social_link(icon: str, href: str) -> rx.Component:
    return rx.el.a(
        rx.icon(icon, class_name="w-6 h-6"),
        href=href,
        target="_blank",
        rel="noopener noreferrer",
        class_name="p-3 bg-slate-900 rounded-full text-gray-400 hover:text-white hover:bg-blue-600 transition-all duration-300 border border-slate-800 hover:border-blue-500 hover:-translate-y-1",
    )


def contact_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                split_text(
                    "Get In Touch",
                    split_by="chars",
                    animation_type="blur_in",
                    class_name="text-3xl md:text-4xl font-bold text-white text-center mb-4 justify-center",
                    delay_base=40,
                ),
                rx.el.p(
                    "Have a project in mind or just want to say hi? Feel free to send me a message.",
                    class_name="text-gray-400 text-center max-w-2xl mx-auto mb-16",
                ),
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.h3(
                        "Contact Information",
                        class_name="text-2xl font-bold text-white mb-6",
                    ),
                    rx.el.p(
                        "I'm currently available for freelance work and open to full-time opportunities. If you have a project that needs some creative touch, I'd love to hear about it.",
                        class_name="text-gray-400 leading-relaxed mb-8",
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.icon("mail", class_name="w-5 h-5 text-blue-500 mt-1"),
                            rx.el.div(
                                rx.el.span(
                                    "Email Me",
                                    class_name="block text-sm font-medium text-gray-500",
                                ),
                                rx.el.a(
                                    "hello@example.com",
                                    href="mailto:hello@example.com",
                                    class_name="text-white hover:text-blue-400 transition-colors",
                                ),
                            ),
                            class_name="flex gap-4 mb-6",
                        ),
                        rx.el.div(
                            rx.icon("map-pin", class_name="w-5 h-5 text-blue-500 mt-1"),
                            rx.el.div(
                                rx.el.span(
                                    "Location",
                                    class_name="block text-sm font-medium text-gray-500",
                                ),
                                rx.el.span(
                                    "San Francisco, CA", class_name="text-white"
                                ),
                            ),
                            class_name="flex gap-4",
                        ),
                        class_name="mb-12",
                    ),
                    rx.el.div(
                        social_link("github", "https://github.com"),
                        social_link("linkedin", "https://linkedin.com"),
                        social_link("twitter", "https://twitter.com"),
                        class_name="flex gap-4",
                    ),
                    class_name="col-span-1 lg:col-span-2",
                ),
                rx.el.div(
                    rx.el.form(
                        contact_input("name", "Your name"),
                        contact_input("email", "your@email.com", "email"),
                        contact_textarea("message", "Tell me about your project..."),
                        rx.el.button(
                            rx.cond(
                                ContactState.loading,
                                rx.el.span("Sending...", class_name="animate-pulse"),
                                "Send Message",
                            ),
                            type="submit",
                            disabled=ContactState.loading,
                            class_name="w-full py-4 bg-blue-600 hover:bg-blue-500 text-white font-bold rounded-xl transition-all duration-200 shadow-lg shadow-blue-500/25 disabled:opacity-50 disabled:cursor-not-allowed",
                        ),
                        on_submit=ContactState.handle_submit,
                    ),
                    class_name="col-span-1 lg:col-span-3 bg-slate-900/50 p-8 rounded-2xl border border-slate-800",
                ),
                class_name="grid grid-cols-1 lg:grid-cols-5 gap-12",
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-24",
        ),
        id="contact",
        class_name="bg-slate-950 w-full border-t border-slate-900/50",
    )