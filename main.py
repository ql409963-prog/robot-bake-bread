"""A simple robot bread-baking demo."""


def bake_bread() -> None:
    steps = [
        "Mix flour, water, yeast, and salt.",
        "Knead and let the dough rise.",
        "Shape the loaf and bake until golden.",
        "Cool, slice, and serve.",
    ]
    for index, step in enumerate(steps, start=1):
        print(f"Step {index}: {step}")


if __name__ == "__main__":
    print("Robot, let's bake bread!")
    bake_bread()
