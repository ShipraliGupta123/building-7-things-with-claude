# Portfolio site from a chat

An interactive interview that builds a personal portfolio website. Instead of a form, you complete a sentence, pick objects from a desk, tune faders, choose a kind of weather, speak a 30 second pitch and hang three works on a wall. The builder then generates your portfolio site.

Built with Claude as Day 1 of the reel series "Building 7 cool things using Claude".

## Files

- `index.html`: the builder, a single self-contained page
- `samples/meera.html`: sample generated portfolio (Meera)
- `samples/kabir.html`: sample generated portfolio (Kabir)

## Run locally

Open `index.html` in a browser. No build step.

## Live version

The builder is published as a Claude artifact: https://claude.ai/artifact/DHHqHMXHxApPuiTGM1WnaG. Viewers need a free Claude account.

## Data and privacy

The finished portfolio is kept in the visitor's own browser (localStorage) so a refresh brings it back; that draft includes the email and contact link and never leaves the browser. Nothing goes to a server unless the visitor clicks "Copy share link". Then an encrypted copy of the generated site (AES-GCM, key derived from a random 10-character code that lives only in the link) is stored in the `portfolios` collection, so the stored data is unreadable without the link. The copy leaves out email, contact link, raw pitch and reference notes. "Stop sharing" deletes it. Opening a share needs a free Claude sign-in. "Take it live" exports the full site, with contact details, from the visitor's own browser only.

## Reel

`reel/` holds the scripts used to cut the launch reel. See `reel/README.md`.
