# Elementor Lessons Learned [2026-06-04]

- `_elementor_data` and rendered HTML are separate caches. REST API meta changes don't regenerate output — must open editor and save.
- Editor loads its own data copy on open — REST changes while closed get overwritten. Inject via `widget.setSetting()` while editor is open.
- **NEVER open Elementor editor while Sandy is editing.** Coordinate first. Revisions store rendered HTML only, not `_elementor_data`.
- CDN caching: see TOOLS.md WordPress (samueli) section.
