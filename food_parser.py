def extract_foods(text):

    foods = []

    lines = text.split("\n")

    for line in lines:

        if ":" in line:

            items = line.split(":")[1]

            for f in items.split("+"):

                foods.append(f.strip().lower())

    return foods