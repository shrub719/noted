import sys, markdown, os
from pathlib import Path

ROOT_PATH =  Path(os.getenv("NOTED_DIR"))

TEMPLATE_PATH = ROOT_PATH / "build/template.html"
INPUT_PATH = ROOT_PATH / "src"
OUTPUT_PATH = ROOT_PATH / "view"

MD_EXT = [
    "extra"
]
REFERENCE_SYMBOLS = "∗†🍇🍈🍉🍊🍋🍌🍍🍎🍏🍐🍑🍒🍓🍅"
SYMBOL = lambda n: REFERENCE_SYMBOLS[n % len(REFERENCE_SYMBOLS)]


def process_commands(html):
    lines = html.split("\n")
    ids = [] 
    
    for i, line in enumerate(lines):
        words = line.split()
        if line[0:2] == "@@": ## definition
            def_type = words[0][2:]
            def_id = words[1].rstrip()
            
            if def_type == "proof":
                index = ids.index(def_id)
                def_symbol = SYMBOL(index)

                lines[i] = f"**Proof of [({def_symbol})](#{def_id}).**"
            else:
                index = len(ids)
                ids.append(def_id)
                def_symbol = SYMBOL(index)

                lines[i] = f"<a id=\"{def_id}\"></a><strong>({def_symbol}) {def_type.title()}.</strong>"
        else:
            for j, word in enumerate(words):
                if word[0] == "@":
                    ref_id = "".join([c for c in word if c.isalpha()])
                    ref_symbol = SYMBOL(ids.index(ref_id))
                    if word[1] == "_":
                        words[j] = word[2:].replace(ref_id, ref_symbol)
                    else:
                        words[j] = word[1:].replace(ref_id, f"[({ref_symbol})](#{ref_id})")

            lines[i] = " ".join(words)

    return "\n".join(lines)


def convert(file):
    lines = file.read_text(encoding="utf-8").splitlines(keepends=True)

    id = file.stem
    md = "".join(lines).replace("\\", "&#92;")
    md = process_commands(md)
    body = markdown.markdown(
        md,
        extensions=MD_EXT
    )
    template = TEMPLATE_PATH.read_text(encoding="utf-8")

    html = template.format(
        id=id,
        path = str(ROOT_PATH),
        body=body
    )

    output = OUTPUT_PATH / file.relative_to(INPUT_PATH).with_suffix(".html")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(html, encoding="utf-8")

    print("noted: " + str(file.relative_to(INPUT_PATH).with_suffix("")))


if __name__ == "__main__":
    convert(Path(sys.argv[1]))

