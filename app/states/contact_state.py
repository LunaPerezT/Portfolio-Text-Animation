import reflex as rx
import asyncio


class ContactState(rx.State):
    loading: bool = False

    @rx.event
    async def handle_submit(self, form_data: dict):
        """Handle the contact form submission."""
        name = form_data.get("name", "")
        email = form_data.get("email", "")
        message = form_data.get("message", "")
        if not name or not email or (not message):
            yield rx.toast(
                "Please fill in all fields.", duration=3000, close_button=True
            )
            return
        self.loading = True
        yield
        await asyncio.sleep(1)
        self.loading = False
        yield rx.toast(
            f"Thanks {name}! I'll get back to you soon.",
            duration=5000,
            close_button=True,
        )
        return