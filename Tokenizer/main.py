import re
from flask import Flask, render_template, request
import tiktoken

app = Flask(__name__)

# Supported models mapped to their tiktoken encoding names
MODELS = {
    "gpt-4o": "GPT-4o / GPT-4o-mini (o200k_base)",
    "gpt-4": "GPT-4 / GPT-3.5-Turbo (cl100k_base)",
    "text-embedding-3-large": "Text Embedding 3 (cl100k_base)",
    "gpt-3": "GPT-3 / Davinci (p50k_base)",
    "gpt2": "GPT-2 (gpt2)",
    
}

# Soft pastel colors to visually distinguish individual token chunks without JS
TOKEN_COLORS = ["#dbeafe", "#dcfce7", "#fef3c7", "#fce7f3", "#e0e7ff", "#ffedd5"]


def get_encoder(model_name: str):
    try:
        return tiktoken.encoding_for_model(model_name)
    except KeyError:
        return tiktoken.get_encoding("cl100k_base")


@app.route("/", methods=["GET", "POST"])
def index():
    selected_model = "gpt-4o"
    mode = "encode"
    input_text = ""
    token_ids = []
    token_pieces = []
    decoded_text = ""
    error_message = ""

    if request.method == "POST":
        selected_model = request.form.get("model", "gpt-4o")
        mode = request.form.get("action", "encode")
        input_text = request.form.get("input_text", "")

        encoder = get_encoder(selected_model)

        if not input_text.strip():
            error_message = "Please enter some text or token IDs first."
        elif mode == "encode":
            token_ids = encoder.encode(input_text)
            for idx, tid in enumerate(token_ids):
                # Decode single token ID safely to show exact subword boundaries
                piece = encoder.decode([tid])
                # Make spaces and newlines visible in the visual breakdown
                display_piece = piece.replace(" ", "·").replace("\n", "↵\n")
                color = TOKEN_COLORS[idx % len(TOKEN_COLORS)]
                token_pieces.append(
                    {"id": tid, "text": display_piece, "color": color}
                )
        elif mode == "decode":
            # Extract all integers regardless of commas, brackets, or spaces (e.g. "[15339, 1917]" or "15339 1917")
            raw_numbers = re.findall(r"\d+", input_text)
            if not raw_numbers:
                error_message = (
                    "No valid token IDs found. Enter numbers like: 15339, 1917"
                )
            else:
                try:
                    ids_to_decode = [int(n) for n in raw_numbers]
                    token_ids = ids_to_decode
                    decoded_text = encoder.decode(ids_to_decode)
                except Exception as e:
                    error_message = f"Invalid token ID for {selected_model}: {e}"

    return render_template(
        "index.html",
        models=MODELS,
        selected_model=selected_model,
        mode=mode,
        input_text=input_text,
        token_ids=token_ids,
        token_pieces=token_pieces,
        decoded_text=decoded_text,
        error_message=error_message,
    )


if __name__ == "__main__":
    app.run(debug=True, port=5000)