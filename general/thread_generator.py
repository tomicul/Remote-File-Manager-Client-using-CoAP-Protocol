from coap_protocol import CoAPPacket
import threading

class ThreadGenerator:
    @staticmethod
    def create_thread_and_start(target, packet: CoAPPacket, event: str):
        thread = threading.Thread(target=target, args=(packet, event))
        thread.start()