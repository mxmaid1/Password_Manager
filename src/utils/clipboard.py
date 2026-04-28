import threading
import pyperclip


def copy_to_clipboard(value: str) -> None:
    pyperclip.copy(value)


def clear_clipboard_after(delay_seconds: int) -> None:
    def clear_clipboard() -> None:
        pyperclip.copy("")

    timer = threading.Timer(delay_seconds, clear_clipboard)
    timer.daemon = True
    timer.start()
