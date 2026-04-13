from datasets import load_dataset

# Load dataset
dataset = load_dataset("openai/gsm8k", "main")

# Take small sample (for demo)
train = dataset["train"].select(range(10))
test = dataset["test"].select(range(5))

print("Training Samples:")
for i in train:
    print(i["question"])
    print(i["answer"])
    print("-----")

print("\nTest Samples:")
for i in test:
    print(i["question"])
    print(i["answer"])
    print("-----")