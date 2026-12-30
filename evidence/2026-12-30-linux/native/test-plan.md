# Targeted native regression plan — December 30 hardening

1. Verify exact commit/binary hash and launch a 1000-thread synthetic fixture with isolated prefs/state.
2. Exercise continuous wheel scrolling, row sequence, click selection stability, and keyboard scroll-into-view.
3. Deep-scroll to a known anchor, filter with a query that keeps the anchor but removes rows above it, verify the anchor remains visible/anchored, then clear search.
4. Exercise Settings high contrast, zoom 115/130, density, light/dark themes, restart persistence, and inspect variable-height/wrapped rows.
5. Exercise safe/default MIME import, malformed plain-text MIME blocking, custom advanced MIME attachment decoding/name normalization/HTML fallback sanitization, and custom malformed-attachment blocking.
6. Exercise invalid-send validation and lifecycle-state preservation, valid fixture send completion/idempotent visible outbox count.
7. Exercise draft recovery after abrupt kill and backup recovery after primary corruption.
8. Exercise 50000-thread continuous scrolling and keyboard navigation.
9. Document IME/Unicode and exact input-to-paint measurement feasibility honestly without unsupported claims.
