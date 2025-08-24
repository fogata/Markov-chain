import random
from collections import defaultdict, Counter
import re

class NGramMarkovChain:
    def __init__(self, order: int = 2):
        """
        order = 1 -> bigram (depends on 1 previous word)
        order = 2 -> trigram (depends on 2 previous words)
        """
        assert order >= 1
        self.n = order
        self.model = defaultdict(Counter)
        self.starts = []  # possible starting contexts

    def _sentencize(self, text: str):
        """Split text into sentences based on punctuation."""
        sents = re.split(r'[.!?]+', text.lower())
        return [s.strip() for s in sents if s.strip()]

    def _tokenize(self, sent: str):
        """Tokenize a sentence into words (very simple tokenizer)."""
        return re.findall(r"\w+|,", sent)

    def train(self, text: str):
        """Train the Markov model from a text corpus."""
        sents = self._sentencize(text)
        for s in sents:
            tokens = ["<s>"] * self.n + self._tokenize(s) + ["</s>"]
            start_context = tuple(tokens[:self.n])
            self.starts.append(start_context)

            for i in range(self.n, len(tokens)):
                context = tuple(tokens[i - self.n:i])
                nxt = tokens[i]
                self.model[context][nxt] += 1

    def _weighted_choice(self, counter: Counter) -> str:
        """Randomly choose next token, weighted by frequency."""
        total = sum(counter.values())
        r = random.randint(1, total)
        acc = 0
        for token, freq in counter.items():
            acc += freq
            if r <= acc:
                return token
        return random.choice(list(counter.keys()))

    def generate(self, max_tokens: int = 20, seed: tuple | None = None) -> str:
        """Generate a sentence starting from a seed or random context."""
        context = seed if seed is not None else random.choice(self.starts)
        context = tuple(context)
        out = []

        for _ in range(max_tokens):
            choices = self.model.get(context)
            if not choices:
                break
            nxt = self._weighted_choice(choices)
            if nxt == "</s>":
                break
            out.append(nxt)
            context = (*context[1:], nxt)  # shift window

        text = " ".join(out).strip()
        if text:
            text = text[0].upper() + text[1:]
            if text[-1] not in ".!?":
                text += "."
        return text


if __name__ == "__main__":
    # Example corpus to initialize the model
    corpus = """
    The cat ran into the garden and then slept. 
    The dog ran into the street. 
    The cat looked at the dog and ran into the kitchen. 
    Then, the dog slept.
    """

    mc = NGramMarkovChain(order=2)
    mc.train(corpus)

    print("✅ Markov Chain ready! Type 'generate' to create a sentence or enter your own sentence.")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("👉 Enter text (or 'generate' / 'exit'): ").strip().lower()

        if user_input == "exit":
            print("👋 Goodbye!")
            break
        elif user_input == "generate":
            print("📝 Generated:", mc.generate(max_tokens=12))
        elif user_input:
            mc.train(user_input)
            print("✅ Sentence added to the model.")
        else:
            print("⚠️ Please type something.")
