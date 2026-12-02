"""Render both offline reports from the same content as the published website."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def render(root, language):
    docs = root / "docs"
    report = json.loads((docs / "companion.json").read_text(encoding="utf-8"))
    edition = report["article"]
    copy = report["locales"][language]
    english = language == "en"

    def label(value):
        return value[language] if isinstance(value, dict) else str(value)

    def link(text, url):
        return f"[{text}]({url})"

    def figure_path(file):
        filename = Path(file).name
        for candidate in (Path("figures") / filename, Path("../figures") / filename,
                          Path("../figures") / Path(filename).with_suffix(".svg")):
            if (docs / candidate).is_file():
                return candidate.as_posix()
        raise FileNotFoundError(file)

    def table_row(row):
        return "| " + " | ".join(label(cell).replace("|", "\\|") for cell in row) + " |"

    def blocks(block):
        kind = block["type"]
        if kind == "figure":
            yield f"![{label(block['alt'])}]({figure_path(block['file'])})"
            yield label(block["caption"])
        elif kind == "table":
            yield label(block["caption"])
            yield "\n".join(table_row(row) for row in
                            [block["columns"], ["---"] * len(block["columns"]), *block["rows"]])
        elif kind == "steps":
            for index, step in enumerate(block["steps"], start=1):
                formula = ("  `" + step["formula"] + "`") if step.get("formula") else ""
                yield f"{index}. **{label(step['title'])}**  {label(step['text'])}{formula}"
        elif kind == "code":
            yield "~~~sh\n" + block["code"] + "\n~~~"
        elif kind == "links":
            yield " · ".join(link(label(item["label"]), item["url"]) for item in block["items"])
        else:
            raise ValueError(kind)
        if block.get("source"):
            yield link("Source" if english else "来源", block["source"])

    name = "Download the report PDF" if english else "下载报告 PDF"
    output = ["# " + copy["title"], f"Wenzhang Du · v{edition['version']} · {edition['updated']}",
              link(name, f"report.{language}.pdf"), copy["summary"]]
    for section in report["sections"]:
        output.append("## " + label(section["title"]))
        paragraphs = section["paragraphs"][language]
        for index in range(len(paragraphs) + 1):
            if index:
                output.append(paragraphs[index-1])
            for block in section.get("blocks", []):
                if block.get("afterParagraph", len(paragraphs)) == index:
                    output.extend(blocks(block))
    output.append("## " + ("References and materials" if english else "引用与材料"))
    output.append("\n".join("- " + link(label(item["label"]), item["url"]) for item in report["sources"]))
    (docs / f"report.{language}.md").write_bytes(("\n\n".join(output) + "\n").encode("utf-8"))


if __name__ == "__main__":
    for locale in ("en", "zh"):
        render(ROOT, locale)
