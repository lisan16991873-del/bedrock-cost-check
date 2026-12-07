# Bedrock cost check

Estimate the cost of a coding or research workload before sending any text to a model. This small Python tool compares three Claude models using **standard on-demand Global inference from the AWS Tokyo region**. It runs offline with token counts alone, so it needs no credentials, prompts or research files.

## One workload, three estimates

Suppose 100 independent requests each read 10,000 uncached tokens and generate 2,000 tokens. With the price snapshot below, the estimated costs in USD are

| Model | Input | Output | Total |
| :--- | ---: | ---: | ---: |
| Haiku 4.5 | $1.00 | $1.00 | **$2.00** |
| Sonnet 4.6 | $3.00 | $3.00 | **$6.00** |
| Opus 4.6 | $5.00 | $5.00 | **$10.00** |

The example uses synthetic counts. The totals are estimates before credits and taxes.

## Run it

Download the repository and open a terminal in its folder. Python 3.9 or later is sufficient. All dependencies are in the standard library.

```sh
python estimate.py 10000 2000 --requests 100
```

The first two numbers are the input and output tokens **per request**. Omit `--requests` for a single request. If you have totals for a multi-step task, pass those totals once. Count all model calls, including retries and tool results sent back to the model.

```sh
python estimate.py 100 20
python -m unittest -v
```

## Method and scope

The tool multiplies each token count by its corresponding USD rate and the number of requests, then divides by one million. It adds the two components before displaying the result to six decimal places.

For Sonnet 4.6, 100 input tokens and 20 output tokens cost an estimated `(100 × 3 + 20 × 15) / 1,000,000 = $0.000600`.

The fixed rates cover ordinary uncached text input and output only. Cache reads and writes, batch jobs, Japan-only inference, additional tools, discounts, credits and taxes require separate treatment. Global routing can process requests outside Japan. This calculator does not verify model availability or determine credit eligibility.

## Price sources

The [AWS public price list for Tokyo](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonBedrockFoundationModels/current/ap-northeast-1/index.json) is published under `AmazonBedrockFoundationModels`. This project uses snapshot `20261203074512` from 3 December 2026. The linked file changes over time. To refresh the rates, check the Global input and output product codes below against the current file, then update `RATES` in [estimate.py](estimate.py) and the expected results in [test_estimate.py](test_estimate.py).

| Model | USD per million input / output tokens | Input SKU | Output SKU |
| :--- | ---: | :--- | :--- |
| Haiku 4.5 | 1 / 5 | `BPFJY6KGT292ARYK` | `6UYY4TQYJVGCQX82` |
| Sonnet 4.6 | 3 / 15 | `NM932B3FH749WZ35` | `V593YM6QGFZ7VUKK` |
| Opus 4.6 | 5 / 25 | `98W8T5DSMFBKHPND` | `P95E6CYP53ZGXXW4` |

## Research use

This is a personal development project for planning the cost of code review, debugging and technical literature summaries. The intended next experiment is to compare estimates with measured token counts from small, non-sensitive examples on Amazon Bedrock. The current version performs only local calculations.

## 中文说明

这个工具用输入和输出的令牌数估算代码审查、调试和文献摘要的费用。示例采用东京区域发起的全球推理价格，运行时无需联网或提供密钥。估算结果不包含赠金、税费和缓存费用。命令中的前两个数字为单次请求的输入和输出令牌数，`--requests` 指定相同请求的次数。
