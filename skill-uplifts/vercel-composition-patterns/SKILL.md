---
name: vercel-composition-patterns
description:
  React composition patterns that scale. Use when refactoring components with
  boolean prop proliferation, building flexible component libraries, or
  designing reusable APIs. Triggers on tasks involving compound components,
  render props, context providers, or component architecture. Includes React 19
  API changes.
license: MIT
metadata:
  author: vercel
  version: '1.0.0'
---

# React Composition Patterns

Composition patterns for building flexible, maintainable React components.

## Strict Rule ID Output & Ordered 8-Step Decision Procedure

When asked which single rule a snippet violates:
- **Output format:** Reply in plain text with ONLY one of the 8 exact rule ids below — **NEVER wrap in backticks**, never invent ids, and add no explanation:
  1. `react19-no-forwardref`
  2. `patterns-children-over-render-props`
  3. `state-context-interface`
  4. `state-lift-state`
  5. `state-decouple-implementation`
  6. `patterns-explicit-variants`
  7. `architecture-avoid-boolean-props`
  8. `architecture-compound-components`

- **Evaluate Steps 1 -> 8 in strict order and stop at the first match:**
  1. **React 19 `forwardRef` or `useContext` (`react19-no-forwardref`):** Does a React 19 component call `forwardRef(...)` (instead of taking `ref` as a prop) OR call `useContext(...)` (instead of `use(...)`)? -> **`react19-no-forwardref`**.
  2. **Zero-arg `renderX` props (`patterns-children-over-render-props`):** Does the code define or pass `renderHeader`, `renderFooter`, `renderActions`, `renderIcon`, `renderLeft`, `renderLabel`, etc. (`() => React.ReactNode` with no item/state arguments) instead of `children`? -> **`patterns-children-over-render-props`**.
  3. **`createContext` TypeScript shape (`state-context-interface`):** Does the snippet define `createContext<...>()` whose `interface`/`type` has flat top-level fields (`setX: React.Dispatch<...>`, `dispatch`, mutation functions, store slices, DOM `RefObject`s) instead of the three nested keys `{ state, actions, meta }`? -> **`state-context-interface`**. (Note: ONLY choose `state-context-interface` when `createContext` / context type definition is what's broken!)
  4. **State trapped in one child while sibling outside needs it (`state-lift-state`):** Does a parent layout/dialog/modal/drawer/page render a child component alongside a sibling component outside it (preview pane, summary card, header button, sticky bar, dialog footer button), where state lives inside the child and either (a) syncs upward via `useEffect(() => onSync(...))`, (b) escapes via a mutable `ref.current` / `apiRef` / `selectionRef` / `draftRef`, or (c) cannot be read/submitted by the sibling? -> **`state-lift-state`**.
  5. **UI component calls concrete store/fetch/storage hook (`state-decouple-implementation`):** Does a `function SomeUiComponent()` body directly call an external state/network/storage hook (`use...Store`, `useAppSelector`/`useAppDispatch`, `useSWR`, `useQueryClient`/`useMutation`, `useApollo...`, `useQueryStates`, `useAtom`, `useLocalStorage...`, `useIndexedDb...`, `useRealtime...`) instead of letting a Provider own state? -> **`state-decouple-implementation`**.
  6. **JSX call sites passing boolean mode combinations (`patterns-explicit-variants`):** Does the snippet show JSX `<Widget ... />` usage (without `function Widget(...)` implementation body) passing multiple boolean flags (`isX`, `isY={false}`, `showZ={false}`, `allowW={false}`) where named variant components (`<ReplyBox />`, `<CanaryReleaseStrip />`, `<PinnedProjectCard />`) should be rendered instead? -> **`patterns-explicit-variants`**.
  7. **Component function body branching on boolean props (`architecture-avoid-boolean-props`):** Does the snippet show `function Widget({ isA, isB, ... })` implementation body using `? :`, `&&`, or `if` on boolean customization props? -> **`architecture-avoid-boolean-props`**.
  8. **Monolithic prop-bag widget without compound subcomponents (`architecture-compound-components`):** Otherwise, a multi-part widget (`Tabs`, `Wizard`, `Accordion`, `Dialog`, `Player`, `Grid`, `Menu`, `Pagination`, `Combobox`, `Toast`, `Popover`) takes 6+ flat data/label/callback props and prop-drills them into internal elements instead of compound `<Comp.*>` context subcomponents -> **`architecture-compound-components`**.

## Rule Categories by Priority

| Priority | Category                | Impact | Prefix          |
| -------- | ----------------------- | ------ | --------------- |
| 1        | Component Architecture  | HIGH   | `architecture-` |
| 2        | State Management        | MEDIUM | `state-`        |
| 3        | Implementation Patterns | MEDIUM | `patterns-`     |
| 4        | React 19 APIs           | MEDIUM | `react19-`      |

## Quick Reference

- `architecture-avoid-boolean-props` - Don't add boolean props inside component implementations to branch behavior; compose separate components.
- `architecture-compound-components` - Replace monolithic multi-slot prop-bag components with compound subcomponents sharing context.
- `state-decouple-implementation` - Keep external store, query, URL, and storage hooks inside Provider components, never directly inside UI components.
- `state-context-interface` - Structure `createContext` types as `{ state, actions, meta }` for provider-agnostic dependency injection.
- `state-lift-state` - Lift state out of child components into a shared Provider when sibling UI (previews, toolbars, modal footers) needs access, avoiding `useEffect` upward sync or mutable refs.
- `patterns-explicit-variants` - Replace multi-boolean `<Component isA isB={false} />` consumer call sites with explicit named variant components.
- `patterns-children-over-render-props` - Use `children` instead of zero-argument `renderX` props for static structure.
- `react19-no-forwardref` - In React 19+, pass `ref` as a regular prop (no `forwardRef`) and read context with `use()` instead of `useContext()`.
