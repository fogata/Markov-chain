# Markov Chain Text Generator (N-gram)

A simple, dependency-free Python implementation of an **N-gram Markov chain** for toy text generation. It ships with an interactive CLI so you can add sentences and generate new ones from the terminal.

## What’s a Markov Chain?

A Markov chain models a process where the **next state depends only on the current state** (memoryless property).  
For text, we approximate this with **N-grams**:

- **Bigram (order=1):** next word depends on the previous 1 word.  
- **Trigram (order=2):** next word depends on the previous 2 words.  
- Higher orders usually yield more coherent text but require more data.

This project:
- Splits text into sentences,
- Adds start (`<s>`) and end (`</s>`) markers,
- Learns transition counts for each N-gram context,
- Samples the next token **weighted by observed frequencies**.

## Features

- ✅ Pure Python (no external libraries)
- ✅ Generic N-gram order (`order >= 1`)
- ✅ Frequency-weighted sampling
- ✅ Interactive CLI: add sentences and generate text
- ✅ Simple tokenization & sentence boundaries

## Project Structure

```
markov_project/
├─ venv/                 # (optional) Python virtual environment
├─ markov_chain.py       # main code (interactive)
└─ README.md             # this file
```

## Requirements

- Python **3.8+** (recommended: 3.11+)
- Windows, macOS, or Linux (instructions below show Windows)

## Setup (Windows)

```powershell
# 1) Create a project folder
mkdir markov_project
cd markov_project

# 2) (Optional) Create and activate a virtual environment
python -m venv venv
.env\Scripts\Activate

# 3) Add the code
#   - Create a file named markov_chain.py
#   - Paste the code you got in the chat

# 4) Run
python markov_chain.py
```

## Usage

When you run the script, you’ll see an interactive prompt:

```
✅ Markov Chain ready! Type 'generate' to create a sentence or enter your own sentence.
Type 'exit' to quit.

👉 Enter text (or 'generate' / 'exit'):
```

- Type `generate` → produces a sentence using the learned model.
- Type any sentence → that sentence is added to the model (training on the fly).
- Type `exit` → quits.

### Changing the N-gram Order

Inside `markov_chain.py`, look for:

```python
mc = NGramMarkovChain(order=2)  # 2 = trigram
```

- Set `order=1` for bigrams (more random).
- Keep `order=2` or higher for more coherence (requires more data).

### Tuning Generation Length

```python
mc.generate(max_tokens=12)
```

Increase `max_tokens` for longer outputs.

## How It Works (Code Overview)

- `NGramMarkovChain.__init__(order)`: sets the N-gram order and internal structures.
- `_sentencize(text)`: splits text into sentences.
- `_tokenize(sent)`: basic word tokenization.
- `train(text)`: builds transitions for each N-gram context → next token.
- `_weighted_choice(counter)`: samples next token proportional to frequency.
- `generate(max_tokens, seed)`: rolls out tokens until end marker or length limit.

## Quick Manual Tests

Use these to verify core behavior without extra frameworks:

1. **Model builds and generates**
   ```text
   Action: run script → type 'generate'
   Expect: a valid sentence (may be short) with capitalization and period.
   ```

2. **Training updates the model**
   ```text
   Action: type "my ai assistant writes python code"
           then 'generate' a few times
   Expect: outputs occasionally include words from your new sentence.
   ```

3. **Order impact**
   ```text
   Action: set order=1 (bigram) and run → compare with order=2 (trigram)
   Expect: order=2 is generally more coherent than order=1.
   ```

4. **Boundary handling**
   ```text
   Action: generate multiple times without adding new data
   Expect: sentences vary; they stop at end markers (no infinite loops).
   ```

## Troubleshooting

- **“Python not found”**  
  Ensure Python is installed and on PATH. Check with:
  ```powershell
  python --version
  ```
- **Activation script blocked (PowerShell)**  
  You may need to allow local scripts:
  ```powershell
  Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
  ```
  Then re-activate:
  ```powershell
  .\venv\Scripts\Activate
  ```
- **Weird punctuation/casing**  
  This is a minimal tokenizer. For production, consider spaCy or a more robust tokenizer.

## Next Steps (Optional Enhancements)

- Persist model to disk (JSON) and reload later
- Add smoothing (e.g., Laplace, Kneser-Ney)
- Better tokenization & sentence segmentation
- CLI flags for `order`, `max_tokens`, and corpus path

## License

MIT — use freely for learning and experimentation.
