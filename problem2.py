def calculate_raw_materials(item, quantity, recipes):
    # Base case: if it's not craftable, we just need the item itself
    if item not in recipes:
        return {item: quantity}

    raw_needed = {}

    for part, need in recipes[item].items():
        total_need = need * quantity

        part_breakdown = calculate_raw_materials(
            part,
            total_need,
            recipes,
        )

        # Same raw item can come from different branches, so I add them up here
        for material, amount in part_breakdown.items():
            raw_needed[material] = raw_needed.get(material, 0) + amount

    return raw_needed


def main():
    n = int(input("Enter number of crafted items: "))
    recipes = {}

    for i in range(n):
        item = input(f"\nEnter crafted item {i + 1}: ")

        part_count = int(
            input(f"How many components are needed for {item}? ")
        )

        parts = {}

        for j in range(part_count):
            part_name = input(f"Enter component {j + 1} name: ")
            qty = int(
                input(f"Enter quantity of {part_name}: ")
            )

            parts[part_name] = qty

        recipes[item] = parts

    target_item = input("\nEnter item to craft: ")
    target_quantity = int(input("Enter quantity needed: "))

    result = calculate_raw_materials(
        target_item,
        target_quantity,
        recipes,
    )

    print("\nRaw materials needed:")

    for material, amount in result.items():
        print(f"{material}: {amount}")


if __name__ == "__main__":
    main()
