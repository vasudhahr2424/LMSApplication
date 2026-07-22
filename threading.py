import threading
def task():
    print('Thread running for Suraj')
    thread=threading.Thread(target=task())
    print(f'Thread created: {thread.name}')