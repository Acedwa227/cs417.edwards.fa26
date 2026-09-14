import random


def frequencyTable(dnaList):
    n = max([len(dna) for dna in dnaList])

    frequency_matrix = {
        "A": [0] * n,
        "C": [0] * n,
        "G": [0] * n,
        "T": [0] * n
    }

    for dna in dnaList:
        for index, base in enumerate(dna):
            frequency_matrix[base][index] += 1

    return frequency_matrix


def mutate(dna):
    position = random.randint(0, len(dna) - 1)

    current_base = dna[position]
    choices = ["A", "C", "G", "T"]
    choices.remove(current_base)

    new_base = random.choice(choices)

    dna_list = list(dna)
    dna_list[position] = new_base

    return "".join(dna_list)


def print_frequency_table(frequency_matrix):
    print("Base Frequencies")

    for base in ["A", "C", "G", "T"]:
        print(base, ":", frequency_matrix[base])


def main():
    bases = ["A", "C", "G", "T"]

    dna = ""

    for i in range(1000):
        dna = dna + random.choice(bases)

    print("Original DNA Sequence:")
    print(dna)
    print()

    original_frequency = frequencyTable([dna])

    print("Original Frequency Table:")
    print_frequency_table(original_frequency)
    print()

    for i in range(100):
        dna = mutate(dna)

    print("Mutated DNA Sequence:")
    print(dna)
    print()

    mutated_frequency = frequencyTable([dna])

    print("Mutated Frequency Table:")
    print_frequency_table(mutated_frequency)


if __name__ == "__main__":
    main()