import socket
from general.coap_protocol import CoAPPacket
from general.coap_codes import MessageTypes, MethodCodes, ResponseCodes
from pydispatch import dispatcher
from general.token_list import add_token, remove_token


class CoAPClient:
    def __init__(self, server_ip="127.0.0.1", server_port=5683):
        self.server_ip = server_ip
        self.server_port = server_port
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.settimeout(5)

    def general_request(self, packet: CoAPPacket, event: str):
        final_message = packet.pack()
        self.sock.sendto(final_message, (self.server_ip, self.server_port))

        if packet.msg_type == MessageTypes.CON:
            add_token(int(packet.token.decode('utf-8')), packet.code)

            try:
                data_received, _ = self.sock.recvfrom(1024)
                print("Raspuns primit de la server:")
                response_packet = CoAPPacket.unpack(data_received)
                print(f"Payload primit: {response_packet.payload}")

                token = int(response_packet.token.decode('utf-8'))

                success_codes = [ResponseCodes.CONTENT, ResponseCodes.DELETED, ResponseCodes.CHANGED, ResponseCodes.CREATED, ResponseCodes.VALID]

                if response_packet and response_packet.code in success_codes:
                    payload = response_packet.payload.decode("utf-8")

                    if response_packet.code == ResponseCodes.CONTENT:
                        # parsing resp, received content
                        if "<" in payload and ">" in payload:
                            items = [res.strip('<>') for res in payload.split(',') if res]
                            dispatcher.send(signal='resource', sender=items, event=event)
                        else:
                            dispatcher.send(signal='resource', sender=payload, event=event)
                    else:
                        # success without content
                        success_message = ""
                        if response_packet.code == ResponseCodes.DELETED:
                            success_message = f"Succes: {payload}"
                        elif response_packet.code == ResponseCodes.CHANGED:
                            success_message = f"Succes: {payload}"
                        elif response_packet.code == ResponseCodes.CREATED:
                            success_message = f"Succes: {payload}"

                        dispatcher.send(signal='resource', sender=success_message, event='log')

                elif response_packet:
                    error_message = ""
                    if response_packet.code == ResponseCodes.NOT_FOUND:
                        error_message = "Not Found"
                    elif response_packet.code == ResponseCodes.METHOD_NOT_ALLOWED:
                        error_message = "Method Not Allowed"
                    dispatcher.send(signal='resource', sender=f"Eroare, cod: {response_packet.code}, {error_message}",event='log')
                else:
                    dispatcher.send(signal='resource', sender="Eroare, nu s-a primit raspuns de la server.", event='log')

                action = remove_token(token)
                if (action is not None):
                    self.do_action(action)

            except socket.timeout:
                dispatcher.send(signal='resource', sender="Eroare: Timeout la asteptarea raspunsului de la server.",
                                event='log')
            except Exception as e:
                dispatcher.send(signal='resource', sender=f"Eroare la comunicarea cu serverul: {e}", event='log')

    def do_action(self, action: MethodCodes):
        print(f"Action associated with token: {action.name}")
