import queue
import time
import random

request_queue = queue.Queue()
request_id_counter = 0

def generate_request():
    global request_id_counter
    request_id_counter += 1
    request_data = f"Заявка #{request_id_counter}"
    print(f"Генерація: {request_data} додана до черги.")
    request_queue.put(request_data)

def process_request():
    if not request_queue.empty():
        current_request = request_queue.get()
        print(f"Обробка: {current_request} завершена.")
    else:
        print("Черга пуста. Немає заявок для обробки.")

def main():
    print("Система обробки заявок запущена. Натисніть Ctrl+C для виходу.")
    try:
        while True:
            if random.choice([True, False]):
                generate_request()
            
            process_request()
            
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nРобота системи завершена користувачем.")

if __name__ == "__main__":
    main()