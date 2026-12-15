import os
import socket
from threading import Thread
from time import sleep

HOST = "0.0.0.0"
PORT = 80


def get_local_ip():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        try:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
        except OSError:
            return "127.0.0.1"


def runserver():
    os.system(
        f'python manage.py runserver {HOST}:{PORT} --noreload'
    )


def launchchrome():
    sleep(3)

    ip = get_local_ip()
    url = f"http://{ip}:{PORT}"

    print(f"Application URL: {url}")

    os.system(f'start chrome "{url}"')


t1 = Thread(target=runserver)
t2 = Thread(target=launchchrome)

t1.start()
t2.start()

t1.join()
t2.join()