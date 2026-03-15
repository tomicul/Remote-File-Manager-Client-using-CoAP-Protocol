import struct


class CoAPPacket:
    def __init__(self, version = 1, msg_type = 0, tkl = 0, code = 0, msg_id = 0, token = b'', options = None, payload = b''):
        self.version = version
        self.msg_type = msg_type
        self.tkl = tkl
        self.code = code
        self.msg_id = msg_id
        self.token = token
        if options is not None:
            self.options = options
        else:
            self.options = []
        self.payload = payload

    def pack(self):
        self.tkl = len(self.token)
        if self.tkl > 8:
            raise ValueError("tkl cannot be greater than 8")

        first_byte = (self.version << 6) | (self.msg_type << 4) | self.tkl
        header = struct.pack("!BBH", first_byte, self.code, self.msg_id)
        header += self.token

        # modified Delta Encoding
        options_packed = b''
        last_option = 0

        for option_nr, option_val in self.options:
            delta = option_nr - last_option
            length = len(option_val)

            if delta > 12:
                print(f"delta > 12!")

            delta_byte = (delta << 4) | length
            options_packed += struct.pack("!B", delta_byte)
            options_packed += option_val
            last_option = option_nr


        message = header + options_packed
        if self.payload:
            message += b'\xFF' + self.payload
        return message

    @staticmethod
    def unpack(data):
        first_byte, code, msg_id = struct.unpack("!BBH", data[:4])
        version = (first_byte >> 6) & 0x03
        msg_type = (first_byte >> 4) & 0x03
        tkl = first_byte & 0x0F
        token = data[4 : 4+tkl]

        options_data = data[4+tkl:]

        start_payload = data.find(b'\xFF')
        if start_payload != -1:
            payload = data[start_payload + 1:]
            options_data = data[:start_payload]
        else:
            payload = b''


        options = []
        i = 0
        last_option = 0
        while i < len(options_data):
            delta_byte = options_data[i]
            delta = (delta_byte >> 4) & 0x0F
            length = delta_byte & 0x0F
            i += 1

            option_nr = last_option + delta
            option_val = options_data[i : i  +length]
            i += length
            options.append((option_nr, option_val))
            last_option = option_nr


        return CoAPPacket(version, msg_type, tkl, code, msg_id, token, options, payload)
