# Product reference map and BloodMail design direction

This is a reference-based product map, not a copy of Microsoft assets, Bloodmail assets, trademarks, icons, screenshots, source code, or proprietary layout artwork. The implementation uses original BloodMail glyphs, colors, spacing, typography, and synthetic content.

## Reference precedence

The independent public Bloodmail project is the primary product/visual behavior reference because it demonstrates a native Blood mail/calendar client shape. Its unclear-license boundary is strict: use high-level behavior and publicly documented product expectations only; never copy or derive source, graphics, mascot, icons, branding, exact artwork, text, or assets. Microsoft Outlook remains a secondary familiarity reference for navigation panes, reading hierarchy, dense mail workflows, command grouping, and responsive desktop mail conventions. BloodMail must improve usability and clarity through independent implementation rather than cloning either product.

## Bloodmail reference observations

Reviewed on 2027-01-02 from the legally public landing page and product image at <https://bloodmail.dipxsy.app/>. These observations are behavioral only; the repository declares no license, so this project does not reuse code, screenshots, glyphs, color values, mascot/brand assets, marketing copy, or proprietary artwork.

Observable product directions:

- Dense desktop three-region inbox: narrow account/module area, compact folder list, wide message list and reader emphasis.
- Workspace-like navigation is lightweight rather than ribbon-heavy.
- Rows emphasize sender/subject/time and compact metadata without large marketing cards.
- Product promises center on account separation, local search, remote-image control, native platforms, and multiple mailbox providers.
- The public visual direction is darker and more consumer-polished than enterprise Outlook, with restrained accent color and minimal chrome.

Independent improvements adopted or queued in BloodMail:

1. Explicit Mail/Calendar workspace switching in both desktop chrome and the phone navigation sheet, so workspace state is never hidden behind a keyboard-only shortcut.
2. Contextual command surfaces: mail bulk/archive actions do not appear in Calendar, and Calendar exposes its own Today, mode, and scoped search controls.
3. Truthful safety copy in the product surface: deterministic fixture, no CalDAV/live sync, demo-only send, and blocked remote content remain visible rather than implied.
4. Responsive behavior is tested as real running native windows at 320/480/768/1280/1920 in both themes rather than only a desktop screenshot.
5. Accessibility and keyboard state are first-class implementation requirements: visible focus, named controls, Enter/Space activation, and deterministic headless accessibility assertions.
6. Large corpus behavior is a product feature: unread badges and mailbox counts must be indexed/incremental rather than scanning hundreds of thousands of fixture rows per repaint.

Remaining gaps versus the public reference/product target are tracked in [`competitive-product-gap.md`](competitive-product-gap.md); unverified competitor claims are never copied into BloodMail as achievements.

## Outlook references reviewed

- Microsoft Support, [What is the Navigation Pane?](https://support.microsoft.com/en-us/outlook/what-is-the-navigation-pane): narrow left module rail; adjacent folder pane; folder selection activates the item list.
- Microsoft Support, [Getting started with the new Outlook for Windows](https://support.microsoft.com/en-us/outlook/getstarted/getting-started-with-the-new-outlook-for-windows): settings in upper-right, account management in folder list/settings, simplified modern ribbon, view controls, pinned mail, snooze, scheduled send, categories.
- Microsoft Support, [Welcome to your email](https://support.microsoft.com/en-us/outlook/training/welcome-to-your-email): folder pane, message list, reading pane, ribbon, resizable panes, zoom.
- Microsoft Support, [Change how the message list is displayed in Outlook](https://support.microsoft.com/en-us/outlook/mail/change-how-the-message-list-is-displayed-in-outlook): conversation grouping, reading-pane placement, single/multiple row message list, sender images/initials, checkboxes, preview text lines, sender-first vs subject-first ordering.
- Microsoft Support, [Feature comparison between new Outlook and classic Outlook](https://support.microsoft.com/en-us/outlook/getstarted/feature-comparison-between-new-outlook-and-classic-outlook): favorites, categories, collapsible conversation headers, search folders and account feature variance.
- Microsoft Learn, [Release notes for Outlook for Windows (new)](https://learn.microsoft.com/en-us/officeupdates/release-notes-outlook-new): scoped multi-mailbox search, highlighted search terms, optional classic-density styling, customizable ribbon, message-list preview lines, grouping actions.
- Microsoft, [Outlook for Windows product page](https://www.microsoft.com/en-us/microsoft-365/outlook/outlook-for-windows): multi-account coordination, undo send, follow-up reminders, roomy/cozy/compact views, themes/fonts.

## Product principles extracted

1. **Navigation is layered, not decorative:** a narrow module rail is separate from a readable folder/account pane. The active module gets a vertical selection indicator; folders carry right-aligned unread badges.
2. **Commands are contextual and grouped:** compose is primary; destructive and organizing commands are visually separated; reply/forward belongs close to the active message; overflow is explicit rather than hidden.
3. **Search is central and scoped:** the search field is wide and stable, states the current mailbox/account scope, exposes quick filters, and highlights matching terms in results.
4. **The message list is information-dense but calm:** sender/avatar, subject, preview, time, unread state, attachment/flag/priority metadata, selection checkbox, hover/focus/selected/read/unread states, and section dividers. No oversized empty space.
5. **The reader is a document hierarchy:** subject, sender identity, recipients/time, safety state, body, attachments, then older conversation cards. Actions are close to the message but do not dominate the content.
6. **Composition is a workspace:** wide screens can use a side dock; narrow screens need a full single-pane composer. Recipients, subject, body, attachments, validation, save/send, and discard semantics must remain visible.
7. **Responsive behavior changes navigation structure:** wide screens use rail + folders + list + reader. Narrow screens use one visible pane at a time with explicit Mail/back navigation and compact action bars; controls must not clip.
8. **Visual style is neutral professional chrome:** white or true-black base, neutral grays, one restrained blue accent, strong text contrast, compact radii, thin dividers, consistent type scale.

## Candidate directions considered

### A. Classic ribbon desktop

- Ribbon tabs and grouped command bands at the top.
- Strong familiarity for desktop Outlook users.
- Rejected: too much vertical chrome and complexity for this Blood UI; duplicates actions that belong in context; difficult at 320–560 px.

### B. Modern scoped command bar + rail (selected)

- Slim navigation rail, folder pane, one contextual command bar with integrated scoped search.
- Dense Outlook-like information architecture without copying Microsoft iconography.
- Works across 320–1920 px because the bar degrades into a compact top/bottom toolbar.
- Selected.

### C. Web-like minimal inbox

- Very sparse list, large cards, lots of whitespace, hidden actions.
- Rejected: visually polished in screenshots but weak for daily mail throughput and exactly the generic consumer-inbox shape the owner rejected.

## Chosen BloodMail design language

BloodMail uses direction B:

- **Navigation rail:** 48–56 px wide on desktop, original glyphs only, active Mail state, settings/account access, narrow-screen Mail menu.
- **Folder pane:** account scope card, unified/account entries, folder rows with right-aligned unread badges, deterministic offline status.
- **Command bar:** workspace tabs plus contextual actions. Mail exposes archive/read/trash/reply semantics and mail search; Calendar exposes Today, mode controls, and scoped calendar search. Compose remains in the sidebar/rail rather than duplicated in the titlebar. Compact widths move navigation into an explicit sheet and bottom contextual toolbar.
- **Message list:** flush rows with separators, 32 px avatars, sender-first hierarchy, subject/preview lines, right-aligned date, unread pill, attachment/flag/priority metadata, checkbox selection and visible search matches.
- **Reader:** compact action strip, restrained subject, sender identity row, plain-safe state line, readable body measure, attachment rows, collapsible conversation cards.
- **Composer:** right-side dock at desktop, true full-width single-pane workspace under 640 px, visible validation/save/send/discard semantics.
- **Theme:** neutral light uses white work surfaces and cool gray chrome; dark is true black with near-black work surfaces. Accent is a restrained blue. High-contrast mode increases border/text contrast rather than recoloring the app.

## Non-goals

- No Microsoft logo, brand assets, copied icons, copied screenshot artwork, Copilot/AI claims, or protected material.
- No real account/service/network integration until the transport security gate is satisfied.
- No generic bento dashboard, oversized marketing headers, decorative empty panels, or visual-only placeholder buttons.
