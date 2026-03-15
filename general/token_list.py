from coap_codes import MethodCodes

class TokenAndAction:
    def __init__(self, token: int, action: MethodCodes):
        self.token = token
        self.action = action

    def __eq__(self, other):
        return self.token == other.token

    def __str__(self):
        return f"Token: {self.token}, Action: {self.action}"


token_list = []


def add_token(token: int, action: MethodCodes):
    global token_list

    print(f"token de adaugat: {token}")
    token_and_action = TokenAndAction(token, action)
    token_list.append(token_and_action)
    show_tokens()


def remove_token(token: int) -> MethodCodes:
    global token_list

    try:
        print(f"token de scos: {token}")
        item = TokenAndAction(token, None)
        index_token = token_list.index(item)
        token_and_action = token_list[index_token]
        token_list.remove(item)
        show_tokens()

        return token_and_action.action

    except ValueError:
        return None


def show_tokens():
    global token_list
    for token_and_action in token_list:
        print(token_and_action)