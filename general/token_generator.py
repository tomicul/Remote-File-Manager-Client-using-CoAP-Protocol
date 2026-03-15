import random

class tokenGenerator:
    def __init__(self):
        pass

    @staticmethod
    def generate(token_length: int):
        token = 0

        for i in range(token_length):
            token = (token << 8) + random.randint(0, 255)

        return str(token).encode('utf-8')