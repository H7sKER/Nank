import json
from ob55_compat import aes_cbc_encrypt

try:
    from protobuf_decoder.protobuf_decoder import Parser
except ImportError:
    Parser = None

key = b"Yg&tc%DEuh6%Zc^8"
iv = b"6oyZDr22E3ychjM%"


def parse_results(parsed_results):
    result_dict = {}
    for result in parsed_results:
        if result.wire_type == "varint":
            result_dict[int(result.field)] = result.data
        elif result.wire_type == "string" or result.wire_type == "bytes":
            result_dict[int(result.field)] = result.data
        elif result.wire_type == "length_delimited":
            nested_data = parse_results(result.data.results)
            result_dict[int(result.field)] = nested_data
    return result_dict


def zitado_get_proto(input_text):
    if Parser is None:
        return None
    try:
        parsed_results = Parser().parse(input_text)
        parsed_results_dict = parse_results(parsed_results)
        return json.dumps(parsed_results_dict)
    except Exception as e:
        print(f"error {e}")
        return None


def encrypt_packet(plain_text, key_bytes, iv_bytes):
    raw_bytes = bytes.fromhex(plain_text)
    return aes_cbc_encrypt(raw_bytes, key_bytes, iv_bytes).hex()


def dec_to_hex(ask):
    ask_result = hex(ask)
    final_result = str(ask_result)[2:]
    if len(final_result) == 1:
        return "0" + final_result
    return final_result


def encode_varint(number):
    if number < 0:
        raise ValueError("Number must be non-negative")
    encoded_bytes = []
    while True:
        byte = number & 0x7F
        number >>= 7
        if number:
            byte |= 0x80
        encoded_bytes.append(byte)
        if not number:
            break
    return bytes(encoded_bytes)


def create_varint_field(field_number, value):
    field_header = (field_number << 3) | 0
    return encode_varint(field_header) + encode_varint(value)


def create_length_delimited_field(field_number, value):
    field_header = (field_number << 3) | 2
    encoded_value = value.encode() if isinstance(value, str) else value
    return encode_varint(field_header) + encode_varint(len(encoded_value)) + encoded_value


def create_protobuf_packet(fields):
    packet = bytearray()
    for field, value in fields.items():
        if isinstance(value, dict):
            nested_packet = create_protobuf_packet(value)
            packet.extend(create_length_delimited_field(field, nested_packet))
        elif isinstance(value, list):
            for item in value:
                if isinstance(item, dict):
                    nested_packet = create_protobuf_packet(item)
                    packet.extend(create_length_delimited_field(field, nested_packet))
                elif isinstance(item, int):
                    packet.extend(create_varint_field(field, item))
                elif isinstance(item, (str, bytes)):
                    packet.extend(create_length_delimited_field(field, item))
        elif isinstance(value, int):
            packet.extend(create_varint_field(field, value))
        elif isinstance(value, (str, bytes)):
            packet.extend(create_length_delimited_field(field, value))
    return packet
