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

Nothing is saved until the visitor chooses "Copy link". That saves a shared copy of the generated site to a `portfolios` collection that anyone who can open the page can read (shared links need this). The shared copy leaves out the visitor's email, contact link, raw pitch and reference notes, so shared previews show no contact buttons. It does include the name, role, look settings and the generated site copy, and the collection can be listed. Do not put anything in those fields you would not publish. "Take it live" exports the full site, with contact details, from the visitor's own browser only.

## Reel

`reel/` holds the scripts used to cut the launch reel. See `reel/README.md`.
