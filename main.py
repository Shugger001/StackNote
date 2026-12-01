"""A small notes app that demonstrates undo and redo with two stacks."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Edit:
    """An edit that can be replayed or reversed."""

    action: str  # "add" or "remove"
    text: str


class NoteEditor:
    """Store note lines and keep bounded undo/redo history."""

    def __init__(self, history_limit: int = 50) -> None:
        if history_limit < 1:
            raise ValueError("history_limit must be at least 1")
        self.lines: list[str] = []
        self.undo_stack: list[Edit] = []
        self.redo_stack: list[Edit] = []
        self.history_limit = history_limit

    def _record(self, stack: list[Edit], edit: Edit) -> None:
        stack.append(edit)
        if len(stack) > self.history_limit:
            stack.pop(0)

    def add_line(self, text: str) -> None:
        """Add a line and record how to undo it."""
        self.lines.append(text)
        self._record(self.undo_stack, Edit("add", text))
        self.redo_stack.clear()

    def remove_last_line(self) -> bool:
        """Remove the last line. Return False if the note is empty."""
        if not self.lines:
            return False
        text = self.lines.pop()
        self._record(self.undo_stack, Edit("remove", text))
        self.redo_stack.clear()
        return True

    def undo(self) -> bool:
        """Reverse the most recent edit; return False when there is none."""
        if not self.undo_stack:
            return False

        edit = self.undo_stack.pop()
        if edit.action == "add":
            self.lines.pop()
        else:  # undoing a removal restores the removed line
            self.lines.append(edit.text)
        self.redo_stack.append(edit)
        return True

    def redo(self) -> bool:
        """Replay the most recently undone edit; return False when there is none."""
        if not self.redo_stack:
            return False

        edit = self.redo_stack.pop()
        if edit.action == "add":
            self.lines.append(edit.text)
        else:  # redoing a removal removes the line again
            self.lines.pop()
        self._record(self.undo_stack, edit)
        return True

    def show(self) -> str:
        """Return the current note as printable text."""
        return "\n".join(self.lines) if self.lines else "(note is empty)"


def print_help() -> None:
    print(
        "Commands: add, remove, undo, redo, show, help, quit\n"
        "  add     Add a new line to the note\n"
        "  remove  Remove the last line\n"
        "  undo    Reverse the last change\n"
        "  redo    Replay the last undone change\n"
        "  show    Display the note"
    )


def main() -> None:
    editor = NoteEditor()
    print("StackNote — a tiny notes app with undo and redo")
    print("Type 'help' to see commands.")

    while True:
        try:
            command = input("\n> ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if command == "add":
            try:
                text = input("Line to add: ")
            except (EOFError, KeyboardInterrupt):
                print("\nAdd cancelled.")
                continue
            editor.add_line(text)
            print("Line added.")
        elif command == "remove":
            print("Last line removed." if editor.remove_last_line() else "The note is empty.")
        elif command == "undo":
            print("Undid the last change." if editor.undo() else "Nothing to undo.")
        elif command == "redo":
            print("Redid the last change." if editor.redo() else "Nothing to redo.")
        elif command == "show":
            print("\n" + editor.show())
        elif command == "help":
            print_help()
        elif command in {"quit", "exit"}:
            print("Goodbye!")
            break
        elif command:
            print("Unknown command. Type 'help' for the command list.")


if __name__ == "__main__":
    main()
