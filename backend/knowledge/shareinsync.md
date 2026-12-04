# ShareInSync: private peer-to-peer file sharing and live code rooms

## What ShareInSync is
ShareInSync is a free progressive web app that Akash built. It connects two devices with a quick QR scan and sends files directly between them over an encrypted WebRTC connection. It also offers account-free live code rooms. Live app: https://shareinsync.akashbhalshankar.com. Source: https://github.com/AkashBhalshankar/ShareInSync

No installation is needed. Both people open the site, scan once, check that the safety code matches, and start sharing.

## How file sharing works
- The sender creates a session. Cloudflare stores the temporary WebRTC offer.
- The receiver scans a short QR code and posts the WebRTC answer.
- Both devices compare a verification code.
- The files then move directly between the two devices over an encrypted WebRTC data channel (DTLS).
- Cloudflare is used only to exchange the temporary connection details. File bytes are never uploaded to or stored by the server.
- If the signaling service is unavailable, it falls back to a larger compressed QR and copy-and-paste pairing.

## Features
- Fast QR pairing, with short-lived Cloudflare signaling sessions.
- Both sides can send files after pairing.
- One-click reconnect after a verified pairing, for short interruptions such as a locked phone screen.
- Friendly device labels such as iPhone, Android phone, Windows PC and Mac.
- Single files, many files, folders (sent as one ZIP), drag and drop, and pasted images.
- A transfer queue with pause, resume, cancel, progress, speed, ETA and bandwidth limits.
- Optional receive-folder choice and bounded auto-accept rules.
- Dark theme, responsive mobile layout, installable PWA, and interface labels in English, Hindi and Spanish.

## Live code rooms
Anyone can create a temporary code room with no account and share a six-character room ID or an invite link. Collaborators edit together in real time, with syntax highlighting and line numbers. The room text is kept in a Cloudflare Durable Object, and rooms expire after 24 hours of inactivity.

## Privacy
- File bytes go only between the two paired browsers and are not stored by ShareInSync.
- The WebRTC offer and answer stay in a Cloudflare Durable Object for about 10 minutes.
- Live code-room text is kept for 24 hours after the last activity.
- Theme and reconnect records stay in the user's own browser.
- Users compare a verification code before file and collaboration controls are trusted.

## Architecture
- Frontend: a static site published to GitHub Pages through a GitHub Actions workflow, on the custom domain shareinsync.akashbhalshankar.com.
- Backend: a Cloudflare Worker for signaling and code rooms, with a SQLite-backed Durable Object that holds the temporary session state.
- Stack: React, WebRTC, WebSockets, Cloudflare Workers and Durable Objects, SHA-256 integrity checks in the browser.

## Limits
- Direct WebRTC can fail on restrictive networks, VPNs or enterprise firewalls, because ShareInSync intentionally does not relay file traffic through a TURN server.
- Browsers without File System Access hold incoming data in memory and limit one transfer to 256 MiB.
- Safari on iPhone can suspend the connection when the screen locks.
