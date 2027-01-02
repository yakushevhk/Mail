# Superseded invalid XSendEvent soak attempt

The first 60-minute soak attempt was stopped after about 20 minutes when physical validation showed that `xdotool key --window` did not drive the BloodMail UI in this X11 environment. Those events behaved as window-directed synthetic input rather than focused XTest input. Before correction, `Escape`/`Down` sent with `--window` produced no visible list/reader transition; activating the same window and sending real focused XTest input immediately changed the UI from empty reader state to the visible inbox list (see `../../platform/xtest-activation-visible-change.png`).

The partial CSV and logs are retained only for audit continuity. They are not valid active-input soak evidence and are not used in final verdicts. The final soak uses focused XTest input with explicit window activation.
