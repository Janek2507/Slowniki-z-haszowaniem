#test

from Projekt_2 import HashBase
from Projekt_2_CHAIN import HashChain
from Projekt_2_OPEN import HashOpen

def test_hash_chain():
    print("===== TEST_CHAIN =====")
    ht = HashChain(10)

    ht.insert(5, 100)
    ht.insert(15, 200)
    ht.insert(25, 300)
    ht.insert(5, 400)  # nadpisanie

    print(
        " search 5:", ht.search(5),
        "\n search 15:", ht.search(15),
        "\n search 5:", ht.search(5),
        "\n search 15:", ht.search(15),
        "\n search 25:", ht.search(25),
        "\n search 35:", ht.search(35),

        "\n delete 15:", ht.delete(15),
        "\n search 15:", ht.search(15)
    )

def test_hash_open():
    print("\n===== TEST_OPEN =====")
    ht = HashOpen(10)

    ht.insert(5, 100)
    ht.insert(15, 200)
    ht.insert(25, 300)
    ht.insert(5, 400)  # nadpisanie

    print(
        " search 5:", ht.search(5),
        "\n search 15:", ht.search(15),
        "\n search 25:", ht.search(25),
        "\n search 35:", ht.search(35),
        "\n delete 15:", ht.delete(15),
        "\n search 15:", ht.search(15),
    )
    ht.insert(35, 100)
    print(" search 35:", ht.search(35))


test_hash_chain()
test_hash_open()