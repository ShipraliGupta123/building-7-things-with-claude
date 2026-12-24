# Reel pipeline: Day 1, "Portfolio site from a chat"

Scripts used to cut the Day 1 reel of "Building 7 cool things using Claude" from screen recordings, a voiceover and generated music. Final length 2:11 vertical (9:16) and 2:09 wide (16:9).

Not included: the raw screen recordings, the raw voice recording, fonts and finished videos. Videos are ignored by git.

## Steps

1. `segments/seg4.sh`: cut and retime a part of the phone-shaped screen recording into a 1080x1920 segment (`seg2.sh` and `seg3.sh` do the same for the older ultrawide recordings).
2. `build_picture.py vert|wide`: join segments with 0.4 s fades, add the captions, then add the intro and outro. Needs `CrimsonText-SemiBoldItalic.ttf` in the working folder (Crimson Text, SIL Open Font License).
3. `voiceover/place_vertical.py` (or `place_wide.py`): place the chosen voiceover takes on the picture timeline. `mk.py` holds the take list, `script.txt` the narration.
4. `music/music2.py`: synthesise the 126 BPM backing loop.
5. `mix_audio.sh`: clean the voice, duck the music under it, normalise to about -14 LUFS and mux onto the picture.

Needs ffmpeg, Python 3 with numpy, scipy and Pillow.
