import os

def retrieve_knowledge(food):
    base_path = "knowledge_base"

    with open(f"{base_path}/spectroscopy_basics.txt") as f:
        knowledge = f.read()

    food_file = food.lower().replace(" ", "_") + ".txt"
    food_path = os.path.join(base_path, food_file)

    if os.path.exists(food_path):
        with open(food_path) as f:
            knowledge += "\n" + f.read()

    return knowledge
