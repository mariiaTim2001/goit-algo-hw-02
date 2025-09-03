from queue import Queue
import time
import uuid

# Ініціалізація черги
queue = Queue() 

def generate_request():
    # Створення нової заявки
    request = f"Request-{uuid.uuid4()}"
    print(f"Generated: {request}")
    queue.put(request)

def process_request():
    # Обробка заявки з черги
    if not queue.empty():
        request = queue.get()
        print(f"Processed: {request}")
    else:
        print("Queue is empty")

# Головний цикл програми (варівант з взаємодією з користувачем)
while True:
    try:
        # Запитуємо користувача, чи хоче він продовжити або вийти
        user_input = input("Press 'Enter' to continue, or type 'q' and press 'Enter' to quit: ")
        
        if user_input.lower() == 'q':
            print("Exiting the program.")
            break
        
        generate_request()
        process_request()
        time.sleep(1)

    except KeyboardInterrupt:
        print("\nExiting the program.")
        break

# Варіант неперервного циклу без взаємодії з користувачем
# while True:
#     generate_request()
#     process_request()
#     time.sleep(1)
