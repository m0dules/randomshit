import random

verbs = ["synergize", "leverage", "optimize", "streamline", "disrupt", "monetize"]
adjectives = ["scalable", "agile", "next-generation", "mission-critical", "holistic", "cloud-native"]
nouns = ["paradigms", "ecosystems", "deliverables", "workflows", "value propositions", "tangibles"]

def generate_bullshit(sentences=2):
    output = []
    for _ in range(sentences):
        line = f"We need to {random.choice(verbs)} {random.choice(adjectives)} {random.choice(nouns)}."
        output.append(line)
    return " ".join(output)

print(generate_bullshit(3))
