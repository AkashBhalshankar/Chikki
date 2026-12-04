# SecretSantaFest: Secret Santa generator and team event tools

## What SecretSantaFest is
SecretSantaFest is a free website and Chrome extension that Akash built for Indian offices. A host uploads a team list, gets a private reveal link for every person, and sends the links by email or WhatsApp. Everything runs in the browser, so the list is never uploaded to a server.

- Website: https://secretsantafest.akashavinash364.workers.dev
- Chrome extension: https://chromewebstore.google.com/detail/nekcegangeodkbbhopfpemefnhhoamdc
- Source: https://github.com/AkashBhalshankar/secretsantafest

## Secret Santa
- Import: Excel, CSV, Word, PDF or TXT files, a photo of a list (read in the browser with OCR), or pasted names. Templates are available to download.
- Columns: Name, Email, Team, Location, WhatsApp number and Wishlist. Headers are matched loosely, so "Mobile" or "Phone" also work.
- Rules: nobody draws themselves, an optional "different teams only" mode, and a budget, reveal date and short note for the event.
- Fair draw: each result shows a fairness code, so the organiser can prove the draw was not edited.
- Private reveal links: each person gets one link that shows only their own giftee. The data is encrypted with AES-GCM inside the link, so no server holds the pairs.
- Reveal card: a gift box and Santa, falling snow and a suspense moment. It shows the giftee, budget, reveal date, the organiser's note and the giftee's wishlist, plus offline gift ideas based on interests and budget.
- Nine languages: English, Hindi, Telugu, Tamil, Kannada, Marathi, Bengali, Malayalam and Gujarati.
- Sending: a guided one-by-one email sender that opens the mail app with a ready message, WhatsApp links, copy-all, and a mail-merge CSV.
- Print: chits, name badges, tent cards and certificates.
- Festive looks that change with the season (Christmas, Diwali, Holi and others), with a switch for a plain look.

## Event tools
There are 16 tools: random order, random numbers, group splitter, pairing, role assignment, raffle (with a big-screen mode), rotation planner, white elephant, decision wheel, seating planner, duty roster, captain picker, interview or exam slots, mock interview rounds, volunteer tasks and icebreakers. Results export to CSV and print as PDF, and some export a calendar file.

## Chrome extension
- A home screen with a button to start a Secret Santa and a grid of all 16 tools.
- A quick draw inside the popup.
- A right-click "Add to Santa draw" for selected names on any page.
- Optional reminders with a toolbar countdown.
- It makes no network requests of its own.

## Privacy
- No login and no accounts.
- The list is read in the browser and never uploaded.
- The only server feature is the feedback form, which sends just the text the user types. The list and links are never sent.
