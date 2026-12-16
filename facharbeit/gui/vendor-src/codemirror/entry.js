// What the editor uses from CodeMirror 6. Everything else is tree-shaken away.
export { EditorState, StateEffect, StateField } from "@codemirror/state";
export { EditorView, keymap, lineNumbers, highlightActiveLine, highlightActiveLineGutter, drawSelection, placeholder } from "@codemirror/view";
export { defaultKeymap, history, historyKeymap, indentWithTab } from "@codemirror/commands";
export { searchKeymap, highlightSelectionMatches } from "@codemirror/search";
export { markdown } from "@codemirror/lang-markdown";
export { syntaxHighlighting, defaultHighlightStyle, HighlightStyle } from "@codemirror/language";
export { linter, lintGutter, setDiagnostics, forceLinting } from "@codemirror/lint";
export { tags } from "@lezer/highlight";
