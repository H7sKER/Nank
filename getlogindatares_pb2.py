# -*- coding: utf-8 -*-
# Generated from getlogindatares.proto
"""Protocol buffer module with pure-Python stdlib fallback."""

try:
    from google.protobuf import descriptor as _descriptor
    from google.protobuf import descriptor_pool as _descriptor_pool
    from google.protobuf import symbol_database as _symbol_database
    from google.protobuf.internal import builder as _builder

    _sym_db = _symbol_database.Default()

    DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n\x15getlogindatares.proto\x12\x06\x63onfig\"\xc2\x06\n\x04Root\x12\r\n\x05\x61\x63\x63id\x18\x01 \x01(\x03\x12\x0f\n\x07\x66ield_2\x18\x02 \x01(\x05\x12\x0e\n\x06region\x18\x03 \x01(\t\x12\x0c\n\x04name\x18\x04 \x01(\t\x12\x0f\n\x07\x63reated\x18\x05 \x01(\x03\x12\x0f\n\x07\x66ield_6\x18\x06 \x01(\x05\x12\x0f\n\x07\x66ield_8\x18\x08 \x01(\x05\x12\r\n\x05tcpip\x18\x0e \x01(\t\x12\x10\n\x08\x66ield_15\x18\x0f \x01(\x05\x12\x0e\n\x06url_16\x18\x10 \x01(\t\x12#\n\x07regions\x18\x13 \x03(\x0b\x32\x12.config.RegionItem\x12\x10\n\x08\x66ield_23\x18\x17 \x01(\x03\x12\x16\n\x0eregion_code_24\x18\x18 \x01(\t\x12\x10\n\x08\x66ield_26\x18\x1a \x01(\x05\x12\x10\n\x08\x66ield_30\x18\x1e \x01(\x03\x12\x12\n\nmessage_ip\x18  \x01(\t\x12!\n\x08\x66ield_34\x18\" \x01(\x0b\x32\x0f.config.Field34\x12\x10\n\x08\x66ield_37\x18% \x01(\x05\x12\x0e\n\x06url_39\x18\' \x01(\t\x12\x12\n\ncountry_42\x18* \x01(\t\x12!\n\x08idc_list\x18, \x03(\x0b\x32\x0f.config.IdcItem\x12\x10\n\x08\x66ield_45\x18- \x01(\x03\x12!\n\x08\x66ield_48\x18\x30 \x01(\x0b\x32\x0f.config.Field48\x12\x10\n\x08\x66ield_51\x18\x33 \x01(\x05\x12!\n\x08\x66ield_52\x18\x34 \x01(\x0b\x32\x0f.config.Field52\x12\x14\n\x0c\x65ndpoints_62\x18> \x01(\t\x12!\n\x08\x66ield_63\x18? \x01(\x0b\x32\x0f.config.Field63\x12!\n\x08\x66ield_65\x18\x41 \x01(\x0b\x32\x0f.config.Field65\x12!\n\x08\x66ield_70\x18\x46 \x01(\x0b\x32\x0f.config.Field70\x12\x10\n\x08\x66ield_75\x18K \x01(\x05\x12\x10\n\x08\x66ield_77\x18M \x01(\x04\x12\x0e\n\x06url_79\x18O \x01(\t\x12\x10\n\x08\x66ield_84\x18T \x01(\x03\x12!\n\x08\x66ield_86\x18V \x01(\x0b\x32\x0f.config.Field86\x12\x0f\n\x07hash_88\x18X \x01(\t\x12\x10\n\x08\x66ield_89\x18Y \x01(\x03\x12\x0e\n\x06url_92\x18\\ \x01(\t\x12\x10\n\x08\x66ield_96\x18` \x01(\x05\"0\n\nRegionItem\x12\x0c\n\x04type\x18\x01 \x01(\x05\x12\x14\n\x0cstring_value\x18\x02 \x01(\t\"C\n\x07IdcItem\x12\x0e\n\x06region\x18\x01 \x01(\t\x12\x0b\n\x03idc\x18\x02 \x01(\t\x12\n\n\x02ip\x18\x03 \x01(\t\x12\x0f\n\x07\x63ountry\x18\x06 \x01(\t\"?\n\x07\x46ield34\x12\x0c\n\x04type\x18\x02 \x01(\x05\x12\r\n\x05start\x18\x03 \x01(\x03\x12\x0b\n\x03\x65nd\x18\x04 \x01(\x03\x12\n\n\x02id\x18\x05 \x01(\x03\"N\n\x07\x46ield48\x12$\n\x05inner\x18\x01 \x01(\x0b\x32\x15.config.Field48.Inner\x1a\x1d\n\x05Inner\x12\t\n\x01\x61\x18\x01 \x01(\x05\x12\t\n\x01\x62\x18\x02 \x01(\x05\"\t\n\x07\x46ield52\"\x98\x01\n\x07\x46ield63\x12\x0f\n\x07\x66ield_1\x18\x01 \x01(\x05\x12\x0c\n\x04host\x18\x02 \x01(\t\x12\n\n\x02id\x18\x03 \x01(\x03\x12\x0f\n\x07\x66ield_4\x18\x04 \x01(\x05\x12\x0f\n\x07\x66ield_5\x18\x05 \x01(\x05\x12\r\n\x05\x66lags\x18\x06 \x01(\t\x12\x0f\n\x07\x66ield_7\x18\x07 \x01(\x05\x12\x0f\n\x07\x66ield_8\x18\x08 \x01(\x05\x12\x0f\n\x07\x66ield_9\x18\t \x01(\x05\"\x1f\n\x07\x46ield65\x12\t\n\x01\x61\x18\x01 \x01(\x05\x12\t\n\x01\x62\x18\x02 \x01(\x05\"\t\n\x07\x46ield70\"\t\n\x07\x46ield86b\x06proto3')

    _globals = globals()
    _builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
    _builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'getlogindatares_pb2', _globals)
    if _descriptor._USE_C_DESCRIPTORS == False:
        DESCRIPTOR._options = None
        _globals['_ROOT']._serialized_start = 34
        _globals['_ROOT']._serialized_end = 868
        _globals['_REGIONITEM']._serialized_start = 870
        _globals['_REGIONITEM']._serialized_end = 918
        _globals['_IDCITEM']._serialized_start = 920
        _globals['_IDCITEM']._serialized_end = 987
        _globals['_FIELD34']._serialized_start = 989
        _globals['_FIELD34']._serialized_end = 1052
        _globals['_FIELD48']._serialized_start = 1054
        _globals['_FIELD48']._serialized_end = 1132
        _globals['_FIELD48_INNER']._serialized_start = 1103
        _globals['_FIELD48_INNER']._serialized_end = 1132
        _globals['_FIELD52']._serialized_start = 1134
        _globals['_FIELD52']._serialized_end = 1143
        _globals['_FIELD63']._serialized_start = 1146
        _globals['_FIELD63']._serialized_end = 1298
        _globals['_FIELD65']._serialized_start = 1300
        _globals['_FIELD65']._serialized_end = 1331
        _globals['_FIELD70']._serialized_start = 1333
        _globals['_FIELD70']._serialized_end = 1342
        _globals['_FIELD86']._serialized_start = 1344
        _globals['_FIELD86']._serialized_end = 1353
except ImportError:
    from ob55_compat import pb_decode_raw

    class Root:
        def __init__(self):
            self.accid = 0
            self.region = ""
            self.name = ""
            self.created = 0
            self.tcpip = ""
            self.url_16 = ""
            self.region_code_24 = ""
            self.message_ip = ""
            self.url_39 = ""
            self.country_42 = ""
            self.endpoints_62 = ""
            self.url_79 = ""
            self.hash_88 = ""
            self.url_92 = ""

        def ParseFromString(self, data: bytes):
            raw = pb_decode_raw(data)
            def get_int(num):
                vals = raw.get(num)
                return int(vals[-1][1]) if vals else 0
            def get_str(num):
                vals = raw.get(num)
                return bytes(vals[-1][1]).decode("utf-8", errors="replace") if vals else ""

            self.accid = get_int(1)
            self.region = get_str(3)
            self.name = get_str(4)
            self.created = get_int(5)
            self.tcpip = get_str(14)
            self.url_16 = get_str(16)
            self.region_code_24 = get_str(24)
            self.message_ip = get_str(32)
            self.url_39 = get_str(39)
            self.country_42 = get_str(42)
            self.endpoints_62 = get_str(62)
            self.url_79 = get_str(79)
            self.hash_88 = get_str(88)
            self.url_92 = get_str(92)
            return len(data)
