# Changelog

## 0.6.x

### Changes

- Flow markers are now phrasing elements. `$newpar`, `$newpage`, `$glue`,
  `$vfill`, `$vspace`, `$hspace` and `$Align` emit a `<span>` with
  `display: block` (rule in `static/css/components/flow.css`) instead of a
  `<div>`. A marker used inside inline content (a hint, a note, a list item
  body, …) no longer produces invalid HTML (a block element nested in a
  span), which made static consumers re-parse documents differently from the
  live DOM. Layout and pagination are unchanged: the engine detects the
  markers by computed display / inline style, not by tag. `$hline` (`<hr>`)
  and `$newline` (`<br>`) were already phrasing. `pages--flow--newpage` is a
  new class (previously the `$newpage` marker was an anonymous div).
