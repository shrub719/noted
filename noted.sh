export NOTED_DIR="$HOME/notes"

function noted() {
    {
        shopt -s globstar nullglob
        for file in "$NOTED_DIR/src"/**/*.md
        do 
            python3 "$NOTED_DIR/build/main.py" "$file"
        done
    }

    inotifywait -mrqe modify --exclude "/\..+" --format "%w%f" "$HOME/notes/src" | while read file
    do
        [[ "$file" == *.md ]] || continue
        python3 "$NOTED_DIR/build/main.py" "$file"
    done
}

