# Native screenshot atlas

All captures are real Linux native windows rendered by the Blood application. They use deterministic synthetic fixtures and isolated preference/state files. No real mailbox content, credentials, or personal data appears.

Capture command:

```sh
./scripts/capture_accessibility_atlas.sh ./bloodmail assets
```

## Theme parity

| Light standard | Dark standard |
|---|---|
| ![Light standard theme](../assets/linux-atlas-light-standard.png) | ![Dark standard theme](../assets/linux-atlas-dark-standard.png) |

## High contrast

| Light high contrast | Dark high contrast |
|---|---|
| ![Light high contrast](../assets/linux-atlas-light-contrast.png) | ![Dark high contrast](../assets/linux-atlas-dark-contrast.png) |

## Density and text zoom

| Light compact density, 130% zoom | Dark roomy density, high contrast, 130% zoom |
|---|---|
| ![Light compact zoom](../assets/linux-atlas-light-zoom-compact.png) | ![Dark roomy zoom and contrast](../assets/linux-atlas-dark-zoom-roomy.png) |

## Scope and limitations

- Text zoom scales list/reader typography, row padding, date headers, and row metrics. It is not yet a universal chrome/UI-control scale.
- System theme remains a documented Dark fallback because Blood 0.0.26 exposes no OS theme query.
- Captures are Linux/VNC evidence only; they do not claim macOS or Windows runtime validation.
