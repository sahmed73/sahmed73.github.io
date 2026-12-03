"""Plan and publish prerecorded digest narration using GitHub Releases."""
import argparse
import hashlib
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

VOICE_VERSION = "kokoro-onnx-0.6.1-v1.1-fp32-af_heart-continuous-v1"
NAME = re.compile(r"^\d{4}-\d{2}-\d{2}-[a-z0-9-]+$")
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
BLOCK = {"p", "h1", "h2", "h3", "h4", "li", "div", "section", "aside", "tr", "br", "blockquote"}


class Narration(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = {}
        self.current = None
        self.depth = 0

    def handle_starttag(self, tag, attrs):
        classes = dict(attrs).get("class", "").split()
        if self.current is None:
            key = "title" if tag == "h1" else next((name for name in ("digest-note", "digest-body", "digest-source") if name in classes), None)
            if key:
                self.current, self.depth = key, 1
                self.parts[key] = []
        else:
            if tag in BLOCK:
                self.parts[self.current].append("\n")
            if tag not in VOID:
                self.depth += 1

    def handle_endtag(self, tag):
        if self.current is not None and tag not in VOID:
            if tag in BLOCK:
                self.parts[self.current].append("\n")
            self.depth -= 1
            if self.depth == 0:
                self.current = None

    def handle_data(self, data):
        if self.current is not None:
            self.parts[self.current].append(data)

    def text(self):
        if "title" not in self.parts or "digest-body" not in self.parts:
            raise ValueError("Digest page is missing its title or article body")
        paragraphs = []
        for key in ("title", "digest-note", "digest-body", "digest-source"):
            value = "".join(self.parts.get(key, []))
            value = re.sub(r"[ \t\r\f\v]+", " ", value)
            value = re.sub(r"\n\s*\n+", "\n\n", value).strip()
            if value:
                paragraphs.append(value)
        return "\n\n".join(paragraphs)


def run(*args, capture=False):
    return subprocess.run(args, check=True, text=True, capture_output=capture)


def release_assets(repo, tag):
    result = subprocess.run(["gh", "api", f"repos/{repo}/releases/tags/{tag}"], text=True, capture_output=True)
    if result.returncode:
        if "HTTP 404" in result.stderr:
            return None
        raise RuntimeError(f"Could not inspect release {tag}: {result.stderr.strip()}")
    release = json.loads(result.stdout)
    pages = json.loads(run("gh", "api", "--paginate", "--slurp", f"repos/{repo}/releases/{release['id']}/assets?per_page=100", capture=True).stdout)
    return {asset["name"]: asset.get("label") for page in pages for asset in page if asset.get("state") == "uploaded"}


def entries(site):
    manifest = json.loads((site / "digest-audio-manifest.json").read_text())
    for article in manifest:
        name, url = article["name"], article["url"]
        if not NAME.fullmatch(name) or not url.startswith("/digest/") or ".." in url.split("/"):
            raise ValueError(f"Invalid digest path: {name!r} {url!r}")
        page = site / url.lstrip("/") / "index.html"
        parser = Narration()
        parser.feed(page.read_text(encoding="utf-8"))
        text = parser.text()
        version = hashlib.sha256((VOICE_VERSION + "\n" + text).encode()).hexdigest()
        yield {"name": name, "tag": "digest-audio-" + name[:7], "text": text, "version": version}


def plan(args):
    repo = os.environ["GH_REPO"]
    releases, pending = {}, []
    for article in entries(Path(args.site)):
        tag = article["tag"]
        if tag not in releases:
            releases[tag] = release_assets(repo, tag)
        assets = releases[tag]
        if assets is None or assets.get(article["name"] + ".mp3") != article["version"]:
            pending.append(article)
    # GitHub's matrix limit is 256; the next scheduled run handles any remainder.
    pending = pending[:200]
    for tag in sorted({article["tag"] for article in pending}):
        if releases[tag] is None:
            run("gh", "release", "create", tag, "--target", args.target,
                "--title", "Digest recordings " + tag[-7:], "--notes", "AI-generated audio for research digest articles.", "--latest=false")
    Path(args.out).write_text(json.dumps(pending, ensure_ascii=False), encoding="utf-8")
    matrix = {"include": [{"index": i} for i in range(len(pending))]}
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
        output.write(f"count={len(pending)}\nmatrix={json.dumps(matrix, separators=(',', ':'))}\n")
    print(f"{len(pending)} recordings need to be generated.", flush=True)


def record(args):
    # Models and audio exist only in the GitHub Actions runner's temporary directory.
    from kokoro_onnx import Kokoro
    import soundfile as sf
    import imageio_ffmpeg

    article = json.loads(Path(args.plan).read_text(encoding="utf-8"))[args.index]
    model = Path(args.model_dir)
    voice = Kokoro(str(model / "kokoro-v1.0.onnx"), str(model / "voices-v1.0.bin"))
    print(f"Generating {article['name']}", flush=True)
    samples, sample_rate = voice.create(article["text"], voice="af_heart", lang="en-us", continuous=True)
    if not len(samples):
        raise RuntimeError("The voice engine returned empty audio")
    with tempfile.TemporaryDirectory() as directory:
        wav = Path(directory) / "recording.wav"
        mp3 = Path(directory) / (article["name"] + ".mp3")
        sf.write(wav, samples, sample_rate)
        run(imageio_ffmpeg.get_ffmpeg_exe(), "-hide_banner", "-loglevel", "error", "-y", "-i", str(wav), "-codec:a", "libmp3lame", "-b:a", "96k", str(mp3))
        if mp3.stat().st_size < 1000:
            raise RuntimeError("Generated audio file is empty")
        run("gh", "release", "upload", article["tag"], str(mp3) + "#" + article["version"], "--clobber")
    print(f"Published {article['name']}.mp3", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    planning = sub.add_parser("plan")
    planning.add_argument("--site", required=True)
    planning.add_argument("--out", required=True)
    planning.add_argument("--target", required=True)
    recording = sub.add_parser("record")
    recording.add_argument("--plan", required=True)
    recording.add_argument("--index", type=int, required=True)
    recording.add_argument("--model-dir", required=True)
    args = parser.parse_args()
    plan(args) if args.command == "plan" else record(args)
