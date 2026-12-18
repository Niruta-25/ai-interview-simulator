"""Downloads the video transcripts into knowledge/.  pip install youtube-transcript-api ; python get_transcripts.py"""
import re, time, pathlib
from youtube_transcript_api import YouTubeTranscriptApi

videos = [("Karpathy: Deep dive into LLMs", "7xTGNNLPyMI")]
for line in open("ASSIGNMENT.md", encoding="utf-8"):
    m = re.match(r"\|\s*(.+?)\s*\|\s*\[(.+?)\]\(https://www\.youtube\.com/watch\?v=([\w-]{11})\)", line)
    if m: videos.append((m[1], m[3]))

out = pathlib.Path("knowledge"); out.mkdir(exist_ok=True)
index, failed = ["# Knowledge base", ""], []
for topic, vid in videos:
    name = re.sub(r"[^a-z0-9]+", "-", topic.lower()).strip("-") + ".md"
    path = out / name
    if not path.exists():
        try:
            text = " ".join(s.text for s in YouTubeTranscriptApi().fetch(vid, languages=["en", "en-US", "en-GB"]))
            path.write_text(f"# {topic}\nSource: https://www.youtube.com/watch?v={vid}\n\n{text}\n", encoding="utf-8")
            print("saved", name); time.sleep(2)
        except Exception as e:
            failed.append(topic); print("FAILED", topic, type(e).__name__); continue
    index.append(f"- {name}: {topic}")
if (out / "ai-capabilities-and-limitations.md").exists():
    index.append("- ai-capabilities-and-limitations.md: Anthropic Academy course")
(out / "INDEX.md").write_text("\n".join(index) + "\n", encoding="utf-8")
print(f"Done. {len(videos)-len(failed)}/{len(videos)} transcripts. Failed: {failed or 'none'}")
