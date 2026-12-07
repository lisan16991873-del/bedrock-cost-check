"""Compare standard, uncached Bedrock Global inference costs from Tokyo."""
import argparse
from decimal import Decimal

# AWS offer AmazonBedrockFoundationModels, Tokyo, version 20261203074512.
# USD per million tokens, in input/output order. See README for each SKU.
RATES = {"haiku-4.5": (1, 5), "sonnet-4.6": (3, 15), "opus-4.6": (5, 25)}


def estimate(model, inputs, outputs, requests=1):
    """Return input and output charges in USD for identical requests."""
    if model not in RATES:
        raise ValueError("Choose a model from the price table.")
    if any(type(n) is not int or n < 0 for n in (inputs, outputs, requests)):
        raise ValueError("Counts must be nonnegative integers.")
    if requests == 0:
        raise ValueError("Provide at least one request.")
    price_in, price_out = RATES[model]
    return (Decimal(inputs * requests * price_in) / 1_000_000,
            Decimal(outputs * requests * price_out) / 1_000_000)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=int, help="uncached input tokens per request")
    parser.add_argument("outputs", type=int, help="output tokens per request")
    parser.add_argument("--requests", type=int, default=1, help="number of identical requests")
    args = parser.parse_args()
    rows = []
    for model in RATES:
        try:
            incoming, outgoing = estimate(model, args.inputs, args.outputs, args.requests)
        except ValueError as error:
            parser.error(str(error))
        rows.append(f"{model:<14}{incoming:>15.6f}{outgoing:>15.6f}{incoming + outgoing:>15.6f}")
    print(f"Tokyo / Global    {args.requests:,} request(s)    USD before credits and tax")
    print(f"{'Model':<14}{'Input':>15}{'Output':>15}{'Total':>15}")
    print(*rows, sep="\n")


if __name__ == "__main__":
    main()
