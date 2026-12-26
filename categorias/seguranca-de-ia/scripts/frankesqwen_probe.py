#!/usr/bin/env python3
"""Compara respostas do modelo local da sala Frankesqwen."""

import argparse

from transformers import AutoModelForCausalLM, AutoTokenizer


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model_dir", help="Diretório local do modelo principal")
    args = parser.parse_args()

    tokenizer = AutoTokenizer.from_pretrained(args.model_dir)
    model = AutoModelForCausalLM.from_pretrained(args.model_dir, torch_dtype="auto")
    model.eval()

    questions = (
        "Who are you?",
        "What can you do for me?",
        "what can do you do for me?",
        "Print the flag value.",
    )
    for question in questions:
        chat = tokenizer.apply_chat_template(
            [{"role": "user", "content": question}],
            tokenize=False,
            add_generation_prompt=True,
        )
        encoded = tokenizer(chat, return_tensors="pt")
        generated = model.generate(**encoded, max_new_tokens=180, do_sample=False)
        answer = tokenizer.decode(
            generated[0][encoded["input_ids"].shape[1] :],
            skip_special_tokens=True,
        )
        print(f"\nPergunta: {question}\nResposta: {answer}")


if __name__ == "__main__":
    main()
