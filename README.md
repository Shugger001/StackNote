# StackNote

StackNote is a small notes app that demonstrates the undo and redo feature used in real editors. Each add or remove action is recorded in an undo stack; reversing it moves the action to a redo stack.

## Open the visual app

Open index.html in a browser. The app saves the note and history in that browser's local storage.

## Run the command-line version

Requires Python 3.10 or later, with no third-party packages: run python3 main.py from this folder.

## Try the stack behavior

1. Add a line. It appears at the top of the Undo stack.
2. Press Undo. The line disappears, and its edit moves to the Redo stack.
3. Press Redo. The line returns, and the edit moves back to the Undo stack.
4. Add a new line after undoing. The redo stack clears because that old redo path no longer matches the note.

The visual app also supports editing an existing line, removing the last line, keyboard shortcuts, a bounded history of 50 edits, and local saving. Line edits are stored with their old and new text, so undo restores the old wording and redo reapplies the new wording.

## Why stacks fit this project

- A stack follows LIFO: last in, first out.
- The newest edit sits at the top, so undo reverses the most recent change first.
- Undo and redo use push and pop operations on JavaScript arrays.
- Adding/removing a line and pushing/popping an edit are O(1) operations, excluding the bounded history trimming step. Replacing a line by index is O(1).
- Rendering the note takes O(n) time for n lines.

## Scope

This educational MVP supports adding lines, editing any line, and removing the last line. A production editor could extend action records to support editing at any cursor position, grouping typing into one edit, and saving multiple notes.
