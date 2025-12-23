def merge_sort_by_id(books):
    """Сортировка слиянием по ID"""
    if len(books) <= 1:
        return books
    
    mid = len(books) // 2
    left = merge_sort_by_id(books[:mid])
    right = merge_sort_by_id(books[mid:])
    
    return merge(left, right)

def merge(left, right):
    """Слияние двух отсортированных списков"""
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i].book_id <= right[j].book_id:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def quick_sort_by_rating(books):
    """Быстрая сортировка по рейтингу"""
    if len(books) <= 1:
        return books
    
    pivot = books[len(books) // 2]
    left = [book for book in books if book.rating < pivot.rating]
    middle = [book for book in books if book.rating == pivot.rating]
    right = [book for book in books if book.rating > pivot.rating]
    
    return quick_sort_by_rating(left) + middle + quick_sort_by_rating(right)

def heap_sort_by_year(books):
    """Пирамидальная сортировка по году"""
    def heapify(arr, n, i):
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2
        
        if left < n and arr[left].year > arr[largest].year:
            largest = left
        
        if right < n and arr[right].year > arr[largest].year:
            largest = right
        
        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            heapify(arr, n, largest)
    
    n = len(books)
    
    # Построение max-heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(books, n, i)
    
    # Извлечение элементов
    for i in range(n - 1, 0, -1):
        books[i], books[0] = books[0], books[i]
        heapify(books, i, 0)
    
    return books

def bubble_sort_by_year(books):
    """Сортировка пузырьком по году"""
    n = len(books)
    for i in range(n):
        for j in range(0, n - i - 1):
            if books[j].year > books[j + 1].year:
                books[j], books[j + 1] = books[j + 1], books[j]
    return books

def selection_sort_by_title(books):
    """Сортировка выбором по названию"""
    n = len(books)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if books[j].title < books[min_idx].title:
                min_idx = j
        books[i], books[min_idx] = books[min_idx], books[i]
    return books