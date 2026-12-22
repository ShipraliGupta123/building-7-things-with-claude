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

## Data

The live builder saves each generated portfolio (name, pitch, email and links the visitor typed) to a `portfolios` collection. In the artifact's database rules that collection is readable by anyone who can open the page, because shared portfolio links need it. Do not enter anything you would not publish.

## Reel

`reel/` holds the scripts used to cut the launch reel. See `reel/README.md`.
