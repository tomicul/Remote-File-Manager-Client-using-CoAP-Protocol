import random
import os
from coap_protocol import CoAPPacket
from coap_codes import MessageTypes, MethodCodes
from token_generator import tokenGenerator
from tkinter import filedialog

class PacketGenerator:

    @staticmethod
    def GET(path: str, msg_type: MessageTypes = MessageTypes.CON, ) -> CoAPPacket:
        print(f"Executing GET request for {path}")

        payload = f'{path}|;'
        payload_bytes = payload.encode('utf-8')

        packet = CoAPPacket(
            msg_type=msg_type,
            tkl=2,
            code=MethodCodes.GET,
            msg_id=random.randint(0, 100),
            token=tokenGenerator.generate(2),
            payload=payload_bytes
        )
        return packet

    @staticmethod
    def DELETE(path: str, msg_type: MessageTypes = MessageTypes.CON) -> CoAPPacket:
        print(f"Executing DELETE request for {path}")
        payload = f'{path}|;'
        payload_bytes = payload.encode('utf-8')

        packet = CoAPPacket(
            msg_type=msg_type,
            tkl=2,
            code=MethodCodes.DELETE,
            msg_id=random.randint(0, 100),
            token=tokenGenerator.generate(2),
            payload=payload_bytes
        )
        return packet

    @staticmethod
    def MOVE(source_path: str, destination_path: str) -> CoAPPacket:
        print(f"Executing MOVE request from {source_path} to {destination_path}")

        payload = f"{source_path}~{destination_path}|;"
        payload_bytes = payload.encode('utf-8')

        packet = CoAPPacket(
            msg_type=MessageTypes.CON,
            tkl=2,
            code=MethodCodes.MOVE,
            msg_id=random.randint(0, 100),
            token=tokenGenerator.generate(2),
            payload=payload_bytes
        )
        return packet

    @staticmethod
    def DOWNLOAD(source_path: str) -> CoAPPacket:
        payload = f"{source_path}|;"
        payload_bytes = payload.encode('utf-8')
        print(f"Executing DOWNLOAD request")
        packet = CoAPPacket(
            msg_type=MessageTypes.CON,
            tkl=2,
            code=MethodCodes.GET,
            msg_id=random.randint(0, 100),
            token=tokenGenerator.generate(2),
            payload=payload_bytes
        )
        return packet

    @staticmethod
    def UPLOAD(new_path: str) -> CoAPPacket:
        file_path = filedialog.askopenfilename()
        file_name = os.path.basename(file_path)

        file = open(file_path, 'r')
        file_content = file.read()
        file.close()

        print(f"Executing UPLOAD request")
        payload = f"{new_path}/{file_name}|{file_content};"
        payload_bytes = payload.encode('utf-8')

        packet = CoAPPacket(
            msg_type=MessageTypes.CON,
            tkl=2,
            code=MethodCodes.UPLOAD,
            msg_id=random.randint(0, 100),
            token=tokenGenerator.generate(2),
            payload=payload_bytes
        )
        return packet
    
    @staticmethod
    def CREATE(new_path: str) -> CoAPPacket:
        payload = f"{new_path}|;"
        payload_bytes = payload.encode('utf-8')

        packet = CoAPPacket (
            msg_type=MessageTypes.CON,
            tkl=2,
            code=MethodCodes.POST,
            msg_id=random.randint(0, 100),
            token=tokenGenerator.generate(2),
            payload=payload_bytes
        )

        return packet