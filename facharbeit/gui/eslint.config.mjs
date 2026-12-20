// Only one rule on purpose: names that are used but never defined or imported (a missing import
// crashes at click time, not at load time). Run from this folder: see the "Undefined names" CI step.
const browser = ["window", "document", "navigator", "location", "history", "localStorage", "sessionStorage", "fetch",
  "console", "setTimeout", "clearTimeout", "setInterval", "clearInterval", "requestAnimationFrame", "cancelAnimationFrame",
  "queueMicrotask", "structuredClone", "URL", "URLSearchParams", "Blob", "File", "FileReader", "FormData", "Headers",
  "Request", "Response", "AbortController", "AbortSignal", "TextEncoder", "TextDecoder", "crypto", "performance", "atob", "btoa",
  "alert", "confirm", "prompt", "getComputedStyle", "matchMedia", "indexedDB", "caches", "Worker", "MessageChannel",
  "Event", "CustomEvent", "KeyboardEvent", "MouseEvent", "DragEvent", "ClipboardEvent", "DOMParser", "XMLSerializer",
  "MutationObserver", "ResizeObserver", "IntersectionObserver", "HTMLElement", "Element", "Node", "Image", "Audio",
  "CompressionStream", "DecompressionStream", "ReadableStream", "WritableStream", "Intl", "WebAssembly", "DOMException",
  "self", "importScripts", "postMessage", "onmessage", "globalThis", "navigator", "customElements", "CSS", "Selection",
  "Range", "Notification", "BroadcastChannel", "SharedArrayBuffer", "Atomics", "WebSocket", "EventSource", "Option"];

export default [
  { ignores: ["**/vendor/**", "**/build/**", "**/node_modules/**"] },
  {
    files: ["**/*.js", "**/*.mjs"],
    languageOptions: { ecmaVersion: "latest", sourceType: "module", globals: Object.fromEntries(browser.map(n => [n, "readonly"])) },
    linterOptions: { reportUnusedDisableDirectives: "off" },
    rules: { "no-undef": "error" },
  },
];
