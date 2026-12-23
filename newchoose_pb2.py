# -*- coding: utf-8 -*-
# Generated from newchoose.proto
"""Protocol buffer module with pure-Python stdlib fallback."""

try:
    from google.protobuf import descriptor as _descriptor
    from google.protobuf import descriptor_pool as _descriptor_pool
    from google.protobuf import symbol_database as _symbol_database
    from google.protobuf.internal import builder as _builder

    _sym_db = _symbol_database.Default()

    DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n\x0fnewchoose.proto\"#\n\x11\x43SChooseRegionReq\x12\x0e\n\x06region\x18\x01 \x01(\tb\x06proto3')

    _globals = globals()
    _builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
    _builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'newchoose_pb2', _globals)
    if _descriptor._USE_C_DESCRIPTORS == False:
        DESCRIPTOR._options = None
        _globals['_CSCHOOSEREGIONREQ']._serialized_start = 19
        _globals['_CSCHOOSEREGIONREQ']._serialized_end = 54
except ImportError:
    from ob55_compat import pb_encode_varint

    class CSChooseRegionReq:
        def __init__(self):
            self.region = ""

        def SerializeToString(self) -> bytes:
            if not self.region:
                return b""
            raw = self.region.encode("utf-8")
            return pb_encode_varint((1 << 3) | 2) + pb_encode_varint(len(raw)) + raw
