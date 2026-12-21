import sys


def parse_inventory(args: list[str]) -> dict[str, int]:
    inventory: dict[str, int] = {}

    for arg in args:
        try:
            item_name, quantity = arg.split(":")
        except ValueError:
            print(f"Error - invalid parameter '{arg}'")
            continue

        if not item_name:
            print(f"Error - invalid parameter '{arg}'")
            continue

        if item_name in inventory:
            print(f"Redundant item '{item_name}' - discarding")
            continue

        try:
            value = int(quantity)
        except ValueError as e:
            print(f"Quantity error for '{item_name}': {e}")
            continue

        if value < 0:
            print(f"Quantity error for '{item_name}': negative quantity")
            continue

        inventory[item_name] = value

    return inventory


def main() -> None:
    print("=== Inventory System Analysis ===")

    inventory = parse_inventory(sys.argv[1:])

    if not inventory:
        print("Inventory is empty.")
        return

    print(f"Got inventory: {inventory}")

    total_key = list(inventory.keys())
    print(f"Item list: {total_key}")

    total_value = sum(inventory.values())
    print(f"Total quantity of the {len(total_key)} items: {total_value}")

    most = total_key[0]
    least = total_key[0]

    if total_value == 0:
        print("Cannot calculate percentages: total quantity is zero.")

    for item in inventory:
        quantity = inventory[item]

        if total_value != 0:
            percentage = round(quantity / total_value * 100, 1)
            print(f"Item {item} represents {percentage}%")

        if quantity > inventory[most]:
            most = item
        if quantity < inventory[least]:
            least = item

    print(f"Item most abundant: {most} with quantity {inventory[most]}")
    print(f"Item least abundant: {least} with quantity {inventory[least]}")

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
