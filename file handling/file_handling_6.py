#using pickel module in python 

import pickle
import json

class Fruit:
    def __init__(self, name: str, calories: float):
        self.name = name
        self.calories = calories

    def describe_fruit(self):
        print(self.name, self.calories, sep = ":")


if __name__ == "__main__":
    fruit: Fruit = Fruit("Apple", 52.0)
    fruit.describe_fruit()

    fruit.calories = 150
    """
        # this a normal way to save the object in a file using json module

        with open("banana.json", "w") as f:
        data = {'name': fruit.name, 'calories': fruit.calories}
        json.dump(data,f)

        with open("banana.json", 'r') as f:
        data = json.load(f)
        print(data)
        """
# this is a way to save the object in a file using pickle module

    #with open('data.pickle', 'wb') as f:
    #    pickle.dump(fruit, f)
    with open('data.pickle', 'rb') as f:
        fruit = pickle.load(f)

    fruit.describe_fruit()

    fruit.calories = 100
    fruit.describe_fruit()