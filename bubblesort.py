import random

def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    print(f"Trenne Array: {arr} -> Links: {left}, Mitte: {middle}, Rechts: {right}")
    return quicksort(left) + middle + quicksort(right)

# Generiere ein zufälliges Array mit 10 Elementen
arr = [random.randint(1, 100) for _ in range(10)]
print("Ursprüngliches Array:", arr)
print()

sorted_arr = quicksort(arr[:]) # Hier wird eine Kopie des Arrays erstellt

# Optional: Drucke die Sortierdauer
import time
start_time = time.time()
sorted_arr = quicksort(arr[:])
end_time = time.time()
print(f"Gesortiertes Array: {sorted_arr}")
print(f"Sortierung abgeschlossen in {end_time - start_time} Sekunden")
