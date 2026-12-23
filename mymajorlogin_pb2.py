# -*- coding: utf-8 -*-
# Generated from mymajorlogin.proto
"""Protocol buffer module with pure-Python stdlib fallback."""

try:
    from google.protobuf import descriptor as _descriptor
    from google.protobuf import descriptor_pool as _descriptor_pool
    from google.protobuf import symbol_database as _symbol_database
    from google.protobuf.internal import builder as _builder

    _sym_db = _symbol_database.Default()

    DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n\x12mymajorlogin.proto\"\x98\x03\n\x07Request\x12\x12\n\naccount_id\x18\x01 \x01(\x03\x12\x0e\n\x06region\x18\x02 \x01(\t\x12\x13\n\x0block_region\x18\x03 \x01(\t\x12\x0f\n\x07\x63ountry\x18\x04 \x01(\t\x12\x13\n\x0b\x65nvironment\x18\x05 \x01(\t\x12\x11\n\tjwt_token\x18\x08 \x01(\t\x12\x17\n\x0ftimezone_offset\x18\t \x01(\x05\x12\x10\n\x08\x62\x61se_url\x18\n \x01(\t\x12\x16\n\x0e\x65mulator_score\x18\x0c \x01(\x05\x12$\n\remulator_info\x18\x0f \x01(\x0b\x32\r.EmulatorInfo\x12\x13\n\x0bserver_list\x18\x10 \x01(\t\x12\x0c\n\x04\x63ity\x18\x13 \x01(\t\x12\x10\n\x08language\x18\x14 \x01(\t\x12\x11\n\ttimestamp\x18\x15 \x01(\x03\x12\x16\n\x0e\x65ncryption_key\x18\x16 \x01(\x0c\x12\x15\n\rencryption_iv\x18\x17 \x01(\x0c\x12\x17\n\x0fserver_list_alt\x18\x18 \x01(\t\x12\"\n\x0c\x63lient_flags\x18\x19 \x01(\x0b\x32\x0c.ClientFlags\"#\n\x0c\x45mulatorInfo\x12\x13\n\x0bis_emulator\x18\x01 \x01(\x05\"]\n\x0b\x43lientFlags\x12\x0e\n\x06region\x18\x01 \x01(\t\x12\x0e\n\x06\x66lag_2\x18\x02 \x01(\x05\x12\x0e\n\x06\x66lag_5\x18\x05 \x01(\x05\x12\x0e\n\x06\x66lag_6\x18\x06 \x01(\x05\x12\x0e\n\x06\x66lag_7\x18\x07 \x01(\x05\x62\x06proto3')

    _globals = globals()
    _builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
    _builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'mymajorlogin_pb2', _globals)
    if _descriptor._USE_C_DESCRIPTORS == False:
        DESCRIPTOR._options = None
        _globals['_REQUEST']._serialized_start = 23
        _globals['_REQUEST']._serialized_end = 431
        _globals['_EMULATORINFO']._serialized_start = 433
        _globals['_EMULATORINFO']._serialized_end = 468
        _globals['_CLIENTFLAGS']._serialized_start = 470
        _globals['_CLIENTFLAGS']._serialized_end = 563
except ImportError:
    from ob55_compat import pb_decode_raw

    class EmulatorInfo:
        def __init__(self):
            self.is_emulator = 0

    class ClientFlags:
        def __init__(self):
            self.region = ""
            self.flag_2 = 0
            self.flag_5 = 0
            self.flag_6 = 0
            self.flag_7 = 0

    class Request:
        def __init__(self):
            self.account_id = 0
            self.region = ""
            self.lock_region = ""
            self.country = ""
            self.environment = ""
            self.jwt_token = ""
            self.timezone_offset = 0
            self.base_url = ""
            self.emulator_score = 0
            self.emulator_info = EmulatorInfo()
            self.server_list = ""
            self.city = ""
            self.language = ""
            self.timestamp = 0
            self.encryption_key = b""
            self.encryption_iv = b""
            self.server_list_alt = ""
            self.client_flags = ClientFlags()

        def ParseFromString(self, data: bytes):
            raw = pb_decode_raw(data)
            def get_int(num):
                vals = raw.get(num)
                return int(vals[-1][1]) if vals else 0
            def get_bytes(num):
                vals = raw.get(num)
                return bytes(vals[-1][1]) if vals else b""
            def get_str(num):
                b = get_bytes(num)
                return b.decode("utf-8", errors="replace") if b else ""

            self.account_id = get_int(1)
            self.region = get_str(2)
            self.lock_region = get_str(3)
            self.country = get_str(4)
            self.environment = get_str(5)
            self.jwt_token = get_str(8)
            self.timezone_offset = get_int(9)
            self.base_url = get_str(10)
            self.emulator_score = get_int(12)
            self.server_list = get_str(16)
            self.city = get_str(19)
            self.language = get_str(20)
            self.timestamp = get_int(21)
            self.encryption_key = get_bytes(22)
            self.encryption_iv = get_bytes(23)
            self.server_list_alt = get_str(24)
            return len(data)
