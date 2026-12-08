---
description: Start or find the SlopLang playground
---

Requested port: $ARGUMENTS

Use port 8080 if no port was supplied. Otherwise, validate that the argument is
a single valid TCP port number before using it.

Current TCP listeners:

!`lsof -nP -iTCP -sTCP:LISTEN`

Check whether a Sloperator playground server is already running, including by
inspecting the relevant process command lines. If one is already running, report
its address instead of starting another. If the requested port is occupied by
another process, report the conflict without stopping it. If the listener
information is unavailable, check the current state before proceeding.

Otherwise, start `uv run playground/server.py <port>` in the background, replacing
`<port>` with the validated port. Confirm it started and report its URL or any
startup error.
