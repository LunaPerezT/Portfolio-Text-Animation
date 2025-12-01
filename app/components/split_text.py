import reflex as rx
from typing import Literal


def split_text(
    text: str,
    split_by: Literal["chars", "words"] = "chars",
    animation_type: Literal["fade_up", "blur_in", "pop_in", "slide_right"] = "fade_up",
    delay_base: int = 30,
    duration: str = "0.6s",
    class_name: str = "",
    start_delay: int = 0,
) -> rx.Component:
    """
    Enhanced component that splits text into characters or words and animates them.
    Mimics the React Bits SplitText component functionality.

    Args:
        text: The text to split and animate.
        split_by: Whether to split by "chars" or "words".
        animation_type: The type of animation to apply.
        delay_base: The delay in ms between each item animation.
        duration: The duration of the animation for each item.
        class_name: Additional classes for the container.
        start_delay: Initial delay before animation starts.
    """
    elements = []
    css_animation_type = animation_type.replace("_", "-")
    if split_by == "words":
        words = text.split(" ")
        for i, word in enumerate(words):
            style = {
                "animation_delay": f"{start_delay + i * delay_base}ms",
                "animation_duration": duration,
                "animation_fill_mode": "forwards",
            }
            elements.append(
                rx.el.span(
                    word,
                    class_name=f"inline-block opacity-0 animate-{css_animation_type}",
                    style=style,
                )
            )
            if i < len(words) - 1:
                elements.append(rx.el.span("\xa0"))
    else:
        chars = list(text)
        for i, char in enumerate(chars):
            content = "\xa0" if char == " " else char
            style = {
                "animation_delay": f"{start_delay + i * delay_base}ms",
                "animation_duration": duration,
                "animation_fill_mode": "forwards",
            }
            elements.append(
                rx.el.span(
                    content,
                    class_name=f"inline-block opacity-0 animate-{css_animation_type}",
                    style=style,
                )
            )
    return rx.el.div(
        *elements, class_name=f"flex flex-wrap {class_name}", aria_label=text
    )