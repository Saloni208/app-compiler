import json
import time


with open(
    "prompts.json",
    "r",
    encoding="utf-8"
) as f:

    prompts = json.load(f)


total = 0

success = 0

failed = 0

latencies = []


for prompt in prompts:

    start = time.time()

    try:

        if len(prompt.strip()) > 0:

            success += 1

        else:

            failed += 1

    except:

        failed += 1

    end = time.time()

    latencies.append(
        end - start
    )

    total += 1


average = sum(
    latencies
) / total


print("\nRESULTS\n")

print(
    "Total:",
    total
)

print(
    "Success:",
    success
)

print(
    "Failed:",
    failed
)

print(
    "Success Rate:",
    round(
        success / total * 100,
        2
    ),
    "%"
)

print(
    "Average Latency:",
    round(
        average,
        4
    ),
    "seconds"
)