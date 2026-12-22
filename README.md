# Noted

Like [Mark](https://github.com/shrub719/mark), but for lecture notes.

## Setup

Set `NOTED_DIR` in `noted.sh` and `main.py` to be your chosen root directory for Noted.

The proper setup in `NOTED_DIR` looks like this:

```
├── build
│   ├── main.py
│   ├── noted.sh
│   ├── README.md
│   └── template.html
├── include
│   ├── default.min.css
│   ├── highlight.min.js
│   ├── style.css
│   └── tex-chtml.js
├── src
└── view
```

- `build/` contains this repository.
    - `build/noted.sh` should be sourced in your terminal.
- `include/` has the relevant files from MathJax and `highlight.js` included 
   in `build/template.html`.
- `src/` is where the actual written notes go, in the form of `.md` files.
- `view/` is where output is generated, as `.html` files that can be viewed in a web browser.


## Usage

To use Noted, just run `noted` in your terminal. While the command is running, it will
generate a live preview of `src/` in `view/` with full Markdown, syntax highlighting,
`$`-delimited $\TeX$ support and Note commands.

### Note commands

Noted supports a few custom Markdown-like "commands" intended for easily defining
and referencing statements with automatically assigned symbols.

To define a statement, use
```
@@[type] [id]
[text]
```
- `[type]`: e.g. `theorem`, `lemma`, `proof`.  
  `proof`s require an already defined statement.
- `[id]`: memorable statement identifier that you will use throughout your notes.
- `[text]`: the actual body of the statement.

To reference a statement, use `@[id]` to generate a link to the statement,
and `@_[id]` to only output the symbol (for use in $\TeX$ blocks).

