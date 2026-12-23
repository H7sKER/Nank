# -*- coding: utf-8 -*-
# Generated from MajorLoginReq.proto for OB55 (1.132.1)
"""Protocol buffer module with pure-Python stdlib fallback."""

try:
    from google.protobuf import descriptor as _descriptor
    from google.protobuf import descriptor_pool as _descriptor_pool
    from google.protobuf import symbol_database as _symbol_database
    from google.protobuf.internal import builder as _builder

    _sym_db = _symbol_database.Default()

    DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(
        b'\x0a\x13MajorLoginReq.proto\x22\x1c\x0a\x0aMemoryInfo\x12\x0e\x0a\x06hidden\x18\x0a \x01(\x05'
        b'\x22\xbf\x0c\x0a\x0aMajorLogin'
        b'\x12\x12\x0a\x0aevent_time\x18\x03 \x01(\x09'
        b'\x12\x11\x0a\x09game_name\x18\x04 \x01(\x09'
        b'\x12\x13\x0a\x0bplatform_id\x18\x05 \x01(\x05'
        b'\x12\x16\x0a\x0eclient_version\x18\x07 \x01(\x09'
        b'\x12\x17\x0a\x0fsystem_software\x18\x08 \x01(\x09'
        b'\x12\x17\x0a\x0fsystem_hardware\x18\x09 \x01(\x09'
        b'\x12\x18\x0a\x10telecom_operator\x18\x0a \x01(\x09'
        b'\x12\x14\x0a\x0cnetwork_type\x18\x0b \x01(\x09'
        b'\x12\x14\x0a\x0cscreen_width\x18\x0c \x01(\x0d'
        b'\x12\x15\x0a\x0dscreen_height\x18\x0d \x01(\x0d'
        b'\x12\x12\x0a\x0ascreen_dpi\x18\x0e \x01(\x09'
        b'\x12\x19\x0a\x11processor_details\x18\x0f \x01(\x09'
        b'\x12\x0e\x0a\x06memory\x18\x10 \x01(\x0d'
        b'\x12\x14\x0a\x0cgpu_renderer\x18\x11 \x01(\x09'
        b'\x12\x13\x0a\x0bgpu_version\x18\x12 \x01(\x09'
        b'\x12\x18\x0a\x10unique_device_id\x18\x13 \x01(\x09'
        b'\x12\x11\x0a\x09client_ip\x18\x14 \x01(\x09'
        b'\x12\x10\x0a\x08language\x18\x15 \x01(\x09'
        b'\x12\x0f\x0a\x07open_id\x18\x16 \x01(\x09'
        b'\x12\x14\x0a\x0copen_id_type\x18\x17 \x01(\x09'
        b'\x12\x13\x0a\x0bdevice_type\x18\x18 \x01(\x09'
        b'\x12\x14\x0a\x0cdevice_model\x18\x19 \x01(\x09'
        b'\x12\x14\x0a\x0caccess_token\x18\x1d \x01(\x09'
        b'\x12\x17\x0a\x0fplatform_sdk_id\x18\x1e \x01(\x05'
        b'\x12\x1a\x0a\x12network_operator_a\x18\x29 \x01(\x09'
        b'\x12\x16\x0a\x0enetwork_type_a\x18\x2a \x01(\x09'
        b'\x12\x1c\x0a\x14client_using_version\x18\x39 \x01(\x09'
        b'\x12\x1e\x0a\x16external_storage_total\x18\x3c \x01(\x05'
        b'\x12\x22\x0a\x1aexternal_storage_available\x18\x3d \x01(\x05'
        b'\x12\x1e\x0a\x16internal_storage_total\x18\x3e \x01(\x05'
        b'\x12\x22\x0a\x1ainternal_storage_available\x18\x3f \x01(\x05'
        b'\x12\x23\x0a\x1bgame_disk_storage_available\x18\x40 \x01(\x05'
        b'\x12\x1f\x0a\x17game_disk_storage_total\x18\x41 \x01(\x05'
        b'\x12\x25\x0a\x1dexternal_sdcard_avail_storage\x18\x42 \x01(\x05'
        b'\x12\x25\x0a\x1dexternal_sdcard_total_storage\x18\x43 \x01(\x05'
        b'\x12\x10\x0a\x08login_by\x18\x49 \x01(\x05'
        b'\x12\x14\x0a\x0clibrary_path\x18\x4a \x01(\x09'
        b'\x12\x12\x0a\x0areg_avatar\x18\x4c \x01(\x05'
        b'\x12\x15\x0a\x0dlibrary_token\x18\x4d \x01(\x09'
        b'\x12\x14\x0a\x0cchannel_type\x18\x4e \x01(\x05'
        b'\x12\x10\x0a\x08cpu_type\x18\x4f \x01(\x05'
        b'\x12\x18\x0a\x10cpu_architecture\x18\x51 \x01(\x09'
        b'\x12\x1b\x0a\x13client_version_code\x18\x53 \x01(\x09'
        b'\x12\x10\x0a\x08field_85\x18\x55 \x01(\x05'
        b'\x12\x14\x0a\x0cgraphics_api\x18\x56 \x01(\x09'
        b'\x12\x1d\x0a\x15supported_astc_bitset\x18\x57 \x01(\x0d'
        b'\x12\x1a\x0a\x12login_open_id_type\x18\x58 \x01(\x05'
        b'\x12\x18\x0a\x10analytics_detail\x18\x59 \x01(\x0c'
        b'\x12\x0c\x0a\x04city\x18\x5a \x01(\x09'
        b'\x12\x24\x0a\x10memory_available\x18\x5b \x01(\x0b\x32\x0aMemoryInfo'
        b'\x12\x14\x0a\x0cloading_time\x18\x5c \x01(\x0d'
        b'\x12\x17\x0a\x0frelease_channel\x18\x5d \x01(\x09'
        b'\x12\x12\x0a\x0aextra_info\x18\x5e \x01(\x09'
        b'\x12\x20\x0a\x18android_engine_init_flag\x18\x5f \x01(\x0d'
        b'\x12\x17\x0a\x0fextra_json_info\x18\x60 \x01(\x09'
        b'\x12\x0f\x0a\x07if_push\x18\x61 \x01(\x05'
        b'\x12\x0e\x0a\x06is_vpn\x18\x62 \x01(\x05'
        b'\x12\x1c\x0a\x14origin_platform_type\x18\x63 \x01(\x09'
        b'\x12\x1d\x0a\x15primary_platform_type\x18\x64 \x01(\x09'
        b'\x12\x11\x0a\x09field_102\x18\x66 \x01(\x0c'
        b'\x12\x11\x0a\x09field_103\x18\x67 \x01(\x05'
        b'\x12\x11\x0a\x09field_104\x18\x68 \x01(\x0d'
        b'\x12\x11\x0a\x09field_105\x18\x69 \x01(\x05'
        b'\x12\x18\x0a\x10ab_hotupdate_url\x18\x6a \x01(\x09'
        b'\x12\x11\x0a\x09field_107\x18\x6b \x01(\x09'
        b'b\x06proto3'
    )

    _globals = globals()
    _builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
    _builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'MajorLoginReq_pb2', _globals)
    if _descriptor._USE_C_DESCRIPTORS == False:
        DESCRIPTOR._options = None
        _globals['_MEMORYINFO']._serialized_start = 23
        _globals['_MEMORYINFO']._serialized_end = 51
        _globals['_MAJORLOGIN']._serialized_start = 54
        _globals['_MAJORLOGIN']._serialized_end = 1653
except ImportError:
    from ob55_compat import pb_encode_varint

    class MemoryInfo:
        def __init__(self):
            self.hidden = 0

        def SerializeToString(self) -> bytes:
            if not self.hidden:
                return b""
            return pb_encode_varint((10 << 3) | 0) + pb_encode_varint(int(self.hidden))

    class MajorLogin:
        _FIELDS = [
            (3, "event_time", "str", ""),
            (4, "game_name", "str", ""),
            (5, "platform_id", "int", 0),
            (7, "client_version", "str", ""),
            (8, "system_software", "str", ""),
            (9, "system_hardware", "str", ""),
            (10, "telecom_operator", "str", ""),
            (11, "network_type", "str", ""),
            (12, "screen_width", "int", 0),
            (13, "screen_height", "int", 0),
            (14, "screen_dpi", "str", ""),
            (15, "processor_details", "str", ""),
            (16, "memory", "int", 0),
            (17, "gpu_renderer", "str", ""),
            (18, "gpu_version", "str", ""),
            (19, "unique_device_id", "str", ""),
            (20, "client_ip", "str", ""),
            (21, "language", "str", ""),
            (22, "open_id", "str", ""),
            (23, "open_id_type", "str", ""),
            (24, "device_type", "str", ""),
            (25, "device_model", "str", ""),
            (29, "access_token", "str", ""),
            (30, "platform_sdk_id", "int", 0),
            (41, "network_operator_a", "str", ""),
            (42, "network_type_a", "str", ""),
            (57, "client_using_version", "str", ""),
            (60, "external_storage_total", "int", 0),
            (61, "external_storage_available", "int", 0),
            (62, "internal_storage_total", "int", 0),
            (63, "internal_storage_available", "int", 0),
            (64, "game_disk_storage_available", "int", 0),
            (65, "game_disk_storage_total", "int", 0),
            (66, "external_sdcard_avail_storage", "int", 0),
            (67, "external_sdcard_total_storage", "int", 0),
            (73, "login_by", "int", 0),
            (74, "library_path", "str", ""),
            (76, "reg_avatar", "int", 0),
            (77, "library_token", "str", ""),
            (78, "channel_type", "int", 0),
            (79, "cpu_type", "int", 0),
            (81, "cpu_architecture", "str", ""),
            (83, "client_version_code", "str", ""),
            (85, "field_85", "int", 0),
            (86, "graphics_api", "str", ""),
            (87, "supported_astc_bitset", "int", 0),
            (88, "login_open_id_type", "int", 0),
            (89, "analytics_detail", "bytes", b""),
            (90, "city", "str", ""),
            (91, "memory_available", "msg", None),
            (92, "loading_time", "int", 0),
            (93, "release_channel", "str", ""),
            (94, "extra_info", "str", ""),
            (95, "android_engine_init_flag", "int", 0),
            (96, "extra_json_info", "str", ""),
            (97, "if_push", "int", 0),
            (98, "is_vpn", "int", 0),
            (99, "origin_platform_type", "str", ""),
            (100, "primary_platform_type", "str", ""),
            (102, "field_102", "bytes", b""),
            (103, "field_103", "int", 0),
            (104, "field_104", "int", 0),
            (105, "field_105", "int", 0),
            (106, "ab_hotupdate_url", "str", ""),
            (107, "field_107", "str", ""),
        ]

        def __init__(self):
            for _, name, kind, default in self._FIELDS:
                setattr(self, name, MemoryInfo() if kind == "msg" else default)

        def SerializeToString(self) -> bytes:
            out = bytearray()
            for num, name, kind, _ in self._FIELDS:
                val = getattr(self, name)
                if kind == "int":
                    if val:
                        out.extend(pb_encode_varint((num << 3) | 0))
                        out.extend(pb_encode_varint(int(val)))
                elif kind == "str":
                    if val:
                        raw = val.encode("utf-8")
                        out.extend(pb_encode_varint((num << 3) | 2))
                        out.extend(pb_encode_varint(len(raw)))
                        out.extend(raw)
                elif kind == "bytes":
                    if val:
                        raw = bytes(val)
                        out.extend(pb_encode_varint((num << 3) | 2))
                        out.extend(pb_encode_varint(len(raw)))
                        out.extend(raw)
                elif kind == "msg":
                    sub = val.SerializeToString()
                    if sub:
                        out.extend(pb_encode_varint((num << 3) | 2))
                        out.extend(pb_encode_varint(len(sub)))
                        out.extend(sub)
            return bytes(out)
