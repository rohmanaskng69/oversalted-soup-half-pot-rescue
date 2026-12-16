# Save the Oversalted Soup — entry for make.fun bounty
# u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e
# Repo: rohmanaskng69/oversalted-soup-half-pot-rescue
#
# Rescue mechanism (oversalted-soup-rescue-craft skill): only dilution truly
# lowers salt concentration, so half the salty soup is moved into a litre of
# boiling water with unsalted pasta and frozen vegetables — roughly halving
# the salt per spoonful at any pot size. The reserved half stays aside for
# two-way correction (100ml at a time if too mild) and is frozen as salty
# stock afterwards, so nothing is thrown away. Lemon and olive oil only
# soften the remaining salt perception; they are not the fix.

import os

PLAN = """1. Pour 1 litre boiling water into a second large pot and ladle in half the soup; keep the rest aside.
2. Add 200g small pasta and 300g frozen peas or mixed vegetables. Lid on, simmer 9 minutes.
3. Taste a cooled spoonful. Still salty: add 250ml boiling water, simmer 2 minutes. Too mild: stir reserved soup back, 100ml at a time.
4. Off the heat, stir in 2 teaspoons lemon juice, 1 tablespoon olive oil, black pepper and herbs. Serve with plain bread; freeze leftover reserved soup as salty stock.
Why it works: half the salt now seasons a full pot of unsalted pasta, vegetables and water."""


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()
