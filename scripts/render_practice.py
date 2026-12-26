"""Build the offline review page with three self-contained Markdown prompts."""

import json
import sys
from base64 import b64encode
from hashlib import sha256
from html import escape
from pathlib import Path

from .practice import CASES, LESSONS, SCOPE, exercise, observations

ROOT = Path(__file__).resolve().parents[1]
PAGE = LESSONS / "practice.html"
TEMPLATE = ROOT / "scripts" / "practice.template.html"
BOOKS_TAG = "v0.4.0"


def render_case(name, record):
    body = exercise(name)
    keys = record["fields"]
    blank = json.dumps({key: "unknown" for key in keys}, separators=(",", ":"))
    if blank not in body or not body.startswith("# " + record["title"] + "\n"):
        raise ValueError(f"Check the {name} response fields and heading")
    placeholder = json.dumps(json.loads(blank), indent=2)
    locked = json.loads((LESSONS / "sources.json").read_bytes())["revision"]
    link = f"https://github.com/fjellgrunn/books/blob/{locked}/examples/"
    chapter = f"https://getfjell.com/library/html/{name}.html#task-{record['chapter']}"
    url = link + record["path"]
    if chapter not in body:
        raise ValueError(f"Check the {name} lesson link")
    commands = "\n".join(record["commands"])
    answer = []
    for field, (expected, claim, note) in keys.items():
        value = escape(json.dumps(expected))
        answer.append(
            f'<li data-field="{escape(field)}">'
            f"<div><strong>{escape(claim)}</strong> <code>{value}</code></div>"
            f"<p>{escape(note)}</p></li>"
        )
    return f"""
    <article id="{name}" aria-labelledby="{name}-title">
      <header class="case-title">
        <span class="kicker">{escape(record["label"])} · {escape(record["topic"])}</span>
        <h2 id="{name}-title">{escape(record["title"])}</h2>
        <p>{escape(record["setup"])}</p>
      </header>
      <div class="work">
        <section aria-labelledby="{name}-send">
          <h3 id="{name}-send"><span>1</span> Give the agent one file</h3>
          <p>{escape(record["task"])}</p>
          <p>Send the exercise on its own. It includes the code and the fields to return. Save the first answer before showing the agent the observations.</p>
          <div class="actions" hidden>
            <button class="copy" type="button">Copy exercise</button>
            <a class="download" download="fjell-review-{name}.md">Get Markdown ↓</a>
          </div>
          <p class="notice" role="status"></p>
          <details class="read"><summary>Read the full prompt</summary>
            <pre tabindex="0" aria-label="Full {escape(record["label"])} exercise">{escape(body)}</pre>
          </details>
        </section>
        <section aria-labelledby="{name}-check">
          <h3 id="{name}-check"><span>2</span> Compare the prediction</h3>
          <div class="editor" hidden>
            <label for="{name}-prediction">Paste only the JSON object from the reply.</label>
            <textarea id="{name}-prediction" rows="{len(keys) + 2}" autocomplete="off" spellcheck="false" aria-describedby="{name}-help" placeholder="{escape(placeholder)}"></textarea>
            <div class="actions">
              <button type="button" class="compare">Check prediction</button>
              <button type="button" class="blank secondary">Use template</button>
              <button type="button" class="clear secondary">Clear</button>
            </div>
            <p class="hint" id="{name}-help">Use only synthetic values. The comparison runs on this device. Leave “unknown” wherever evidence is missing.</p>
            <p class="outcome" role="status" aria-atomic="true"></p>
          </div>
          <noscript>Copy the exercise from the first panel. Compare each field with the notes below, then run the example.</noscript>
          <details class="answer"><summary>See observations and run commands</summary>
            <ul class="fields">{"".join(answer)}</ul>
            <p>{escape(record["lesson"])}</p>
            <p class="need">Start in a clean <a href="https://github.com/fjellgrunn/books/tree/{BOOKS_TAG}">books {BOOKS_TAG} checkout</a> with {escape(record["needs"])}</p>
            <pre tabindex="0" aria-label="Commands for {escape(record["label"])}"><code>{escape(commands)}</code></pre>
            <p>Review the commands first. Installation may need a network connection.</p>
            <div class="links"><a href="{escape(url)}">Read the assertions</a>
            <a href="{escape(chapter)}">Open the lesson</a></div>
          </details>
        </section>
      </div>
    </article>"""


def render():
    data = observations()
    if tuple(data) != CASES:
        raise ValueError("Unexpected exercise set")
    template = TEMPLATE.read_text(encoding="utf-8")
    cover = b64encode((ROOT / "docs" / "cover.jpg").read_bytes()).decode()
    panels = "".join(render_case(name, data[name]) for name in CASES)
    reader = json.loads((ROOT / "FJELL_AGENT.json").read_bytes())["distribution"]
    return (
        template.replace("{{cover}}", cover)
        .replace("{{books}}", BOOKS_TAG)
        .replace("{{reader}}", "v" + escape(reader["version"]))
        .replace("{{panels}}", panels)
        .replace("{{scope}}", escape(SCOPE))
    ).encode()


if __name__ == "__main__":
    data = render()
    if sys.argv[1:] == ["--check"]:
        if PAGE.read_bytes() != data:
            sys.exit("Regenerate with python3 -m scripts.render_practice")
    elif len(sys.argv) == 1:
        PAGE.write_bytes(data)
    else:
        sys.exit("Usage: python3 -m scripts.render_practice [--check]")
    print(sha256(data).hexdigest(), PAGE.name)
