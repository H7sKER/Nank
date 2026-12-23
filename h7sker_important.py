def dict_to_protobuf_bytes(data: dict) -> bytes:
    def encode_varint(n: int) -> bytes:
        buf = bytearray()
        while True:
            towrite = n & 0x7F
            n >>= 7
            if n:
                buf.append(towrite | 0x80)
            else:
                buf.append(towrite)
                break
        return bytes(buf)

    p = bytearray()
    for k, v in sorted(data.items(), key=lambda kv: int(kv[0])):
        f = int(k)
        if isinstance(v, int):
            p += encode_varint(f << 3) + encode_varint(v)
        elif isinstance(v, (str, bytes)):
            val = v.encode("utf-8") if isinstance(v, str) else v
            p += encode_varint((f << 3) | 2) + encode_varint(len(val)) + val
    return bytes(p)


def build_login_req(open_id: str, access_token: str, platform: str = "4", client_version: str = "1.132.1") -> bytes:
    data = {
        "7": client_version,
        "22": open_id,
        "29": access_token,
        "99": str(platform),
    }
    return dict_to_protobuf_bytes(data)


GARENA_COMMON_5001_DEVICE_ID = "FFD58FB4F76F648C2A5E21EBCFA3AAE81B4C9B7D97"
GARENA_COMMON_6674_Qq_WZK_ID = "0811100b18012205486f6e6f722a013930cc80868c023a0961726d36342d76386142004a2432383439663931312d376636662d343834302d386630652d326330656138366639343166522a4646443538464234463736463634384332413545323145424346413341414538314234433942374439375a05766f696365620842564c2d414e30306802720471636f6d180222027367"
GARENA_COMMON_6006_P_ICON = "0807100b18012205486f6e6f722a013930cc80868c023a0961726d36342d76386142004a2432383439663931312d376636662d343834302d386630652d326330656138366639343166522a4646443538464234463736463634384332413545323145424346413341414538314234433942374439375a05766f696365620842564c2d414e30306802720471636f6d"
