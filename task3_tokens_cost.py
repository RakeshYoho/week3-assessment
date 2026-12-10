# Task 3 - Tokens, cost, temperature, hallucination
# Install: pip install tiktoken anthropic   |   set ANTHROPIC_API_KEY (do not commit it)
import tiktoken, anthropic

# 1. Tokens
enc = tiktoken.get_encoding("cl100k_base")
texts = {
    "English": "Please reset my password because I cannot log in to the portal.",
    "Tamil": "எனது கடவுச்சொல்லை மீட்டமைக்கவும், என்னால் உள்நுழைய முடியவில்லை.",
    "Code": "def add(a, b):\n    return a + b",
    "Numbers": "Invoice 20261209 total 1,23,456.78 INR",
}
print("Text | words | tokens | words per token")
for name, t in texts.items():
    words, tokens = len(t.split()), len(enc.encode(t))
    print(name, "|", words, "|", tokens, "|", round(words / tokens, 2))

# 2. Monthly cost (put the trainer's prices here, USD per 1 million tokens)
price_in, price_out = 3.0, 15.0
input_tokens = 300 * 30 * 1200     # 10.8 million
output_tokens = 300 * 30 * 300     # 2.7 million
cost = input_tokens / 1e6 * price_in + output_tokens / 1e6 * price_out
print("\nMonthly cost: $", round(cost, 2))

# 3. Temperature: same prompt 5 times
client = anthropic.Anthropic()
def ask(prompt, temp, system=None):
    args = dict(model="claude-sonnet-4-6", max_tokens=200, temperature=temp,
                messages=[{"role": "user", "content": prompt}])
    if system:
        args["system"] = system
    return client.messages.create(**args).content[0].text.strip()

for temp in (0, 1.0):
    answers = [ask("Write a one-line slogan for a tea shop.", temp) for _ in range(5)]
    print(f"\nTemperature {temp}: {len(set(answers))} different answers out of 5")
    for a in answers:
        print(" -", a)

# 4. Hallucination: a made-up paper
fake = "Summarise the 2019 paper 'Quantum Banyan Networks' by Dr. Helmut Varga."
print("\nWithout the rule:", ask(fake, 0))
print("\nWith the rule   :", ask(fake, 0, system="If you are not sure, say I don't know. Do not guess."))
