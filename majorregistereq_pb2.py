# -*- coding: utf-8 -*-
# Generated from majorregistereq.proto
"""Protocol buffer module with pure-Python stdlib fallback."""

try:
    from google.protobuf import descriptor as _descriptor
    from google.protobuf import descriptor_pool as _descriptor_pool
    from google.protobuf import symbol_database as _symbol_database
    from google.protobuf.internal import builder as _builder

    _sym_db = _symbol_database.Default()

    DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n\x15majorregistereq.proto\"\xe1\x01\n\x12LoginOrSessionData\x12\x0c\n\x04name\x18\x01 \x01(\t\x12\x13\n\x0b\x61\x63\x63\x65sstomen\x18\x02 \x01(\t\x12\x0e\n\x06openid\x18\x03 \x01(\t\x12\x0c\n\x04xhar\x18\x05 \x01(\x03\x12\r\n\x05guest\x18\x06 \x01(\x05\x12\x10\n\x08unknown7\x18\x07 \x01(\x05\x12\x11\n\tunknown13\x18\r \x01(\x05\x12\x11\n\topenidenc\x18\x0e \x01(\x0c\x12\x0c\n\x04lang\x18\x0f \x01(\t\x12\x11\n\tunknown16\x18\x10 \x01(\x05\x12\x0f\n\x07version\x18\x14 \x01(\t\x12\x11\n\tunknown21\x18\x15 \x01(\x05\x62\x06proto3')

    _globals = globals()
    _builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
    _builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'majorregistereq_pb2', _globals)
    if _descriptor._USE_C_DESCRIPTORS == False:
        DESCRIPTOR._options = None
        _globals['_LOGINORSESSIONDATA']._serialized_start = 26
        _globals['_LOGINORSESSIONDATA']._serialized_end = 251
except ImportError:
    class LoginOrSessionData:
        def __init__(self):
            self.name = ""
            self.accesstomen = ""
            self.openid = ""
            self.xhar = 0
            self.guest = 0
            self.unknown7 = 0
            self.unknown13 = 0
            self.openidenc = b""
            self.lang = ""
            self.unknown16 = 0
            self.version = ""
            self.unknown21 = 0
