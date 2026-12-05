"""Checked videos per lesson: V[n] = list of dict(id, title, channel, length, section, look).
Rule: at most 3 per lesson, each 10:00 or shorter, embedding allowed. Check the saved article's own video first.
How checked: in Chrome, on https://www.youtube.com/robots.txt (no video opened or played), fetch('/watch?v=ID')
and read lengthSeconds, ownerChannelName, playableInEmbed and playabilityStatus. Search with fetch('/results?search_query=...').
Without Chrome: WebFetch the watch page; if the length cannot be confirmed, leave the video out and note it in PROGRESS.md."""

V = {
}
