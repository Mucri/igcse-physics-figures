"""Checked videos per lesson: V[n] = list of dict(id, title, channel, length, section, look).
Rule: at most 3 per lesson, each 10:00 or shorter, embedding allowed. Check the saved article's own video first.
How checked: in Chrome, on https://www.youtube.com/robots.txt (no video opened or played), fetch('/watch?v=ID')
and read lengthSeconds, ownerChannelName, playableInEmbed and playabilityStatus. Search with fetch('/results?search_query=...').
Without Chrome: WebFetch the watch page; if the length cannot be confirmed, leave the video out and note it in PROGRESS.md."""

V = {
 # L1 checked 5 Dec 2026: lengths read from YouTube search results in Chrome (no video opened or played);
 # embedding confirmed with YouTube oEmbed. The saved Wix article for 1.1 has no video.
 1: [dict(id="QBRl1E6sxMM", title="Measurements - IGCSE Physics", channel="Chris Gozzard (That Physics Guy)", length="1:21",
          section="1. Units, Lengths and Volumes", look="A quick tour of the instruments used to measure length, volume and time."),
     dict(id="zF_2ZcTakVE", title="Oscillating Pendulum Experiment - IGCSE Physics", channel="Chris Gozzard (That Physics Guy)", length="1:09",
          section="2. Measuring Time and Using Multiples", look="Watch how timing many swings and dividing gives the time for one swing."),
     dict(id="NvDR_Z7CYDY", title="Resultant of Two Vectors at Right Angles | IGCSE Physics Made easy", channel="Topics Unlocked", length="3:05",
          section="3. Scalars, Vectors and Resultants", look="Finding the resultant of two perpendicular vectors by calculation.")],
}
