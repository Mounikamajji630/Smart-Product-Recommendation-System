
import json

def load_products():
    with open("products.json", "r") as file:
        products = json.load(file)
    return products


def recommend_products(budget):
    products = load_products()

    recommended = []

    for product in products:
        if product["price"] <= budget:
            recommended.append(product)

    return recommended


if __name__ == "__main__":
    budget = 60000

    results = recommend_products(budget)

    print("\nLaptop Recommendations")
    print("----------------------")

    for product in results:
        print("\nProduct:", product["name"])
        print("Price: Rs.", product["price"])
        print("Processor:", product["processor"])
        print("RAM:", product["ram"])
        print("Storage:", product["storage"])
