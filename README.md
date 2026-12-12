Temporary hosting for finished videos before upload to YouTube. Files are removed after upload.

## Voiceovers in my voice
Push a script to `scripts/<video-name>.txt`; GitHub Actions makes `voiceovers/<video-name>.mp3` and word timings for captions.
The voice add-on and voice sample are not in this repo. Each run fetches them from the private voice repo with the `VOICE_REPO_TOKEN` secret and deletes them when the job ends.
