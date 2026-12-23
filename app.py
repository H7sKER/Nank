import asyncio
import base64
import binascii
import hashlib
import ipaddress
import json
import os
import random
import re
import shutil
import socket
import ssl
import struct
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from urllib.parse import urlparse

from ob55_compat import aes_cbc_decrypt, aes_cbc_encrypt, http_get, http_post

LOGIN = "https://loginbp.ppmainecoonghj.com"
CLIENT = "https://clientbp.ppmainecoonghj.com"
INSPECT_URL = "https://ffmconnect.live.gop.garenanow.com/oauth/token/inspect"

KEY = bytes([89, 103, 38, 116, 99, 37, 68, 69, 117, 104, 54, 37, 90, 99, 94, 56])
IV = bytes([54, 111, 121, 90, 68, 114, 50, 50, 69, 51, 121, 99, 104, 106, 77, 37])

OB = "OB55"
VER = "1.132.13"
CLIENT_VERSION = VER
RELEASE_VERSION = OB
TAG_UJI = "7d03"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUSIC_FILE = "xxxzzzzz.ogg"
MEDIA_CACHE_DIR = os.path.join(tempfile.gettempdir(), "ob55_media_cache")
os.makedirs(MEDIA_CACHE_DIR, exist_ok=True)

ACCS_FILE = os.path.join(BASE_DIR, "accs.txt")
CREDS_FILE = os.path.join(BASE_DIR, "Insira_o_nome_do_arquivo.json")

CFONTS_COLORS = [
    "black", "red", "green", "yellow", "blue",
    "magenta", "cyan", "white", "gray", "system",
]
CFONTS_FONTS = [
    "console", "block", "simpleBlock", "simple", "3d",
    "simple3d", "chrome", "huge", "shade", "grid",
    "pallet", "tiny",
]

CS1 = "0200044B122D3B02010000000000000000000000000000E3172CED00"
C141 = b"2" + bytes([len(CS1)]) + CS1.encode() + b"00" * 3
C143 = bytes.fromhex(
    "7e585c521207074f5d030c5c545104570455070f0a555a085201095701025b560601545606010f07100802487d5c4043481e071f081a1709034c0757787500566b45627e7a6548407565577a700e7708627a047e7e041005447b5d655070547e437c607f76565675704e5877525b5a5b515662410a105f5c5a4c1e637f1c7147430b4f6c557778605b67416b50635850500056575e005a7606057005067e0c15060045455e56447a665a6672694b5046524b057b79427c715560577b575f0a120e4b470e631b536262186b0f73406359475343795c481d7918564b47790c13054d1d714b5d75451740515f7e586d414e40595a03000e654e0741507a091b084c6668777b1c4c676517505d6e7a4c4e7d7c791f5269057f42440207041005004d7e5c5977037d4a631f560255026b7a647e6b0007015503746353500e1a0048701a0153626506774f18065e0558610457421856007313771b60010b140745554d7f50477d68770662600646696876026242541c4a49037f74750a1204074f487402135059457f517b415266604a434506064e79004c5a7b4f700d14044a58454a5a7c5e5f5b764354425e1267735041537d6041180a6d694305"
)
C147 = bytes.fromhex("1d02474b420204030506171d677c716374687d5f557051565753")
C1411 = (
    b"\x03"
    + b"bbSQ69i8H3F5AdV2KyoVlWj2cgPtsEL3Pi8QcWkc/NJiGxtxXsmeZDDwFPKPbvd56sULGeaD3qha9S6hKIkIb3oXVAAFErlI76uU2p2AqNdJyaucxz1ba5ecHPCBohQR6E5Y1UzpsgpxutURpI8pbqY0tCpeL1bOT+F5UaysgFmTeoIalHxxEYPQx7OVJHElCV5el0vpIs98JSA3nB8FWin6ckz5Fd0sG4n2g0B7OUOvcreqilCT737xI24wPxLdidSr1AJ2MK0/m3ugV1iqzPXhttKyvfmMNVY8DoXBBUcYt3vpK7mgbnietrOqJIbJC3O4ygX6IWl/hkp+ngsjfeOZSornpzFnxM/kkqZgZjVOweXe61FRU6JsGSeTeY63kqA/mbCPfdwodSYJE2hXfVJofxRG1644gFPYRkCPUjJazd2l9WAh9kd86kYbjphbxwz55ciWvZ3sDJR11W96ezyxJPhJPD8FQoQVmno6BP4e7QI1xe+h35bkS1epZq6K6xUP5YtHFvqbhARMNQKUYYzXQWRFMNL1JgAeMJNO0+eCPL57+RXzRKtlgM/rVsIWhNw8Oo9SdP+7wsGrMK+HIOJaF1apAXNRQ9mCqxI="
)

REGION_TO_EXT = {
    "EUROPE": "eu",
    "VN": "vn",
    "SA": "sa",
    "BR": "br",
    "ID": "id",
    "TW": "tw",
    "TH": "th",
    "SG": "sg",
    "ME": "me",
    "IND": "in",
    "NA": "na",
    "LATAM": "la",
    "BD": "bd",
    "RU": "ru",
}

SESSION = {
    "status": "idle",
    "tag_uji": TAG_UJI,
    "open_id": "",
    "platform": "4",
    "account_id": None,
    "account_name": "",
    "region": "ID",
    "ext_region": "id",
    "timestamp": None,
    "jwt_token": None,
    "enc_key": None,
    "enc_iv": None,
    "major_login_url": f"{LOGIN}/MajorLogin",
    "get_login_data_url": f"{CLIENT}/GetLoginData",
    "tcp_ip": None,
    "tcp_port": None,
    "chat_ip": None,
    "chat_port": None,
    "region_id": None,
    "voice_candidates": [],
    "sdk_verify_domain": "ff.rtc.grtc.garenanow.com",
    "webrtc_ips": [],
    "opus_bitrate": 18000,
    "last_error": None,
    "encrypted_len": 0,
    "first_64_hex": "",
    "header_hex": "",
    "payload_hex": "",
    "logs": [],
}

AUDIO_LOCK = threading.RLock()
AUDIO_STATE = {
    "track_id": "",
    "title": "",
    "source_url": "",
    "ogg_path": "",
    "frames": [],
    "frame_count": 0,
    "duration_sec": 0.0,
    "revision": 0,
    "paused": False,
    "loop": True,
    "status": "idle",
    "error": "",
}

OW = None
CW = None
RX_BUF = b""
REGION_EVENT = None


def log_msg(msg: str):
    print(msg, flush=True)
    SESSION["logs"].append(f"[{time.strftime('%H:%M:%S')}] {msg}")
    if len(SESSION["logs"]) > 250:
        SESSION["logs"] = SESSION["logs"][-250:]


def random_banner(text: str):
    try:
        from cfonts import say
        c1 = random.choice(CFONTS_COLORS)
        c2 = random.choice(CFONTS_COLORS)
        while c2 == c1:
            c2 = random.choice(CFONTS_COLORS)
        font = random.choice(CFONTS_FONTS)
        try:
            say(text, colors=[c1, c2], font=font, align="center")
        except Exception:
            say(text, colors=[c1, c2], align="center")
        log_msg(f"[i] banner: font={font} colors={c1}/{c2}")
    except Exception:
        log_msg(f"=== {text} ===")


def decode_jwt_payload(tok: str) -> dict:
    try:
        import jwt
        return jwt.decode(tok, options={"verify_signature": False})
    except Exception:
        pass
    try:
        parts = tok.split(".")
        if len(parts) >= 2:
            seg = parts[1] + "=" * (-len(parts[1]) % 4)
            return json.loads(base64.urlsafe_b64decode(seg).decode("utf-8", "replace"))
    except Exception:
        pass
    return {}


class Codec:
    @staticmethod
    def varint(n):
        out = []
        while True:
            b = n & 0x7F
            n >>= 7
            if n:
                b |= 0x80
            out.append(b)
            if not n:
                break
        return bytes(out)

    @staticmethod
    def encode(fields):
        buf = bytearray()
        for f, v in fields.items():
            if isinstance(f, str):
                f = int(f)
            if isinstance(v, bool):
                buf += Codec.varint((f << 3) | 0) + Codec.varint(int(v))
            elif isinstance(v, int):
                buf += Codec.varint((f << 3) | 0) + Codec.varint(v)
            elif isinstance(v, dict):
                d = Codec.encode(v)
                buf += Codec.varint((f << 3) | 2) + Codec.varint(len(d)) + d
            elif isinstance(v, list):
                for item in v:
                    if isinstance(item, dict):
                        d = Codec.encode(item)
                        buf += Codec.varint((f << 3) | 2) + Codec.varint(len(d)) + d
                    elif isinstance(item, int):
                        buf += Codec.varint((f << 3) | 0) + Codec.varint(item)
                    elif isinstance(item, (str, bytes, bytearray)):
                        d = item.encode() if isinstance(item, str) else bytes(item)
                        buf += Codec.varint((f << 3) | 2) + Codec.varint(len(d)) + d
            elif isinstance(v, str):
                d = v.encode()
                buf += Codec.varint((f << 3) | 2) + Codec.varint(len(d)) + d
            elif isinstance(v, (bytes, bytearray)):
                d = bytes(v)
                buf += Codec.varint((f << 3) | 2) + Codec.varint(len(d)) + d
        return bytes(buf)

    @staticmethod
    def decode(blob):
        fields = {}
        i = 0
        n = len(blob)
        while i < n:
            try:
                key, i = Codec.readvarint(blob, i)
            except Exception:
                break
            fn, wt = key >> 3, key & 0x07
            if fn == 0:
                break
            try:
                if wt == 0:
                    val, i = Codec.readvarint(blob, i)
                elif wt == 2:
                    ln, i = Codec.readvarint(blob, i)
                    if i + ln > n:
                        break
                    val = blob[i : i + ln]
                    i += ln
                elif wt == 5:
                    if i + 4 > n:
                        break
                    val = blob[i : i + 4]
                    i += 4
                elif wt == 1:
                    if i + 8 > n:
                        break
                    val = blob[i : i + 8]
                    i += 8
                else:
                    break
            except Exception:
                break
            fields.setdefault(fn, []).append(val)
        return fields

    @staticmethod
    def readvarint(blob, i):
        res = 0
        sh = 0
        while i < len(blob):
            b = blob[i]
            i += 1
            res |= (b & 0x7F) << sh
            if not (b & 0x80):
                break
            sh += 7
            if sh > 70:
                break
        return res, i


class Crypto:
    @staticmethod
    def sslctx():
        c = ssl.create_default_context()
        c.check_hostname = False
        c.verify_mode = ssl.CERT_NONE
        return c

    @staticmethod
    def dec(data, key, iv):
        try:
            return aes_cbc_decrypt(data, key, iv)
        except Exception:
            return None

    @staticmethod
    def enc(hex_data, key, iv):
        key_b = bytes.fromhex(key) if isinstance(key, str) else key
        iv_b = bytes.fromhex(iv) if isinstance(iv, str) else iv
        return aes_cbc_encrypt(bytes.fromhex(hex_data), key_b, iv_b).hex()

    @staticmethod
    def packet(payload_hex, tag, key, iv):
        e = Crypto.enc(payload_hex, key, iv)
        ln = hex(len(e) // 2)[2:]
        return bytes.fromhex(tag + "0" * (6 - len(ln)) + ln + e)

    @staticmethod
    def pkt7319(acc_id, tok, ts, key, iv):
        key_b = bytes.fromhex(key) if isinstance(key, str) else key
        iv_b = bytes.fromhex(iv) if isinstance(iv, str) else iv
        e = aes_cbc_encrypt(tok.encode("utf-8"), key_b, iv_b)
        head = (
            bytes.fromhex(TAG_UJI)
            + int(acc_id).to_bytes(8, "big")
            + int(ts).to_bytes(4, "big")
            + b"\x00\x00\x00\x00"
            + len(e).to_bytes(4, "big")
        )
        return (head + e).hex()


class Net:
    @staticmethod
    async def oauth(u, p):
        url = "https://100067.connect.garena.com/api/v2/oauth/guest/token:grant"
        head = {
            "User-Agent": "GarenaMSDK/4.0.44(iPhone11,8;iOS 17.0.2;ar;MR;app 2.126.18 2019121229;)",
            "Content-Type": "application/json; charset=utf-8",
        }
        body = {
            "client_id": 100067,
            "client_secret": "2ee44819e9b4598845141067b281621874d0d5d7af9d8f7e00c1e54715b7d1e3",
            "client_type": 2,
            "device_id": "",
            "password": p,
            "response_type": "token",
            "uid": int(u) if str(u).isdigit() else u,
        }
        try:
            r = http_post(url, headers=head, data=json.dumps(body).encode("utf-8"), verify=False, timeout=15)
            if r.status_code != 200:
                log_msg(f"oauth status: {r.status_code}")
                return None
            return r.json().get("data", {})
        except Exception as e:
            log_msg(f"oauth error: {e}")
            return None

    @staticmethod
    def major(open_id, access_token):
        fields = {
            3: time.strftime("%Y-%m-%d %H:%M:%S"),
            4: "free fire",
            5: 1,
            7: VER,
            8: "Android OS 13 / API-33 (TP1A.220624.014/A225FXXU6DWE3)",
            9: "Handheld",
            10: "51010",
            11: "WIFI",
            12: 1280,
            13: 720,
            14: "320",
            15: "ARM64 FP ASIMD AES | 2000 | 8",
            16: 6551,
            17: "Mali-G610",
            18: "OpenGL ES 3.2 v1.g18p0-01eac0.2d5e200a1514bdef1a4909db66e37e28",
            19: "Google|546a8bef-40b0-44db-98ba-965406044501",
            20: "69.17.15.252",
            21: "en",
            22: open_id,
            23: "4",
            24: "Handheld",
            25: "samsung SM-A225F",
            26: "ID",
            29: access_token,
            30: 1,
            41: "51010",
            42: "WIFI",
            57: "7428b253defc164018c604a1ebbfebdf",
            60: 50782,
            61: 29504,
            62: 2507,
            64: 29632,
            65: 50782,
            66: 29632,
            67: 50782,
            73: 2,
            74: "/data/app/~~hzUFZXAQB1JVDRpwprzrIw==/com.dts.freefireth-lmAEglgUNX40c3FEs_U9-A==/lib/arm64",
            76: 1,
            77: "b8e0cd5e295eee42f5860d3c86e483dd|/data/app/~~hzUFZXAQB1JVDRpwprzrIw==/com.dts.freefireth-lmAEglgUNX40c3FEs_U9-A==/base.apk",
            78: 3,
            79: 2,
            81: "64",
            83: "2019121229",
            86: "OpenGLES2",
            87: 8191,
            88: 4,
            92: 15624,
            93: "android",
            94: "KqsHT4cXA+88EOILAZ9yv8YIgCIb0UQzdL+klMXf5O3/Zfl4LZ07GhGaImPXxb4yJbJNGR15IsiUxlElrkqcHTTDutlOKbczNjqdzDDv/Xb3ae0J",
            95: 111207,
            96: '{"cur_rate":null,"support_etc2":false}',
            97: 1,
            98: 1,
            99: "4",
            100: "4",
            102: "42044315570f080637",
            104: 99025,
            105: 1,
            106: "https://dl.gmc.freefiremobile.com/live/ABHotUpdates/|https://core-gmc.freefiremobile.com/live/ABHotUpdates/|9a9a493d643462570dc50320b28533d0",
            107: "1.725fe9a6f50148e4",
        }
        return aes_cbc_encrypt(Codec.encode(fields), KEY, IV)

    @staticmethod
    async def login(payload):
        url = f"{LOGIN}/MajorLogin"
        head = {
            "User-Agent": "UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
            "Accept": "*/*",
            "Accept-Encoding": "deflate, gzip",
            "X-GA-SV": str(int(time.time())),
            "Authorization": "Bearer",
            "X-GA": "v1 1",
            "ReleaseVersion": OB,
            "Content-Type": "application/x-www-form-urlencoded",
            "X-Unity-Version": "2018.4.12f1",
        }
        try:
            r = http_post(url, headers=head, data=payload, verify=False, timeout=15)
            log_msg(f"majorLogin status: {r.status_code}")
            return r.content if r.status_code == 200 else None
        except Exception as e:
            log_msg(f"majorLogin error: {e}")
            return None

    @staticmethod
    async def logindata(payload, tok, client_url=None):
        base = (client_url or CLIENT).rstrip("/")
        url = f"{base}/GetLoginData"
        host = urlparse(url).netloc or "clientbp.ppmainecoonghj.com"
        head = {
            "Host": host,
            "User-Agent": "UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
            "Accept": "*/*",
            "Accept-Encoding": "deflate, gzip",
            "X-GA-SV": str(int(time.time())),
            "Authorization": f"Bearer {tok}",
            "X-GA": "v1 1",
            "ReleaseVersion": OB,
            "Content-Type": "application/x-www-form-urlencoded",
            "X-Unity-Version": "2018.4.12f1",
        }
        try:
            r = http_post(url, headers=head, data=payload, verify=False, timeout=15)
            log_msg(f"getLoginData status: {r.status_code}")
            return r.content if r.status_code == 200 else None
        except Exception as e:
            log_msg(f"getLoginData error: {e}")
            return None


def parse_major(raw):
    for off in (0, 4, 8, 12, 16, 20, 24, 28, 32, 48, 64):
        blob = raw[off:]
        if len(blob) < 32:
            continue
        f = Codec.decode(blob)
        if 1 in f and 8 in f and 22 in f and 23 in f:
            return f
    return None


def parse_logindata_raw(raw, key, iv):
    for off in (0, 4, 8, 12, 16, 24, 32, 48, 64):
        blob = raw[off:]
        if len(blob) < 16:
            continue
        dec = Crypto.dec(blob, key, iv)
        if dec:
            f = Codec.decode(dec)
            if f and (14 in f or 32 in f or 4 in f):
                return f, dec
    for off in (0, 4, 8, 16, 32, 64):
        blob = raw[off:]
        f = Codec.decode(blob)
        if f and (14 in f or 32 in f or 4 in f):
            return f, blob
    return None, b""


def parse_logindata(raw, key, iv):
    f, _ = parse_logindata_raw(raw, key, iv)
    return f


def cry(data: bytes, m="e", k=None, i=None) -> bytes:
    key_bytes = k if k is not None else (binascii.unhexlify(SESSION["enc_key"]) if SESSION["enc_key"] else None)
    iv_bytes = i if i is not None else (binascii.unhexlify(SESSION["enc_iv"]) if SESSION["enc_iv"] else None)
    if not key_bytes or not iv_bytes:
        return data
    try:
        if m == "e":
            return aes_cbc_encrypt(data, key_bytes, iv_bytes)
        return aes_cbc_decrypt(data, key_bytes, iv_bytes)
    except Exception:
        return data


def _region_tag(region: str | None = None) -> str:
    r = str(region if region is not None else SESSION.get("region") or "ID").strip().lower()
    if r == "ind":
        return "0514"
    if r == "bd":
        return "0519"
    return "0515"


def GenJoinSquadsPacket(code, AES_KEY_HEX, AES_IV_HEX, region: str | None = None):
    R = str(region if region is not None else SESSION.get("region") or "ID").upper()
    Rb = 25 if R == "BD" else 20 if R == "IND" else 21
    F9 = {
        1: C141,
        2: 40,
        3: C143,
        4: "w\\Z]",
        6: 12,
        7: C147,
        8: VER,
        9: 6,
        10: 2,
        11: C1411,
    }
    F = {
        1: 4,
        2: {
            4: bytes.fromhex("01090a0b121619201d2729"),
            5: str(code),
            6: 6,
            8: 1,
            9: F9,
            11: [{1: "IDC1", 2: 99, 3: R}, {1: "IDC2", 2: 136, 3: R}],
            13: "en",
            16: bytes.fromhex("374f521955"),
            20: [
                {1: 3, 2: 360},
                {1: 4, 2: 391},
                {1: 5, 2: 156},
                {1: 29, 2: 204},
                {1: 22, 2: 118},
                {1: 14, 2: 139},
                {1: 21},
            ],
            27: {1: 2, 2: 4},
        },
    }
    key_b = bytes.fromhex(AES_KEY_HEX) if isinstance(AES_KEY_HEX, str) else AES_KEY_HEX
    iv_b = bytes.fromhex(AES_IV_HEX) if isinstance(AES_IV_HEX, str) else AES_IV_HEX
    P = Codec.encode(F)
    E = aes_cbc_encrypt(P, key_b, iv_b)
    return bytes([5, Rb]) + len(E).to_bytes(4, "big") + E


def leave_team(region: str | None = None):
    R = str(region if region is not None else SESSION.get("region") or "ID").upper()
    Rb = 25 if R == "BD" else 20 if R == "IND" else 21
    B = Codec.varint(7 << 3 | 0) + Codec.varint(1) + Codec.varint(2 << 3 | 2) + Codec.varint(0)
    E = aes_cbc_encrypt(B, bytes.fromhex(SESSION["enc_key"]), bytes.fromhex(SESSION["enc_iv"]))
    return bytes([0x05, Rb]) + len(E).to_bytes(4, "big") + E


def send_emote(target_uid, emote_id, region: str | None = None):
    F = {1: 21, 2: {1: 804266360, 2: 909000001, 5: {1: int(target_uid), 3: int(emote_id)}}}
    P = Codec.encode(F).hex()
    return Crypto.packet(P, _region_tag(region), SESSION["enc_key"], SESSION["enc_iv"])


def decode_varint(data, pos):
    result = shift = 0
    while pos < len(data):
        b = data[pos]
        result |= (b & 0x7F) << shift
        pos += 1
        if not (b & 0x80):
            return result, pos
        shift += 7
    return 0, pos


def encode_varint(n):
    return Codec.varint(n)


def decode_proto(data):
    res = {}
    pos = 0
    while pos < len(data):
        try:
            tag, pos = decode_varint(data, pos)
            if tag == 0:
                break
            field = tag >> 3
            wire = tag & 7
            key = str(field)
            if wire == 0:
                val, pos = decode_varint(data, pos)
            elif wire == 2:
                length, pos = decode_varint(data, pos)
                chunk = data[pos : pos + length]
                pos += length
                try:
                    s = chunk.decode("utf-8")
                    val = s if all(32 <= ord(c) <= 126 for c in s) else (decode_proto(chunk) or chunk.hex())
                except Exception:
                    val = decode_proto(chunk) or chunk.hex()
            elif wire == 5:
                val = data[pos : pos + 4].hex()
                pos += 4
            elif wire == 1:
                val = data[pos : pos + 8].hex()
                pos += 8
            else:
                pos += 1
                continue
            if key in res:
                if not isinstance(res[key], list):
                    res[key] = [res[key]]
                res[key].append(val)
            else:
                res[key] = val
        except Exception:
            break
    return res


def extract_region_id(proto):
    if not isinstance(proto, dict):
        return None
    if "17" in proto and isinstance(proto["17"], int):
        return proto["17"]
    field5 = proto.get("5")
    if isinstance(field5, dict):
        if "17" in field5 and isinstance(field5["17"], int):
            return field5["17"]
        for v in field5.values():
            if isinstance(v, dict) and "17" in v:
                return v["17"]

    def search(obj):
        if isinstance(obj, dict):
            for k, v in obj.items():
                if k == "17" and isinstance(v, int) and v > 100000:
                    return v
                found = search(v)
                if found:
                    return found
        elif isinstance(obj, list):
            for item in obj:
                found = search(item)
                if found:
                    return found
        return None

    return search(proto)


_VOICE_BASE_HEX = (
    "0a8e01"
    "0811100b180122"
    "04534f4e59"
    "2a013930cc80868c02"
    "3a0b61726d65616269"
    "2d763761"
    "4200"
    "4a2438323934386166322d313737392d346438372d613864352d356237363962376365623934"
    "522a464644353846423446373646363438433241354532314542434641334141453831423443394237443937"
    "5a05766f696365"
    "62075851"
    "2d42453432"
    "6802"
    "720471636f6d"
    "100b"
)
_VOICE_DEVICE_ID = "FFD58FB4F76F648C2A5E21EBCFA3AAE81B4C9B7D97"
_VOICE_CUSTOM_MAGIC = bytes.fromhex("feffffff04b50001")
_SDK_VERIFY_PAYLOAD = bytes.fromhex(
    "0a8e010800100b180122074f6e65506c75732a013930cc80868c023a0961726d3634"
    "2d76386142004a2439313864346563382d383733332d343930622d626334362d643132"
    "666139396337383238522a464644353846423446373646363438433241354532314542"
    "4346413341414538314234433942374439375a05766f69636562064e45323231316802"
    "720471636f6d12800160ad4251d2f821e2701e5e1d8b607d2b34dcb0c512300ac3e5839"
    "6155780dc64686b20d05581c038ae28539fc3bc21ced330e31721e18e6c626972829f"
    "6878cb8ec7d95f2f7391bd25f9d7296f09f56f9bc5bccabaf10f09b58c39dc02c08995"
    "d6abe727d93bcea4123da86ad42f6500fa68e74ddc2ed2cb7af0aadd22d2ec93180120"
    "063800"
)


def make_length_prefix(data: bytes) -> bytes:
    return struct.pack(">I", len(data)) + data


async def _read_voice_frame(reader: asyncio.StreamReader, timeout: float = 5.0) -> bytes:
    hdr = await asyncio.wait_for(reader.readexactly(4), timeout=timeout)
    ln = struct.unpack(">I", hdr)[0]
    if ln <= 0 or ln > 1048576:
        raise ValueError(f"invalid voice frame length: {ln}")
    return await asyncio.wait_for(reader.readexactly(ln), timeout=timeout)


def _try_read_string_field(data: bytes, pos: int, expected_field_num: int):
    if pos >= len(data):
        return None, pos
    tag_byte, p = decode_varint(data, pos)
    fn = tag_byte >> 3
    wt = tag_byte & 0x7
    if fn != expected_field_num or wt != 2 or p >= len(data):
        return None, pos
    length, p = decode_varint(data, p)
    if length <= 0 or p + length > len(data):
        return None, pos
    raw = data[p : p + length]
    try:
        return raw.decode("utf-8"), p + length
    except Exception:
        return None, pos


def _scan_idc_entries(data: bytes) -> list[dict]:
    entries = []
    seen_ipports = set()
    pos = 0
    while pos < len(data) - 6:
        if data[pos] != 0x0A:
            pos += 1
            continue
        region, p2 = _try_read_string_field(data, pos, 1)
        if region is None or not region.isalpha() or len(region) < 2:
            pos += 1
            continue
        idc_name, p3 = _try_read_string_field(data, p2, 2)
        if idc_name is None or len(idc_name) < 2:
            pos += 1
            continue
        ip_port, p4 = _try_read_string_field(data, p3, 3)
        if ip_port is None or ":" not in ip_port:
            pos += 1
            continue
        parts = ip_port.split(":")
        if len(parts) != 2 or not parts[1].isdigit():
            pos += 1
            continue
        if ip_port not in seen_ipports:
            seen_ipports.add(ip_port)
            entries.append({"region": region, "idc": idc_name, "ip_port": ip_port})
        pos = p4
    return entries


def _scan_field10_chunks(data: bytes, seen_offsets=None) -> list[bytes]:
    if seen_offsets is None:
        seen_offsets = set()
    results = []
    pos = 0
    while pos < len(data):
        if data[pos] != 0x52:
            pos += 1
            continue
        try:
            length, data_start = decode_varint(data, pos + 1)
        except Exception:
            pos += 1
            continue
        if length <= 0 or data_start + length > len(data):
            pos += 1
            continue
        chunk = data[data_start : data_start + length]
        end_pos = data_start + length
        abs_key = (pos, end_pos)
        if abs_key not in seen_offsets:
            seen_offsets.add(abs_key)
            results.append(chunk)
            results.extend(_scan_field10_chunks(chunk, seen_offsets))
        pos = end_pos
    return results


def _decode_idc_message(chunk: bytes):
    fields = {}
    pos = 0
    while pos < len(chunk):
        try:
            tag_byte, pos = decode_varint(chunk, pos)
            fn = tag_byte >> 3
            wt = tag_byte & 0x7
            if fn == 0 or wt not in (0, 1, 2, 5):
                break
            if wt == 0:
                val, pos = decode_varint(chunk, pos)
                fields[fn] = val
            elif wt == 2:
                length, pos = decode_varint(chunk, pos)
                raw_val = chunk[pos : pos + length]
                pos += length
                try:
                    fields[fn] = raw_val.decode("utf-8")
                except Exception:
                    fields[fn] = raw_val
            elif wt == 1:
                pos += 8
            elif wt == 5:
                pos += 4
        except Exception:
            break
    if 1 in fields and 2 in fields and 3 in fields:
        region = fields[1] if isinstance(fields[1], str) else None
        idc_name = fields[2] if isinstance(fields[2], str) else None
        ip_port = fields[3] if isinstance(fields[3], str) else None
        if region and idc_name and ip_port and ":" in ip_port:
            return {"region": region, "idc": idc_name, "ip_port": ip_port}
    return None


def _extract_webrtc_block(chunk: bytes):
    for marker in (b"ff.sdk.grtc", b"ff.rtc.grtc", b"ff.dr.grtc"):
        idx = chunk.find(marker)
        if idx != -1:
            break
    else:
        idx = chunk.find(b"garenanow")
        if idx == -1:
            return None
        while idx > 0 and chunk[idx - 1] in b"abcdefghijklmnopqrstuvwxyz0123456789.-":
            idx -= 1
    allowed = set(b"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.:-;,_/")
    end = idx
    while end < len(chunk) and chunk[end] in allowed:
        end += 1
    block_str = chunk[idx:end].decode("utf-8", errors="ignore")
    raw_parts = []
    for seg in block_str.split(";"):
        for sub in seg.split(","):
            p = sub.strip()
            if p:
                raw_parts.append(p)
    domains = [p for p in raw_parts if "garenanow" in p or "grtc" in p]

    def is_valid_ip(s):
        segs = s.split(".")
        return len(segs) == 4 and all(seg.isdigit() and 0 <= int(seg) <= 255 for seg in segs)

    ips = [p for p in raw_parts if p not in domains and is_valid_ip(p)]
    if not domains and not ips:
        return None
    return {"description": "WebRTC Config", "domains": domains, "ips": ips}


def extract_garena_voice_data(raw_bytes: bytes) -> dict:
    result = {"idc_servers": [], "webrtc": None}
    seen_ipports = set()
    webrtc_added = False
    for chunk in _scan_field10_chunks(raw_bytes):
        idc = _decode_idc_message(chunk)
        if idc is not None:
            if idc["ip_port"] not in seen_ipports:
                seen_ipports.add(idc["ip_port"])
                result["idc_servers"].append(idc)
            continue
        if not webrtc_added and (b"ff.rtc.grtc" in chunk or b"garenanow" in chunk):
            webrtc = _extract_webrtc_block(chunk)
            if webrtc:
                result["webrtc"] = webrtc
                webrtc_added = True
    if not result["idc_servers"]:
        for entry in _scan_idc_entries(raw_bytes):
            if entry["ip_port"] not in seen_ipports:
                seen_ipports.add(entry["ip_port"])
                result["idc_servers"].append(entry)
    return result


def build_voice_redirect(region_id: int, region_prefix: str, ext_region: str) -> bytes:
    region_str = f"{region_prefix}_{region_id}"
    field1 = (_VOICE_DEVICE_ID + region_str).encode()
    base = bytes.fromhex(_VOICE_BASE_HEX)
    inner = bytearray(base[3 : 3 + 142])
    inner[1] = 0x11
    ext_b = ext_region.encode()
    payload = bytearray()
    payload.append(0x0A)
    payload.append(len(field1))
    payload.extend(field1)
    payload.append(0x12)
    payload.append(0x8E)
    payload.append(0x01)
    payload.extend(inner)
    payload.append(0x18)
    payload.append(0x02)
    payload.append(0x22)
    payload.append(len(ext_b))
    payload.extend(ext_b)
    return make_length_prefix(bytes(payload))


def build_voice_auth(uid: str, region_id: int, region_prefix: str) -> bytes:
    base = bytearray(bytes.fromhex(_VOICE_BASE_HEX))
    base[4] = 0x07
    region_str = f"{region_prefix}_{region_id}"
    field2_str = (_VOICE_DEVICE_ID + region_str).encode()
    uid_b = str(uid).encode()
    field2_len = len(field2_str)
    field2_len_varint = (
        bytes([field2_len])
        if field2_len < 128
        else bytes([0x80 | (field2_len & 0x7F), field2_len >> 7])
    )
    payload = (
        bytes(base)
        + b"\x12"
        + field2_len_varint
        + field2_str
        + bytes.fromhex("2005280130d008380040005001")
        + b"\x5a"
        + bytes([len(uid_b)])
        + uid_b
        + bytes.fromhex("60007000800101")
    )
    return make_length_prefix(payload)


def build_voice_custom(
    uid: str,
    region_id: int,
    mcu_ip: str,
    region_prefix: str,
    uuid: str = "f687ba460e-9b6b8bc39",
    device_id: str = "F76F648CCFA3AAE897",
) -> bytes:
    uid_last3 = str(uid).zfill(11)[-3:].encode()
    region_str = f"{region_prefix}_{region_id}".encode()
    ts = int(time.time()) & 0xFFFFFFFF
    pkt = bytearray()
    pkt.extend(_VOICE_CUSTOM_MAGIC)
    pkt.extend(b"\x00\x24")
    pkt.extend(uuid.encode())
    pkt.append(0)
    pkt.extend(b"\x00\x2a")
    pkt.extend(device_id.encode())
    pkt.append(0)
    pkt.extend(b"\x00\x1a")
    pkt.extend(region_str)
    pkt.append(0)
    pkt.extend(b"\x00\x0b")
    pkt.extend(uid_last3)
    pkt.extend(b"\x00\x00\x00\x00")
    pkt.extend(b"\x28\x2e\x30\x00")
    pkt.append(0x07)
    pkt.extend(b"0.0.0.0\x00")
    pkt.append(0x0D)
    pkt.extend(mcu_ip.encode())
    pkt.append(0)
    pkt.extend(b"\x17\x76")
    pkt.extend(struct.pack(">I", ts))
    pkt.extend(b"\x00\x00\x00\x00")
    return make_length_prefix(bytes(pkt))


def build_voice_ping(session_id: int = 0x0B) -> bytes:
    base = bytearray(bytes.fromhex(_VOICE_BASE_HEX))
    base[4] = 0x09
    base_bytes = bytes(base[:-2])
    payload = base_bytes + b"\x10" + Codec.varint(int(session_id))
    return make_length_prefix(payload)


async def fetch_dynamic_redirect_targets() -> list[tuple[str, int]]:
    domain = (SESSION.get("sdk_verify_domain") or "ff.rtc.grtc.garenanow.com").strip()
    sdk_url = f"https://{domain}/sdk/sdk_verify"
    targets: list[tuple[str, int]] = []
    seen = set()

    def _parse_sdk_response(data: bytes):
        if len(data) < 4:
            return
        vproto = decode_proto(data)
        f5 = vproto.get("5")
        cands = f5 if isinstance(f5, list) else ([f5] if f5 else [])
        for r in cands:
            if isinstance(r, str):
                continue
            if isinstance(r, bytes):
                r = decode_proto(r)
            if isinstance(r, dict):
                rip = r.get("1")
                rport = r.get("2")
                if isinstance(rip, str) and "." in rip and rport:
                    pair = (rip, int(rport))
                    if pair not in seen:
                        seen.add(pair)
                        targets.append(pair)
        if not targets:
            m_ip = re.search(rb"(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})", data)
            m_port = re.search(rb"\x10([\x80-\xff]?.)", data[data.find(b"\x0a\x0d") + 15 :] if b"\x0a\x0d" in data else b"")
            if m_ip:
                rip = m_ip.group(1).decode()
                rport = 6674
                if m_port:
                    pb = m_port.group(1)
                    if len(pb) == 1:
                        rport = pb[0]
                    elif len(pb) == 2 and pb[0] & 0x80:
                        rport = (pb[0] & 0x7F) | (pb[1] << 7)
                pair = (rip, int(rport))
                if pair not in seen:
                    seen.add(pair)
                    targets.append(pair)
        m_opus = re.search(rb"OPUS_BITRATE[\x00-\x20]{0,8}(\d{4,6})", data)
        if m_opus:
            brate = int(m_opus.group(1).decode())
            if 8000 <= brate <= 64000:
                SESSION["opus_bitrate"] = brate
                log_msg(f"[voz] OPUS_BITRATE do servidor: {brate}")

    # Step 1A: HTTPS SDK verify against account's WebRTC domain
    try:
        hdrs = {
            "Host": domain,
            "Accept": "*/*",
            "Accept-Encoding": "identity",
            "Content-Type": "application/x-www-form-urlencoded",
            "Content-Length": str(len(_SDK_VERIFY_PAYLOAD)),
        }
        loop = asyncio.get_running_loop()
        resp = await loop.run_in_executor(
            None,
            lambda: http_post(sdk_url, headers=hdrs, data=_SDK_VERIFY_PAYLOAD, verify=False, timeout=8),
        )
        log_msg(f"[voz] SDK verify HTTPS ({domain}): status={resp.status_code} len={len(resp.content)}")
        if resp.status_code == 200 and len(resp.content) > 4:
            _parse_sdk_response(resp.content)
    except Exception as e:
        log_msg(f"[voz] SDK verify HTTPS falhou ({domain}): {e}")

    # Step 1B: Dynamic DNS + account WebRTC IPs on TCP 8012 (NO hardcoded IPs)
    if not targets:
        loop = asyncio.get_running_loop()
        dns_ips: list[str] = []
        try:
            infos = await loop.run_in_executor(None, lambda: socket.getaddrinfo(domain, 8012, socket.AF_INET))
            dns_ips = list(dict.fromkeys(info[4][0] for info in infos))
        except Exception as e:
            log_msg(f"[voz] DNS falhou para {domain}: {e}")
        for wip in SESSION.get("webrtc_ips") or []:
            if wip not in dns_ips:
                dns_ips.append(wip)
        tcp_pkt = make_length_prefix(_SDK_VERIFY_PAYLOAD)
        for tip in dns_ips:
            try:
                tr, tw = await asyncio.wait_for(asyncio.open_connection(tip, 8012), timeout=5.0)
                tw.write(tcp_pkt)
                await tw.drain()
                tbody = b""
                try:
                    chunk = await asyncio.wait_for(tr.read(65536), timeout=6.0)
                    if chunk:
                        tbody = chunk
                        while True:
                            try:
                                more = await asyncio.wait_for(tr.read(65536), timeout=1.5)
                                if not more:
                                    break
                                tbody += more
                            except asyncio.TimeoutError:
                                break
                except asyncio.TimeoutError:
                    pass
                try:
                    tw.close()
                except Exception:
                    pass
                if tbody:
                    log_msg(f"[voz] SDK verify TCP {tip}:8012 RX {len(tbody)}B")
                    _parse_sdk_response(tbody[4:] if len(tbody) > 4 else tbody)
                    if targets:
                        break
            except Exception as te:
                log_msg(f"[voz] SDK verify TCP {tip}:8012 falhou: {te}")

    # Append dynamic IDC servers extracted from this account's GetLoginData
    for pair in SESSION.get("voice_candidates") or []:
        if pair not in seen:
            seen.add(pair)
            targets.append(pair)

    return targets


def resolve_music_file(music_file: str = MUSIC_FILE) -> str:
    candidates = [
        music_file,
        os.path.join(BASE_DIR, os.path.basename(music_file)),
    ]
    for path in candidates:
        if path and os.path.isfile(path):
            return path
    for folder in (os.getcwd(), BASE_DIR):
        try:
            for name in sorted(os.listdir(folder)):
                if name.lower().endswith(".ogg"):
                    full = os.path.join(folder, name)
                    if os.path.isfile(full):
                        return full
        except Exception:
            pass
    return music_file


def parse_ogg_opus_frames(file_path: str):
    with open(file_path, "rb") as f:
        data = f.read()
    frames = []
    pos = 0
    while pos < len(data) - 27:
        if data[pos : pos + 4] != b"OggS":
            pos += 1
            continue
        n_segments = data[pos + 26]
        header_size = 27 + n_segments
        if pos + header_size > len(data):
            break
        seg_table = data[pos + 27 : pos + header_size]
        page_size = sum(seg_table)
        page_data = data[pos + header_size : pos + header_size + page_size]
        if page_data[:8] in (b"OpusHead", b"OpusTags"):
            pos += header_size + page_size
            continue
        offset = 0
        for seg_size in seg_table:
            frame = page_data[offset : offset + seg_size]
            if len(frame) > 3:
                frames.append(frame)
            offset += seg_size
        pos += header_size + page_size
    return frames


def normalize_opus_frames(raw_frames: list[bytes]) -> list[bytes]:
    if not raw_frames:
        return []
    has_48_style = sum(1 for f in raw_frames if f and f[0] in (0x48, 0x4B)) > (len(raw_frames) * 0.25)
    converted = []
    for f in raw_frames:
        if not f:
            continue
        if has_48_style and f[0] == 0x78:
            continue
        if f[0] == 0x4B and len(f) > 2 and (f[1] & 0x3F) == 1:
            has_pad = bool(f[1] & 0x40)
            if not has_pad:
                converted.append(bytes([0x48]) + f[2:])
                continue
            idx = 2
            pad_len = 0
            while idx < len(f):
                val = f[idx]
                idx += 1
                if val == 255:
                    pad_len += 254
                else:
                    pad_len += val
                    break
            end_idx = len(f) - pad_len
            if idx < end_idx:
                converted.append(bytes([0x48]) + f[idx:end_idx])
                continue
        converted.append(f)
    return converted if converted else raw_frames


def _is_16khz_opus_frames(frames: list[bytes]) -> bool:
    if not frames:
        return False
    count_48 = sum(1 for f in frames if f and f[0] in (0x48, 0x4B))
    return count_48 >= (len(frames) * 0.8)


def _find_ffmpeg() -> str | None:
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    for base in (BASE_DIR, os.getcwd()):
        for rel in ("ffmpeg", "ffmpeg.exe", os.path.join("bin", "ffmpeg"), os.path.join("bin", "ffmpeg.exe"), os.path.join("ffmpeg", "ffmpeg.exe")):
            cand = os.path.join(base, rel)
            if os.path.isfile(cand):
                return cand
    try:
        import imageio_ffmpeg
        cand = imageio_ffmpeg.get_ffmpeg_exe()
        if cand and os.path.isfile(cand):
            return cand
    except Exception:
        pass
    return None


def _find_opusenc() -> str | None:
    exe = shutil.which("opusenc")
    if exe:
        return exe
    for base in (BASE_DIR, os.getcwd()):
        for rel in ("opusenc", "opusenc.exe", os.path.join("bin", "opusenc.exe"), os.path.join("opus", "opusenc.exe")):
            cand = os.path.join(base, rel)
            if os.path.isfile(cand):
                return cand
    return None


def _transcode_with_pyav(src: str, out_ogg: str, bitrate: int) -> bool:
    try:
        import av
    except Exception:
        return False
    tmp_ogg = out_ogg + ".part.ogg"
    with av.open(src) as in_container:
        in_audio = next((s for s in in_container.streams if s.type == "audio"), None)
        if in_audio is None:
            raise RuntimeError("Nenhuma faixa de áudio encontrada")
        resampler = av.AudioResampler(format="s16", layout="mono", rate=16000)
        with av.open(tmp_ogg, mode="w", format="ogg") as out_container:
            out_stream = out_container.add_stream("libopus", rate=16000)
            out_stream.layout = "mono"
            out_stream.bit_rate = bitrate
            for frame in in_container.decode(in_audio):
                for resampled in resampler.resample(frame):
                    for pkt in out_stream.encode(resampled):
                        out_container.mux(pkt)
            for pkt in out_stream.encode(None):
                out_container.mux(pkt)
    os.replace(tmp_ogg, out_ogg)
    return True


def _transcode_to_16k_opus_ogg(src: str, cache_key_src: str, is_remote: bool = False) -> tuple[str, list[bytes]]:
    bitrate = max(8000, min(64000, int(SESSION.get("opus_bitrate") or 18000)))
    key = hashlib.sha1(f"{cache_key_src}:16k:{bitrate}".encode("utf-8")).hexdigest()[:16]
    out_ogg = os.path.join(MEDIA_CACHE_DIR, f"{key}.ogg")

    if os.path.isfile(out_ogg) and os.path.getsize(out_ogg) > 256:
        frames = parse_ogg_opus_frames(out_ogg)
        if frames and _is_16khz_opus_frames(frames):
            return out_ogg, frames

    if is_remote:
        ok, err = _is_safe_public_url(src)
        if not ok:
            raise ValueError(err)

    os.makedirs(MEDIA_CACHE_DIR, exist_ok=True)
    ffmpeg_bin = _find_ffmpeg()
    opusenc_bin = _find_opusenc()
    tmp_ogg = out_ogg + ".part.ogg"
    last_err = ""

    if ffmpeg_bin:
        in_opts = ["-reconnect", "1", "-reconnect_streamed", "1", "-reconnect_delay_max", "2"] if is_remote else []
        attempts = [
            ["-c:a", "libopus", "-ar", "16000", "-ac", "1", "-frame_duration", "20", "-b:a", f"{bitrate // 1000}k", "-vbr", "off", "-application", "voip", "-f", "ogg", tmp_ogg],
            ["-c:a", "libopus", "-ar", "16000", "-ac", "1", "-b:a", f"{bitrate // 1000}k", "-application", "voip", "-f", "ogg", tmp_ogg],
        ]
        for enc_args in attempts:
            cmd = [ffmpeg_bin, "-y", "-loglevel", "error", *in_opts, "-i", src, "-vn", *enc_args]
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
            if proc.returncode == 0 and os.path.isfile(tmp_ogg) and os.path.getsize(tmp_ogg) > 256:
                os.replace(tmp_ogg, out_ogg)
                frames = parse_ogg_opus_frames(out_ogg)
                if frames:
                    return out_ogg, frames
            last_err = (proc.stderr or f"ffmpeg exit {proc.returncode}").strip()

        if opusenc_bin:
            tmp_wav = out_ogg + ".part.wav"
            try:
                p_wav = subprocess.run(
                    [ffmpeg_bin, "-y", "-loglevel", "error", *in_opts, "-i", src, "-vn", "-ar", "16000", "-ac", "1", tmp_wav],
                    capture_output=True,
                    text=True,
                    timeout=180,
                )
                if p_wav.returncode == 0 and os.path.isfile(tmp_wav):
                    p_enc = subprocess.run(
                        [opusenc_bin, "--speech", "--bitrate", str(max(8, bitrate // 1000)), "--hard-cbr", "--framesize", "20", "--quiet", tmp_wav, tmp_ogg],
                        capture_output=True,
                        text=True,
                        timeout=180,
                    )
                    if p_enc.returncode == 0 and os.path.isfile(tmp_ogg):
                        os.replace(tmp_ogg, out_ogg)
                        frames = parse_ogg_opus_frames(out_ogg)
                        if frames:
                            return out_ogg, frames
                    last_err = (p_enc.stderr or last_err).strip()
            finally:
                try:
                    if os.path.exists(tmp_wav):
                        os.unlink(tmp_wav)
                except Exception:
                    pass

    if not is_remote and _transcode_with_pyav(src, out_ogg, bitrate):
        frames = parse_ogg_opus_frames(out_ogg)
        if frames:
            return out_ogg, frames

    if not ffmpeg_bin:
        raise RuntimeError("ffmpeg não encontrado (instale ffmpeg ou 'pip install imageio-ffmpeg')")
    raise RuntimeError(f"falha na conversão Opus 16kHz: {last_err or 'nenhum frame gerado'}")


def set_active_audio_frames(
    frames: list[bytes],
    *,
    track_id: str = "",
    title: str = "",
    source_url: str = "",
    ogg_path: str = "",
    duration_sec: float | None = None,
    error: str = "",
):
    norm = normalize_opus_frames(frames)
    dur = float(duration_sec) if duration_sec else round(len(norm) * 0.02, 1)
    with AUDIO_LOCK:
        AUDIO_STATE["track_id"] = track_id or hashlib.sha1((title or ogg_path or "track").encode()).hexdigest()[:12]
        AUDIO_STATE["title"] = title or os.path.basename(ogg_path) or "Audio Track"
        AUDIO_STATE["source_url"] = source_url
        AUDIO_STATE["ogg_path"] = ogg_path
        AUDIO_STATE["frames"] = norm
        AUDIO_STATE["frame_count"] = len(norm)
        AUDIO_STATE["duration_sec"] = dur
        AUDIO_STATE["paused"] = False
        AUDIO_STATE["status"] = "ready"
        AUDIO_STATE["error"] = error
        AUDIO_STATE["revision"] += 1
        return AUDIO_STATE["revision"]


def ensure_default_audio_loaded():
    with AUDIO_LOCK:
        if AUDIO_STATE["frames"] and (
            AUDIO_STATE["track_id"] != "local_default" or _is_16khz_opus_frames(AUDIO_STATE["frames"])
        ):
            return True
    resolved_path = resolve_music_file(MUSIC_FILE)
    if resolved_path and os.path.isfile(resolved_path):
        try:
            raw_frames = parse_ogg_opus_frames(resolved_path)
            ogg_path = resolved_path
            transcode_err = ""
            if raw_frames and not _is_16khz_opus_frames(raw_frames):
                try:
                    mtime = os.path.getmtime(resolved_path)
                    ogg_path, raw_frames = _transcode_to_16k_opus_ogg(
                        resolved_path,
                        f"local_default:{resolved_path}:{mtime}",
                        is_remote=False,
                    )
                    log_msg(f"[Música] '{os.path.basename(resolved_path)}' convertido para Opus 16kHz mono CBR")
                except Exception as te:
                    transcode_err = str(te)
                    log_msg(f"[Música] aviso transcodificação padrão: {te}")
            if raw_frames:
                set_active_audio_frames(
                    raw_frames,
                    track_id="local_default",
                    title=os.path.basename(resolved_path),
                    ogg_path=ogg_path,
                    error=transcode_err,
                )
                return True
        except Exception as e:
            log_msg(f"[Música] erro arquivo padrão: {e}")
    return False


def _is_safe_public_url(raw_url: str) -> tuple[bool, str]:
    try:
        parsed = urlparse(raw_url.strip())
    except Exception:
        return False, "Invalid URL"
    if parsed.scheme not in ("http", "https"):
        return False, "Only http:// and https:// URLs are allowed"
    host = (parsed.hostname or "").strip().lower()
    if not host or host in ("localhost", "127.0.0.1", "::1", "0.0.0.0"):
        return False, "Blocked local hostname"
    try:
        infos = socket.getaddrinfo(host, parsed.port or (443 if parsed.scheme == "https" else 80), type=socket.SOCK_STREAM)
    except Exception as e:
        return False, f"DNS resolution failed: {e}"
    for info in infos:
        ip_str = info[4][0].split("%")[0]
        try:
            ip_obj = ipaddress.ip_address(ip_str)
            if (
                ip_obj.is_private
                or ip_obj.is_loopback
                or ip_obj.is_link_local
                or ip_obj.is_multicast
                or ip_obj.is_reserved
                or ip_obj.is_unspecified
            ):
                return False, f"Blocked private/reserved IP ({ip_str})"
        except ValueError:
            return False, "Invalid IP address"
    return True, ""


def _http_fetch_json(url: str, *, method: str = "GET", body: dict | None = None, headers: dict | None = None, timeout: float = 8.0):
    hdrs = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0.0.0 Safari/537.36"}
    if headers:
        hdrs.update(headers)
    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        hdrs.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(url, data=data, headers=hdrs, method=method)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", "replace"))


def _resolve_song_target(target: str) -> tuple[str, str, bool]:
    target = target.strip()
    if os.path.isfile(target):
        return target, os.path.basename(target), False
    local_rel = os.path.join(BASE_DIR, target)
    if os.path.isfile(local_rel):
        return local_rel, os.path.basename(local_rel), False

    # Search or URL resolution
    ytdlp = shutil.which("yt-dlp")
    is_url = target.startswith(("http://", "https://"))
    if not is_url:
        if not ytdlp:
            raise ValueError(f"Arquivo '{target}' não encontrado (instale yt-dlp para buscar por nome)")
        target = f"ytsearch1:{target}"
        is_url = False

    if is_url:
        ok, err = _is_safe_public_url(target)
        if not ok:
            raise ValueError(err)

    low = target.lower()
    m_yt = re.search(r"(?:v=|/v/|youtu\.be/|/embed/|/shorts/|/live/)([A-Za-z0-9_-]{11})", target)
    if m_yt and ("youtube.com" in low or "youtu.be" in low):
        vid = m_yt.group(1)
        yt_clients = [
            (
                {
                    "clientName": "ANDROID_VR",
                    "clientVersion": "1.60.19",
                    "androidSdkVersion": 32,
                    "hl": "en",
                    "gl": "US",
                },
                "com.google.android.apps.youtube.vr.oculus/1.60.19 (Linux; U; Android 12L) gzip",
            ),
            (
                {
                    "clientName": "IOS",
                    "clientVersion": "20.10.4",
                    "deviceMake": "Apple",
                    "deviceModel": "iPhone16,2",
                    "osName": "iPhone",
                    "osVersion": "18.3.2.22D82",
                    "hl": "en",
                    "gl": "US",
                },
                "com.google.ios.youtube/20.10.4 (iPhone16,2; U; CPU iOS 18_3_2 like Mac OS X)",
            ),
        ]
        for client_ctx, ua in yt_clients:
            try:
                payload = {"videoId": vid, "context": {"client": client_ctx}}
                d = _http_fetch_json(
                    "https://www.youtube.com/youtubei/v1/player?prettyPrint=false",
                    method="POST",
                    body=payload,
                    headers={"User-Agent": ua},
                    timeout=8,
                )
                sd = d.get("streamingData") or {}
                fmts = [
                    f for f in (sd.get("adaptiveFormats") or [])
                    if str(f.get("mimeType", "")).startswith("audio/") and f.get("url")
                ]
                if not fmts:
                    fmts = [f for f in (sd.get("formats") or []) if f.get("url")]
                if fmts:
                    fmts.sort(key=lambda x: (0 if "mp4a" in x.get("mimeType", "") else 1, -int(x.get("bitrate") or 0)))
                    title = (d.get("videoDetails") or {}).get("title") or f"YouTube {vid}"
                    return fmts[0]["url"], title, True
            except Exception:
                pass

    if "tiktok.com" in low:
        try:
            res = _http_fetch_json("https://www.tikwm.com/api/?url=" + urllib.parse.quote(target, safe=""), timeout=8)
            if res.get("code") == 0 and isinstance(res.get("data"), dict):
                d = res["data"]
                aud = d.get("music") or d.get("play") or d.get("wmplay")
                if aud:
                    return aud, d.get("title") or "TikTok Audio", True
        except Exception:
            pass

    if ytdlp:
        proc = subprocess.run(
            [ytdlp, "--no-playlist", "--dump-single-json", "--no-warnings", target],
            capture_output=True,
            text=True,
            timeout=15,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            info = json.loads(proc.stdout)
            if "entries" in info and info["entries"]:
                info = info["entries"][0]
            fmts = info.get("formats") or []
            aud_url = ""
            for fmt in fmts:
                if fmt.get("url") and (fmt.get("vcodec") == "none") and (fmt.get("acodec") != "none"):
                    aud_url = fmt["url"]
            aud_url = aud_url or info.get("url") or ""
            if aud_url:
                return aud_url, info.get("title") or "Track", True

    if is_url:
        return target, os.path.basename(urlparse(target).path) or target, True
    raise RuntimeError("Não foi possível resolver áudio para: " + target)


def load_song_for_voice(target: str) -> int:
    src, title, is_remote = _resolve_song_target(target)
    key = hashlib.sha1(target.encode("utf-8")).hexdigest()[:12]

    if not is_remote and src.lower().endswith(".ogg"):
        frames = parse_ogg_opus_frames(src)
        if frames and _is_16khz_opus_frames(frames):
            return set_active_audio_frames(frames, track_id=key, title=title, source_url=target, ogg_path=src)

    cache_id = f"{target}:{os.path.getmtime(src)}" if (not is_remote and os.path.isfile(src)) else target
    out_ogg, frames = _transcode_to_16k_opus_ogg(src, cache_id, is_remote=is_remote)
    return set_active_audio_frames(frames, track_id=key, title=title, source_url=target, ogg_path=out_ogg)


async def send_music_udp(
    mcu_ip: str,
    udp_port: int,
    voice_ctx: dict,
    music_file: str = MUSIC_FILE,
    stop_event: asyncio.Event | None = None,
    loop_audio: bool = True,
):
    ensure_default_audio_loaded()
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setblocking(False)
    magic = b"\x41\x6f"
    seq = random.randint(0, 0xFFFF)
    timestamp = random.randint(0, 0xFFFFFFFF)
    FRAME_SAMPLES = 960
    loop = asyncio.get_running_loop()

    def _pkt_ids():
        cur_f5 = int(voice_ctx.get("f5", 0)) & 0xFFFFFFFF
        cur_f3 = int(voice_ctx.get("f3", 0x13E6)) & 0xFFFF
        f5_b = cur_f5.to_bytes(4, "big")
        f3_b = cur_f3.to_bytes(2, "big")
        return (
            f5_b,
            b"\x00\x00" + f3_b,
            b"\x71\x5c\x35\x07\x00\x00\x00\x00\x80\x02\x00\x00\x00\x00" + f3_b,
        )

    rx_count = 0

    async def _udp_receiver():
        nonlocal rx_count
        try:
            while not (stop_event and stop_event.is_set()):
                try:
                    data, _ = await loop.sock_recvfrom(sock, 4096)
                    rx_count += 1
                    if rx_count <= 5:
                        log_msg(f"[voz] UDP RX #{rx_count} ({len(data)}B) {data[:16].hex()}")
                except asyncio.CancelledError:
                    raise
                except Exception:
                    await asyncio.sleep(0.05)
        except asyncio.CancelledError:
            pass

    rx_task = asyncio.create_task(_udp_receiver())
    last_logged_rev = -1
    try:
        _, _, mic_open = _pkt_ids()
        sock.sendto(mic_open, (mcu_ip, udp_port))
        while not (stop_event and stop_event.is_set()):
            with AUDIO_LOCK:
                cur_rev = AUDIO_STATE["revision"]
                frames = AUDIO_STATE["frames"]
                paused = AUDIO_STATE["paused"]
                should_loop = AUDIO_STATE["loop"] and loop_audio
                track_title = AUDIO_STATE["title"]
                audio_err = AUDIO_STATE["error"]

            if not frames or paused:
                await asyncio.sleep(0.25)
                continue

            if cur_rev != last_logged_rev:
                last_logged_rev = cur_rev
                avg_b = round(sum(len(fr) for fr in frames) / max(1, len(frames)), 1)
                first_toc = f"0x{frames[0][0]:02x}" if frames and frames[0] else "none"
                log_msg(
                    f"[Música] tocando '{track_title}' ({len(frames)} frames, toc={first_toc}, avg={avg_b}B) → {mcu_ip}:{udp_port}"
                )
                if frames and frames[0] and frames[0][0] != 0x48:
                    log_msg(
                        f"[Música][ERRO] '{track_title}' está em toc={first_toc} (não é 16kHz 0x48 — o jogo não vai reproduzir!). "
                        f"{('Motivo: ' + audio_err) if audio_err else 'Instale ffmpeg ou imageio-ffmpeg (pip install imageio-ffmpeg).'}"
                    )

            next_t = time.monotonic()
            restarted = False

            for opus_frame in frames:
                if stop_event and stop_event.is_set():
                    log_msg("[Música] interrompida (TCP 3 fechado)")
                    return

                with AUDIO_LOCK:
                    if AUDIO_STATE["revision"] != cur_rev:
                        restarted = True
                        break
                    is_paused = AUDIO_STATE["paused"]

                if is_paused:
                    while is_paused and not (stop_event and stop_event.is_set()):
                        await asyncio.sleep(0.25)
                        with AUDIO_LOCK:
                            if AUDIO_STATE["revision"] != cur_rev:
                                restarted = True
                                break
                            is_paused = AUDIO_STATE["paused"]
                    if restarted or (stop_event and stop_event.is_set()):
                        break
                    _, _, mic_open = _pkt_ids()
                    try:
                        sock.sendto(mic_open, (mcu_ip, udp_port))
                    except Exception:
                        pass
                    next_t = time.monotonic()

                fixed_1, fixed_2, _ = _pkt_ids()
                header = (
                    magic
                    + struct.pack(">H", seq & 0xFFFF)
                    + struct.pack(">I", timestamp & 0xFFFFFFFF)
                    + fixed_1
                    + fixed_2
                )
                try:
                    sock.sendto(header + opus_frame, (mcu_ip, udp_port))
                except Exception:
                    pass
                seq = (seq + 1) & 0xFFFF
                timestamp = (timestamp + FRAME_SAMPLES) & 0xFFFFFFFF
                next_t += 0.020
                delay = next_t - time.monotonic()
                if delay > 0:
                    await asyncio.sleep(delay)
                elif delay < -0.2:
                    next_t = time.monotonic()

            if restarted:
                continue
            if not should_loop:
                while not (stop_event and stop_event.is_set()):
                    with AUDIO_LOCK:
                        if AUDIO_STATE["revision"] != cur_rev:
                            break
                    await asyncio.sleep(0.25)
    except asyncio.CancelledError:
        raise
    except Exception as e:
        log_msg(f"[Música] Erro: {e}")
    finally:
        rx_task.cancel()
        try:
            await rx_task
        except asyncio.CancelledError:
            pass
        sock.close()


async def do_full_voice(
    region_id: int,
    account_id: str,
    play_music: bool = True,
    room_prefix: str | None = None,
):
    region_prefix = (room_prefix or SESSION.get("region") or "ID").upper()
    ext_region = (SESSION.get("ext_region") or REGION_TO_EXT.get(region_prefix, region_prefix.lower()[:2])).lower()
    room = f"{region_prefix}_{region_id}"
    log_msg(f"[voz] room={room} ext={ext_region} sdk_domain={SESSION.get('sdk_verify_domain')}")

    # Step 1: Dynamic SDK Verify + IDC servers fetched from this account's GetLoginData
    redirect_targets = await fetch_dynamic_redirect_targets()
    if not redirect_targets:
        log_msg("[voz] nenhum servidor redirect obtido via SDK Verify ou GetLoginData")
        return

    # Step 2: Redirect Server -> returns real MCU voice IP + Port
    mcu_ip = None
    mcu_port = None
    for rip, rport in redirect_targets:
        try:
            r2, w2 = await asyncio.wait_for(asyncio.open_connection(rip, rport), timeout=5.0)
            w2.write(build_voice_redirect(region_id, region_prefix, ext_region))
            await w2.drain()
            resp2 = await _read_voice_frame(r2, timeout=5.0)
            try:
                w2.close()
                await w2.wait_closed()
            except Exception:
                pass
            proto2 = decode_proto(resp2)
            ip_val = proto2.get("1")
            port_val = proto2.get("2")
            if isinstance(ip_val, str) and "." in ip_val:
                mcu_ip = ip_val
            if isinstance(port_val, int):
                mcu_port = port_val
            if not mcu_ip:
                ip_match = re.search(rb"(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})", resp2)
                if ip_match:
                    mcu_ip = ip_match.group(1).decode()
            if mcu_ip:
                if not mcu_port:
                    mcu_port = 7006
                log_msg(f"[voz] redirect {rip}:{rport} → MCU {mcu_ip}:{mcu_port} (UDP {mcu_port + 2})")
                break
        except Exception as e:
            log_msg(f"[voz] redirect {rip}:{rport} falhou: {e}")

    if not mcu_ip or not mcu_port:
        log_msg("[voz] MCU IP/Port não retornado pelo redirect")
        return

    # Step 3: MCU Auth (0x07) + Custom Binary + Keep-Alive Ping (0x09) + 0x0b Re-Auth
    try:
        r3, w3 = await asyncio.wait_for(asyncio.open_connection(mcu_ip, mcu_port), timeout=5.0)
        auth3 = build_voice_auth(str(account_id), region_id, region_prefix)
        w3.write(auth3[:4])
        await w3.drain()
        w3.write(auth3[4:])
        await w3.drain()

        f3 = 0x13E6
        f5 = 0
        try:
            resp3 = await _read_voice_frame(r3, timeout=4.0)
            proto3 = decode_proto(resp3)
            f3 = int(proto3.get("3", 0x13E6))
            f5_val = proto3.get("5", proto3.get("13", 0))
            if isinstance(f5_val, dict):
                f5_val = f5_val.get("1", 0)
            if isinstance(f5_val, list):
                f5_val = f5_val[0] if f5_val else 0
            f5 = int(f5_val) & 0xFFFFFFFF
        except (asyncio.TimeoutError, TypeError, ValueError):
            pass

        if f5 == 0:
            log_msg("[voz] f5=0 detectado (sessão MCU inválida), reconectando em 3s...")
            try:
                w3.close()
                await w3.wait_closed()
            except Exception:
                pass
            await asyncio.sleep(3.0)
            await do_full_voice(region_id, account_id, play_music=play_music, room_prefix=room_prefix)
            return

        custom = build_voice_custom(str(account_id), region_id, mcu_ip=mcu_ip, region_prefix=region_prefix)
        w3.write(custom[:4])
        await w3.drain()
        w3.write(custom[4:])
        await w3.drain()
        try:
            cresp = await _read_voice_frame(r3, timeout=3.0)
            log_msg(f"[voz] Custom resp ({len(cresp)}B): {cresp[:32].hex()}")
        except asyncio.TimeoutError:
            pass

        udp_port = mcu_port + 2
        voice_ctx = {"f5": f5, "f3": f3}
        log_msg(f"[voz] SUCESSO MCU {mcu_ip}:{mcu_port} → UDP {udp_port} f5=0x{f5:08x} f3=0x{f3:04x}")
        mcu_dead = asyncio.Event()

        async def mcu_ping_loop():
            try:
                while not mcu_dead.is_set():
                    await asyncio.sleep(5.0)
                    if mcu_dead.is_set():
                        break
                    w3.write(build_voice_ping(voice_ctx["f3"]))
                    await w3.drain()
            except asyncio.CancelledError:
                raise
            except Exception as e:
                log_msg(f"[voz] TCP 3 ping erro: {e}")
            finally:
                mcu_dead.set()

        async def mcu_tcp_reader():
            try:
                while not mcu_dead.is_set():
                    try:
                        frame = await _read_voice_frame(r3, timeout=30.0)
                    except asyncio.TimeoutError:
                        continue
                    except (asyncio.IncompleteReadError, ConnectionError):
                        log_msg("[voz] TCP 3 MCU desconectado")
                        break
                    p = decode_proto(frame)
                    log_msg(f"[voz] TCP 3 RX ({len(frame)}B): keys={list(p.keys())}")
                    new_f3 = p.get("3")
                    if isinstance(new_f3, int) and new_f3 > 0:
                        voice_ctx["f3"] = new_f3
                    new_f5 = p.get("5", p.get("13"))
                    if isinstance(new_f5, dict):
                        new_f5 = new_f5.get("1", 0)
                    if isinstance(new_f5, list):
                        new_f5 = new_f5[0] if new_f5 else 0
                    if isinstance(new_f5, int) and (new_f5 & 0xFFFFFFFF) != 0:
                        voice_ctx["f5"] = new_f5 & 0xFFFFFFFF
                    inner = p.get("1", {})
                    pkt_type = inner.get("1", 0) if isinstance(inner, dict) else 0
                    if pkt_type == 0x0B and p.get("2"):
                        log_msg("[voz] 0x0b recebido, re-autenticando MCU...")
                        re_auth = build_voice_auth(str(account_id), region_id, region_prefix)
                        w3.write(re_auth[:4])
                        await w3.drain()
                        w3.write(re_auth[4:])
                        await w3.drain()
                        re_cust = build_voice_custom(str(account_id), region_id, mcu_ip=mcu_ip, region_prefix=region_prefix)
                        w3.write(re_cust[:4])
                        await w3.drain()
                        w3.write(re_cust[4:])
                        await w3.drain()
            except asyncio.CancelledError:
                raise
            except Exception as e:
                log_msg(f"[voz] TCP 3 reader erro: {e}")
            finally:
                mcu_dead.set()

        ping_task = asyncio.create_task(mcu_ping_loop())
        reader_task = asyncio.create_task(mcu_tcp_reader())
        try:
            if play_music:
                await send_music_udp(mcu_ip, udp_port, voice_ctx, MUSIC_FILE, stop_event=mcu_dead, loop_audio=True)
            await asyncio.gather(ping_task, reader_task)
        finally:
            ping_task.cancel()
            reader_task.cancel()
            for t in (ping_task, reader_task):
                try:
                    await t
                except asyncio.CancelledError:
                    pass
            try:
                w3.close()
                await w3.wait_closed()
            except Exception:
                pass
    except asyncio.CancelledError:
        raise
    except Exception as e:
        log_msg(f"[voz] MCU error: {e}")


def _process_rx_buffer(bf: bytes) -> bytes:
    while len(bf) >= 5:
        ty = bf[0]
        l = int.from_bytes(bf[1:5], "big")
        hdr = 5
        if (l == 0 or l > 65535 or bf[1] == 0) and 10 <= bf[1] <= 40 and len(bf) >= 6:
            l2 = int.from_bytes(bf[2:6], "big")
            if 0 < l2 <= 65535:
                hdr, l = 6, l2
        if l <= 0 or l > 65535:
            bf = bf[1:]
            continue
        if len(bf) < hdr + l:
            return bf
        pl = bf[hdr : hdr + l]
        bf = bf[hdr + l :]
        if ty == 5:
            decrypted = cry(pl, m="d")
            proto = decode_proto(decrypted)
            rid = extract_region_id(proto)
            if rid:
                SESSION["region_id"] = rid
                if REGION_EVENT is not None:
                    REGION_EVENT.set()
    return bf


_ONLINE_PING = bytes.fromhex("0201")


async def _tcp_ping_loop(writer):
    try:
        while True:
            await asyncio.sleep(5.0)
            writer.write(_ONLINE_PING)
            await writer.drain()
    except (asyncio.CancelledError, Exception):
        pass


class Sock:
    @staticmethod
    async def chat(tok_hex, host, port, ready):
        global OW, RX_BUF
        logged_once = False
        while True:
            ping_task = None
            try:
                rd, wr = await asyncio.open_connection(host, int(port))
                OW = wr
                RX_BUF = b""
                wr.write(bytes.fromhex(tok_hex))
                await wr.drain()
                await asyncio.sleep(0.4)
                ready.set()
                if not logged_once:
                    log_msg(f"Tcp Online conectado ({host}:{port})")
                    logged_once = True
                ping_task = asyncio.create_task(_tcp_ping_loop(wr))
                while True:
                    try:
                        d = await rd.read(9999)
                        if not d:
                            OW = None
                            await asyncio.sleep(2.0)
                            break
                        RX_BUF = _process_rx_buffer(RX_BUF + d)
                    except asyncio.CancelledError:
                        raise
                    except Exception:
                        OW = None
                        await asyncio.sleep(2.0)
                        break
            except asyncio.CancelledError:
                OW = None
                raise
            except Exception:
                OW = None
                await asyncio.sleep(2.0)
            finally:
                if ping_task is not None:
                    ping_task.cancel()
                    try:
                        await ping_task
                    except asyncio.CancelledError:
                        pass

    @staticmethod
    async def keep(tok_hex, host, port, ready=None):
        global CW
        logged_once = False
        while True:
            ping_task = None
            try:
                rd, wr = await asyncio.open_connection(host, int(port))
                CW = wr
                await asyncio.sleep(0.5)
                wr.write(bytes.fromhex(tok_hex))
                await wr.drain()
                await asyncio.sleep(0.4)
                if ready is not None:
                    ready.set()
                if not logged_once:
                    log_msg(f"Tcp Keep conectado ({host}:{port})")
                    logged_once = True
                ping_task = asyncio.create_task(_tcp_ping_loop(wr))
                while True:
                    try:
                        d = await rd.read(9999)
                        if not d:
                            CW = None
                            await asyncio.sleep(5.0)
                            break
                    except asyncio.CancelledError:
                        raise
                    except Exception:
                        CW = None
                        await asyncio.sleep(5.0)
                        break
            except asyncio.CancelledError:
                CW = None
                raise
            except Exception:
                CW = None
                if ready is not None and not ready.is_set():
                    ready.set()
                await asyncio.sleep(5.0)
            finally:
                if ping_task is not None:
                    ping_task.cancel()
                    try:
                        await ping_task
                    except asyncio.CancelledError:
                        pass


def get_token_info(access_token: str):
    url = f"{INSPECT_URL}?token={access_token}"
    try:
        resp = http_get(url, verify=False, timeout=10)
        if resp.status_code == 200:
            data = resp.json()
            if data.get("open_id"):
                return data.get("open_id"), str(data.get("platform", "4"))
    except Exception as e:
        log_msg(f"token inspect aviso: {e}")
    return None, None


def run_ob55_dry_run():
    encrypted = Net.major("dry_run_open_id", "dry_run_access_token")
    SESSION["encrypted_len"] = len(encrypted)
    SESSION["first_64_hex"] = encrypted[:64].hex()
    log_msg(f"OB55 MajorLogin dry-run OK ({VER}): {len(encrypted)}B encrypted")
    return encrypted


async def fetch_major_login_async(access_token: str, open_id: str, platform: str = "4") -> bool:
    SESSION["status"] = "authenticating"
    SESSION["last_error"] = None
    SESSION["open_id"] = open_id
    SESSION["platform"] = str(platform or "4")

    payload = Net.major(open_id, access_token)
    SESSION["encrypted_len"] = len(payload)
    SESSION["first_64_hex"] = payload[:64].hex()
    log_msg(f"solicitação gerada (tamanho: {len(payload)} bytes)")

    login = await Net.login(payload)
    if not login:
        SESSION["status"] = "error"
        SESSION["last_error"] = "MajorLogin failed"
        return False

    if len(login) > 64:
        SESSION["header_hex"] = login[:64].hex()
        SESSION["payload_hex"] = login[64:].hex()
    else:
        SESSION["header_hex"] = ""
        SESSION["payload_hex"] = login.hex()

    f = parse_major(login)
    if not f:
        SESSION["status"] = "error"
        SESSION["last_error"] = "parse_major failed"
        log_msg("parse_major failed")
        return False

    acc_id = int(f[1][0])
    jwt_tok = f[8][0].decode()
    ts = int(f[21][0]) if (21 in f and f[21]) else int(time.time())
    aes_key = bytes(f[22][0])
    aes_iv = bytes(f[23][0])

    reg = ""
    for rf in (2, 3):
        if rf in f and f[rf]:
            try:
                reg = f[rf][0].decode("utf-8")
                if reg:
                    break
            except Exception:
                pass
    reg_upper = (reg or "ID").upper()
    SESSION["region"] = reg_upper
    SESSION["ext_region"] = REGION_TO_EXT.get(reg_upper, reg_upper.lower()[:2])

    client_url = CLIENT
    if 10 in f and f[10]:
        try:
            u10 = f[10][0].decode("utf-8").strip()
            if u10.startswith("http"):
                client_url = u10
        except Exception:
            pass
    SESSION["get_login_data_url"] = f"{client_url.rstrip('/')}/GetLoginData"

    dec_jwt = decode_jwt_payload(jwt_tok)
    log_msg(f"TAG_UJI = {TAG_UJI}")
    log_msg(f"JwT InFo => {jwt_tok}")
    log_msg(f"TaRGeT InFo => {dec_jwt}")

    SESSION["jwt_token"] = jwt_tok
    SESSION["account_id"] = acc_id
    SESSION["timestamp"] = ts
    SESSION["enc_key"] = aes_key.hex()
    SESSION["enc_iv"] = aes_iv.hex()

    data = await Net.logindata(payload, jwt_tok, client_url)
    if not data:
        data = await Net.logindata(payload, jwt_tok, CLIENT)
    if not data:
        SESSION["status"] = "error"
        SESSION["last_error"] = "GetLoginData failed"
        return False

    g, dec_raw = parse_logindata_raw(data, aes_key, aes_iv)
    if not g:
        SESSION["status"] = "error"
        SESSION["last_error"] = "parse_logindata failed"
        log_msg("parse_logindata failed")
        return False

    # Dynamic extraction of IDC & WebRTC servers for this UID & Password (all regions A-Z)
    voice_data = extract_garena_voice_data(dec_raw) if dec_raw else {"idc_servers": [], "webrtc": None}
    raw_voice_data = extract_garena_voice_data(data)
    if not voice_data["idc_servers"] and raw_voice_data["idc_servers"]:
        voice_data["idc_servers"] = raw_voice_data["idc_servers"]
    if not voice_data["webrtc"] and raw_voice_data["webrtc"]:
        voice_data["webrtc"] = raw_voice_data["webrtc"]

    voice_candidates: list[tuple[str, int]] = []
    for entry in voice_data["idc_servers"]:
        try:
            eip, eport = entry["ip_port"].split(":", 1)
            pair = (eip.strip(), int(eport))
            if "IDC2" in entry["idc"].upper():
                if pair not in voice_candidates:
                    voice_candidates.insert(0, pair)
            elif pair not in voice_candidates:
                voice_candidates.append(pair)
        except Exception:
            pass
    SESSION["voice_candidates"] = voice_candidates

    webrtc = voice_data.get("webrtc")
    if webrtc:
        domains = webrtc.get("domains") or []
        ips = webrtc.get("ips") or []
        if domains:
            SESSION["sdk_verify_domain"] = domains[0]
        SESSION["webrtc_ips"] = ips
    else:
        SESSION["sdk_verify_domain"] = "ff.rtc.grtc.garenanow.com"
        SESSION["webrtc_ips"] = []

    log_msg(
        f"[voz] Região={SESSION['region']} ext={SESSION['ext_region']} | "
        f"IDC={len(voice_data['idc_servers'])} ({voice_candidates}) | "
        f"WebRTC={SESSION['sdk_verify_domain']} ips={SESSION['webrtc_ips']}"
    )

    name = ""
    if 4 in g:
        try:
            name = g[4][0].decode("utf-8")
        except Exception:
            pass
    level = 0
    if 1 in g:
        try:
            level = g[1][0]
        except Exception:
            pass
    SESSION["account_name"] = name

    func = g[14][0].decode() if 14 in g else None
    info = g[32][0].decode() if 32 in g else None
    if not func or not info:
        SESSION["status"] = "error"
        SESSION["last_error"] = "Online/Chat IP missing from GetLoginData"
        return False

    ip, port = func.split(":")
    ip2, port2 = info.split(":")
    SESSION["tcp_ip"] = ip
    SESSION["tcp_port"] = int(port)
    SESSION["chat_ip"] = ip2
    SESSION["chat_port"] = int(port2)

    random_banner("ZuY BoT")
    log_msg("STaTuS => BoT AR e ONLiNe !")
    log_msg(f"TAG_UJI => {TAG_UJI}")
    log_msg("STaTuS BoT => - CoNNeCTeD SuCCeSSFuLLy(: !")
    log_msg(f"Name  : {name}")
    log_msg(f"UID   : {acc_id}")
    log_msg(f"id : {level}")

    SESSION["status"] = "logged_in"
    return True


async def perform_login_async(garena_uid: str, garena_password: str) -> bool:
    SESSION["status"] = "authenticating"
    SESSION["last_error"] = None
    auth = await Net.oauth(garena_uid, garena_password)
    if not auth:
        SESSION["status"] = "error"
        SESSION["last_error"] = "OAuth failed"
        return False
    open_id = auth.get("open_id")
    tok = auth.get("access_token")
    if not open_id or not tok:
        SESSION["status"] = "error"
        SESSION["last_error"] = "OAuth missing open_id/access_token"
        return False
    return await fetch_major_login_async(tok, open_id, str(auth.get("platform", "4")))


def perform_login(garena_uid: str, garena_password: str) -> bool:
    return asyncio.run(perform_login_async(garena_uid, garena_password))


def fetch_major_login(access_token: str, open_id: str, platform: str = "4") -> bool:
    return asyncio.run(fetch_major_login_async(access_token, open_id, platform))


async def _run_interactive_cli_async(uid: str, password: str):
    global REGION_EVENT
    loop = asyncio.get_running_loop()
    REGION_EVENT = asyncio.Event()

    if not await perform_login_async(uid, password):
        return

    ip = SESSION["tcp_ip"]
    port = SESSION["tcp_port"]
    ip2 = SESSION["chat_ip"]
    port2 = SESSION["chat_port"]
    jwt_tok = SESSION["jwt_token"]
    acc_id = SESSION["account_id"]
    ts = SESSION["timestamp"]
    enc_key = SESSION["enc_key"]
    enc_iv = SESSION["enc_iv"]

    hex7319 = Crypto.pkt7319(acc_id, jwt_tok, ts, enc_key, enc_iv)
    ready = asyncio.Event()
    keep_ready = asyncio.Event()
    t1 = asyncio.create_task(Sock.chat(hex7319, ip, port, ready))
    await ready.wait()
    await asyncio.sleep(0.5)
    t2 = asyncio.create_task(Sock.keep(hex7319, ip2, port2, keep_ready))
    try:
        await asyncio.wait_for(keep_ready.wait(), timeout=3.0)
    except asyncio.TimeoutError:
        pass

    print("\n=== pronto () ===", flush=True)
    joined = False
    region_id = None
    voice_task = None

    async def _join_and_voice(code: str) -> bool:
        nonlocal region_id, voice_task
        if not OW:
            log_msg("Online Not Connected, aguardando reconexão...")
            await asyncio.sleep(0.5)
            return False
        SESSION["region_id"] = None
        REGION_EVENT.clear()
        OW.write(GenJoinSquadsPacket(code, enc_key, enc_iv, SESSION.get("region")))
        await OW.drain()
        try:
            await asyncio.wait_for(REGION_EVENT.wait(), timeout=6.0)
        except asyncio.TimeoutError:
            pass
        region_id = SESSION.get("region_id")
        if region_id:
            if voice_task and not voice_task.done():
                voice_task.cancel()
            voice_task = asyncio.create_task(do_full_voice(region_id, str(acc_id), play_music=True))
        else:
            print("não foi possível obter region_id", flush=True)
        return True

    async def _handle_song_cmd(raw_cmd: str) -> bool:
        low = raw_cmd.lower()
        if low.startswith("play ") or raw_cmd.startswith(("http://", "https://")):
            target = raw_cmd[5:].strip() if low.startswith("play ") else raw_cmd.strip()
            if not target:
                print("Uso: play <link youtube/tiktok/url/arquivo>", flush=True)
                return True
            print(f"[Música] carregando: {target} ...", flush=True)
            try:
                rev = await loop.run_in_executor(None, load_song_for_voice, target)
                with AUDIO_LOCK:
                    title = AUDIO_STATE["title"]
                    fc = AUDIO_STATE["frame_count"]
                    dur = AUDIO_STATE["duration_sec"]
                print(f"[Música] pronta: '{title}' ({dur}s, {fc} frames, rev={rev})", flush=True)
            except Exception as e:
                print(f"[Música] erro ao carregar: {e}", flush=True)
            return True
        if low == "pause":
            with AUDIO_LOCK:
                AUDIO_STATE["paused"] = True
            print("[Música] pausada", flush=True)
            return True
        if low == "resume":
            with AUDIO_LOCK:
                AUDIO_STATE["paused"] = False
            print("[Música] retomada", flush=True)
            return True
        if low == "restart":
            with AUDIO_LOCK:
                AUDIO_STATE["paused"] = False
                AUDIO_STATE["revision"] += 1
            print("[Música] reiniciada", flush=True)
            return True
        if low == "loop":
            with AUDIO_LOCK:
                AUDIO_STATE["loop"] = not AUDIO_STATE["loop"]
                lp = AUDIO_STATE["loop"]
            print(f"[Música] loop = {'ON' if lp else 'OFF'}", flush=True)
            return True
        if low == "song":
            with AUDIO_LOCK:
                print(
                    f"[Música] title='{AUDIO_STATE['title']}' frames={AUDIO_STATE['frame_count']} "
                    f"dur={AUDIO_STATE['duration_sec']}s paused={AUDIO_STATE['paused']} loop={AUDIO_STATE['loop']}",
                    flush=True,
                )
            return True
        return False

    try:
        while True:
            try:
                if not joined:
                    code = (
                        await loop.run_in_executor(None, input, "\nentrando tc to join (ou play <url/arquivo>): ")
                    ).strip()
                    if not code:
                        continue
                    if await _handle_song_cmd(code):
                        continue
                    joined = await _join_and_voice(code)
                    continue

                cmd = (
                    await loop.run_in_executor(
                        None,
                        input,
                        "\ncomando (uid emote / play <url> / pause / resume / restart / loop / join tc / x=sair / r=região / v=voz): ",
                    )
                ).strip()
                if not cmd:
                    continue
                if await _handle_song_cmd(cmd):
                    continue
                if cmd.lower() == "x":
                    if voice_task and not voice_task.done():
                        voice_task.cancel()
                    if OW:
                        OW.write(leave_team(SESSION.get("region")))
                        await OW.drain()
                    joined = False
                    region_id = None
                    SESSION["region_id"] = None
                    continue
                if cmd.lower() == "r":
                    print(
                        f"region_id={region_id} region={SESSION.get('region')} ext={SESSION.get('ext_region')}",
                        flush=True,
                    )
                    continue
                parts = cmd.split()
                if parts[0].lower() == "v":
                    if region_id:
                        pfx = parts[1].upper() if len(parts) >= 2 else None
                        if voice_task and not voice_task.done():
                            voice_task.cancel()
                        voice_task = asyncio.create_task(
                            do_full_voice(
                                region_id,
                                str(acc_id),
                                play_music=True,
                                room_prefix=pfx,
                            )
                        )
                    else:
                        print("region_id indisponível; entre em um time primeiro", flush=True)
                    continue
                if parts[0].lower() in ("join", "tc") and len(parts) >= 2:
                    await _join_and_voice(parts[1])
                    continue
                if len(parts) >= 2 and OW:
                    OW.write(send_emote(parts[0], parts[1], SESSION.get("region")))
                    await OW.drain()
            except (EOFError, KeyboardInterrupt):
                break
            except Exception as e:
                print("Erro:", e, flush=True)
    finally:
        if voice_task and not voice_task.done():
            voice_task.cancel()
        t1.cancel()
        t2.cancel()


def run_interactive_cli(uid: str, password: str):
    asyncio.run(_run_interactive_cli_async(uid, password))


def read_accs():
    if not os.path.exists(ACCS_FILE):
        return []
    accs = []
    with open(ACCS_FILE, "r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = re.split(r"[|:,\s]+", line, maxsplit=1)
            if len(parts) < 2:
                continue
            uid, pwd = parts[0].strip(), parts[1].strip()
            if uid and pwd:
                accs.append((uid, pwd))
    return accs


def _load_credentials():
    if os.path.exists(CREDS_FILE):
        with open(CREDS_FILE, "r", encoding="utf-8") as f:
            account = json.load(f)
        uid = str(account.get("uid", "")).strip()
        password = str(account.get("password", "")).strip()
        if uid and password and not (uid == "uid" and password == "password"):
            return uid, password
    accs = read_accs()
    if accs:
        return accs[0]
    return "", ""


def main():
    ensure_default_audio_loaded()
    uid, password = _load_credentials()

    if sys.stdin.isatty():
        if not uid or not password:
            uid = input("Enter Uid => ").strip()
            password = input("Enter Password => ").strip()
        if not uid or not password:
            log_msg("[ERRO] Insira uid e password válidos em Insira_o_nome_do_arquivo.json ou accs.txt.")
            sys.exit(1)
        run_interactive_cli(uid, password)
        return

    run_ob55_dry_run()
    if uid and password:
        ok = perform_login(uid, password)
        log_msg(f"Login result: {ok}")
    else:
        log_msg(
            "CLI mode ready (no TTY). Add UID/Password in Insira_o_nome_do_arquivo.json or accs.txt, "
            "or run 'python3 app.py' in a terminal to enter UID & Password."
        )


if __name__ == "__main__":
    main()


