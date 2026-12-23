Uid = input("Enter Uid => ")
Pw = input("Enter Password => ")
Gv = "1.132.11"
Rv = "OB55"
Lf = "https://loginbp.ggpolarbear.com/"
Ak = bytes([89,103,38,116,99,37,68,69,117,104,54,37,90,99,94,56])
Aiv = bytes([54,111,121,90,68,114,50,50,69,51,121,99,104,106,77,37])
OW = None
CW = None
Cr = None
Aid = None
Nick = None
Jwt = None
Srv = None
Reg = "IND"
Kb = None
Iv = None
Ts = None
Tc = None
Cv = Gv
Sh = "1ac4b80ecf0478a44203bf8fac6120f5"
def Vr(n):
    if n is None: return b''
    if n < 0: return b''
    o = []
    while True:
        b = n & 0x7F; n >>= 7
        if n: b |= 0x80
        o.append(b)
        if not n: break
    return bytes(o)
def Var(f, v):
    return Vr((f << 3) | 0) + Vr(v)
def Len(f, v):
    h = Vr((f << 3) | 2)
    e = v.encode() if isinstance(v, str) else v
    return h + Vr(len(e)) + e
def Proto(F):
    p = bytearray()
    for f, v in F.items():
        if isinstance(f, str):
            f = int(f)
        if isinstance(v, dict):
            p.extend(Len(f, Proto(v)))
        elif isinstance(v, list):
            for i in v:
                if isinstance(i, dict):
                    p.extend(Len(f, Proto(i)))
                elif isinstance(i, int):
                    p.extend(Var(f, i))
                elif isinstance(i, (str, bytes)):
                    p.extend(Len(f, i))
        elif isinstance(v, int):
            p.extend(Var(f, v))
        elif isinstance(v, (str, bytes)):
            p.extend(Len(f, v))
    return bytes(p)
def Dh(H):
    F = str(hex(H))[2:]
    return "0" + F if len(F) == 1 else F
def Pkt(Ph, Op, K, V):
    from Crypto.Cipher import AES
    from Crypto.Util.Padding import pad
    B = AES.new(K, AES.MODE_CBC, V).encrypt(pad(bytes.fromhex(Ph), 16))
    Lh = Dh(len(B))
    Hd = Op + Lh.zfill(8)
    return bytes.fromhex(Hd) + B
def Dvr(D, O):
    R, S = 0, 0
    while O < len(D):
        B = D[O]; R |= (B & 0x7F) << S; O += 1
        if not (B & 0x80): return R, O
        S += 7
    return None, O
def Dpb(D):
    R, O = {}, 0
    while O < len(D):
        H, O = Dvr(D, O)
        if H is None: break
        F, W = H >> 3, H & 7
        if W == 0:
            V, O = Dvr(D, O)
            if V is not None: R[F] = V
        elif W == 2:
            L, O = Dvr(D, O)
            if L is None: break
            Rw = D[O:O+L]; O += L
            try: R[F] = Rw.decode('utf-8')
            except: R[F] = Rw.hex()
        elif W == 1: O += 8
        elif W == 5: O += 4
        else: break
    return R
def Eab(D):
    from Crypto.Cipher import AES
    from Crypto.Util.Padding import pad
    return AES.new(Ak, AES.MODE_CBC, Aiv).encrypt(pad(D, 16))
async def Gt(U, P):
    import asyncio
    import aiohttp
    Sec = "2ee44819e9b4598845141067b281621874d0d5d7af9d8f7e00c1e54715b7d1e3"
    Eps = [
        ("https://ffmconnect.ppmainecoonghj.com/api/v2/oauth/guest/token:grant",
         {"Host":"ffmconnect.ppmainecoonghj.com",
          "User-Agent":"GarenaMSDK/4.0.42(SM-E135F ;Android 14;en;GB;app 2.130.1 2019118332;)",
          "Accept":"application/json","Accept-Encoding":"gzip, deflate",
          "Connection":"keep-alive"}),
        ("https://100067.connect.garena.com/oauth/guest/token/grant",
         {"Host":"100067.connect.garena.com",
          "User-Agent":"fadai/1.0 (Linux; Android 13; SM-S918B)",
          "Accept-Encoding":"gzip","Connection":"close"}),
    ]
    for u, b in Eps:
        for kd in ("json","form"):
            h = dict(b)
            h["Content-Type"] = ("application/json; charset=utf-8"
                                 if kd=="json" else
                                 "application/x-www-form-urlencoded")
            bd = {"uid":int(U),"password":P,"client_id":100067,
                  "client_secret":Sec,"client_type":2,"response_type":"token"}
            try:
                async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=15)) as s:
                    kw = {"json":bd} if kd=="json" else {"data":bd}
                    async with s.post(u, headers=h, ssl=False, **kw) as r:
                        if r.status == 200:
                            j = await r.json()
                            if j.get("code") == 0:
                                d = j.get("data",{})
                                a = d.get("access_token")
                                o = d.get("open_id")
                                p = d.get("platform")
                                if a and o: return a, o, p
            except Exception: pass
    return None, None, None
def Mlp(oi, at, pl, cv):
    import time
    import json
    import MajorloginReqBuild_pb2
    try:
        Payload = MajorloginReqBuild_pb2.MajorLogin()
        Payload.open_id = str(oi)
        Payload.access_token = str(at)
        Payload.client_version = str(cv)
        Payload.event_time = str(int(time.time()))
        Payload.game_name = "free fire"
        Payload.platform_id = 1
        Payload.system_software = "Android OS 16 / API-36 (BP4A.251205.006/M066BXXS8CZI1)"
        Payload.system_hardware = "Handheld"
        Payload.telecom_operator = "WIFI"
        Payload.network_type = "WIFI"
        Payload.screen_width = 1600
        Payload.screen_height = 720
        Payload.screen_dpi = "300"
        Payload.processor_details = "ARM64 FP ASIMD AES | 2400 | 8"
        Payload.memory = 3507
        Payload.gpu_renderer = "Mali-G57 MC2"
        Payload.gpu_version = "OpenGL ES 3.2 v1.r38p1"
        Payload.unique_device_id = "Google|6acc6a56-b955-42d6-9920-7c3faa8992e3"
        Payload.client_ip = "122.174.21.30"
        Payload.language = "en"
        Payload.open_id_type = "4"
        Payload.device_type = "Handheld"
        Payload.device_model = "samsung SM-M066B"
        Payload.country_code = "IND"
        Payload.platform_sdk_id = 1
        Payload.network_operator_a = "WIFI"
        Payload.network_type_a = "WIFI"
        Payload.client_using_version = Sh
        Payload.external_storage_total = 47195
        Payload.external_storage_available = 19418
        Payload.internal_storage_total = 5135
        Payload.game_disk_storage_available = 19546
        Payload.game_disk_storage_total = 47195
        Payload.external_sdcard_avail_storage = 19546
        Payload.external_sdcard_total_storage = 47195
        Payload.login_by = 3
        Payload.library_path = "/data/app/~~bsxEK2UVui2u9YoL_QKi_w==/com.garena.game.ffi-p7Uh_JDc-8hCjRgLvsaRqg==/lib/arm64"
        Payload.reg_avatar = 3
        Payload.library_token = (
            "dd9d4c174e0472d34b7fd34bd5924bc9|"
            "/data/app/~~bsxEK2UVui2u9YoL_QKi_w==/com.garena.game.ffi-p7Uh_JDc-8hCjRgLvsaRqg==/base.apk"
        )
        Payload.channel_type = 3
        Payload.cpu_type = 2
        Payload.cpu_architecture = "64"
        Payload.client_version_code = "2019121269"
        Payload.field_85 = 3
        Payload.graphics_api = "OpenGLES2"
        Payload.supported_astc_bitset = 8191
        Payload.login_open_id_type = 4
        Payload.loading_time = 13070
        Payload.release_channel = "android"
        Payload.extra_info = (
            "KqsHT3kf8XDT3vqFEnlSSQFMl5SRiWL2SxIxcx47LozWRI7AqvwWJ9eJ/fXX0amawG9xA6DLOyWSJCij9Fp7M5o3bzp7/MjO1jDqX8PwDD8qq5vO"
        )
        Payload.android_engine_init_flag = 111107
        Payload.field_96 = json.dumps({"cur_rate": [90, 60], "support_etc2": False}, separators=(",", ":"))
        Payload.if_push = 1
        Payload.origin_platform_type = "4"
        Payload.primary_platform_type = "4"
        Payload.field_102 = bytes.fromhex("10554c14510e0a0134")
        Payload.field_104 = 80395
        Payload.field_105 = 1
        Payload.field_106 = (
            "https://dl-tata.freefireind.in/live/ABHotUpdates/"
            "|https://core-tata.freefireind.in/live/ABHotUpdates/"
            "|dff941d41e6e3a9e76f05ed71fdc8d87"
        )
        Payload.field_107 = "1.6168622e0868ddbd"
        return Eab(Payload.SerializeToString())
    except Exception as Error:
        Prt(f"Mlp Error {Error}")
        return None


def Ldp(oi, at, pl, cv):
    import time
    import json
    import MajorloginReqBuild_pb2
    try:
        Payload = MajorloginReqBuild_pb2.MajorLogin()
        Payload.open_id = str(oi)
        Payload.access_token = str(at)
        Payload.client_version = str(cv)
        Payload.event_time = str(int(time.time()))
        Payload.game_name = "free fire"
        Payload.platform_id = 1
        Payload.system_software = "Android OS 16 / API-36 (BP4A.251205.006/M066BXXS8CZI1)"
        Payload.system_hardware = "Handheld"
        Payload.telecom_operator = "WIFI"
        Payload.network_type = "WIFI"
        Payload.screen_width = 1600
        Payload.screen_height = 720
        Payload.screen_dpi = "300"
        Payload.processor_details = "ARM64 FP ASIMD AES | 2400 | 8"
        Payload.memory = 3507
        Payload.gpu_renderer = "Mali-G57 MC2"
        Payload.gpu_version = "OpenGL ES 3.2 v1.r38p1"
        Payload.unique_device_id = "Google|6acc6a56-b955-42d6-9920-7c3faa8992e3"
        Payload.client_ip = "122.174.21.30"
        Payload.language = "en"
        Payload.open_id_type = "4"
        Payload.device_type = "Handheld"
        Payload.device_model = "samsung SM-M066B"
        Payload.country_code = "IND"
        Payload.platform_sdk_id = 1
        Payload.network_operator_a = "WIFI"
        Payload.network_type_a = "WIFI"
        Payload.client_using_version = Sh
        Payload.external_storage_total = 47195
        Payload.external_storage_available = 19418
        Payload.internal_storage_total = 5135
        Payload.game_disk_storage_available = 19546
        Payload.game_disk_storage_total = 47195
        Payload.external_sdcard_avail_storage = 19546
        Payload.external_sdcard_total_storage = 47195
        Payload.login_by = 3
        Payload.library_path = "/data/app/~~bsxEK2UVui2u9YoL_QKi_w==/com.garena.game.ffi-p7Uh_JDc-8hCjRgLvsaRqg==/lib/arm64"
        Payload.reg_avatar = 3
        Payload.library_token = (
            "dd9d4c174e0472d34b7fd34bd5924bc9|"
            "/data/app/~~bsxEK2UVui2u9YoL_QKi_w==/com.garena.game.ffi-p7Uh_JDc-8hCjRgLvsaRqg==/base.apk"
        )
        Payload.channel_type = 3
        Payload.cpu_type = 2
        Payload.cpu_architecture = "64"
        Payload.client_version_code = "2019121269"
        Payload.field_85 = 3
        Payload.graphics_api = "OpenGLES2"
        Payload.supported_astc_bitset = 8191
        Payload.login_open_id_type = 4
        Payload.loading_time = 13070
        Payload.release_channel = "android"
        Payload.extra_info = (
            "KqsHT3kf8XDT3vqFEnlSSQFMl5SRiWL2SxIxcx47LozWRI7AqvwWJ9eJ/fXX0amawG9xA6DLOyWSJCij9Fp7M5o3bzp7/MjO1jDqX8PwDD8qq5vO"
        )
        Payload.android_engine_init_flag = 111107
        Payload.field_96 = json.dumps({"cur_rate": [90, 60], "support_etc2": False}, separators=(",", ":"))
        Payload.if_push = 1
        Payload.origin_platform_type = "4"
        Payload.primary_platform_type = "4"
        Payload.field_102 = bytes.fromhex("10554c14510e0a0134")
        Payload.field_104 = 80395
        Payload.field_105 = 1
        Payload.field_106 = (
            "https://dl-tata.freefireind.in/live/ABHotUpdates/"
            "|https://core-tata.freefireind.in/live/ABHotUpdates/"
            "|dff941d41e6e3a9e76f05ed71fdc8d87"
        )
        Payload.field_107 = "1.6168622e0868ddbd"
        return Eab(Payload.SerializeToString())
    except Exception as Error:
        Prt(f"Ldp Error {Error}")
        return None
def Pml(C):
    import MajorLoginRes_pb2
    def Tp(B):
        try:
            P = MajorLoginRes_pb2.MajorLoginRes()
            P.ParseFromString(B)
            T = getattr(P, "token", "") or ""
            A = getattr(P, "account_id", 0) or 0
            if T and A:
                if not getattr(P, "lock_region", ""):
                    P.lock_region = "BD"
                if not getattr(P, "server_url", ""):
                    P.server_url = "https://clientbp.ppmainecoonghj.com"
                return P
        except Exception:
            return None
        return None

    Pp = C[64:] if len(C) > 64 else C
    P = Tp(Pp)
    if P: return P
    P = Tp(C)
    if P: return P
    for O in range(1, min(128, len(Pp))):
        P = Tp(Pp[O:])
        if P:
            return P
    return None
async def Ml(P, Lu, Rl):
    import time
    import aiohttp
    Hs = [Lu, "https://loginbp.ggpolarbear.com/",
          "https://loginbp.ggblueshark.com/",
          "https://loginbp.freefiremobile.com/"]
    Hd = {"Accept":"*/*","Authorization":"Bearer ",
          "Content-Type":"application/x-www-form-urlencoded",
          "ReleaseVersion": str(Rl),
          "User-Agent":"UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
          "X-GA":"v1 1","X-GA-SV":str(int(time.time())),
          "X-Unity-Version":"2018.4.12f1"}
    for h in Hs:
        if not h: continue
        try:
            u = h.rstrip("/") + "/MajorLogin"
            async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=10)) as s:
                async with s.post(u, headers=Hd, data=P, ssl=False) as r:
                    if r.status != 200: continue
                    c = await r.read()
                    P2 = Pml(c)
                    if P2:
                        return P2
        except Exception: pass
    return None
def Pld(C):
    import PorTs_pb2
    def Tp(B):
        try:
            P = PorTs_pb2.GetLoginData()
            P.ParseFromString(B)
            if getattr(P, "AccountUID", 0) or getattr(P, "Online_IP_Port", ""):
                return P
        except Exception:
            return None
        return None

    P = Tp(C)
    if P is None and len(C) > 64:
        P = Tp(C[64:])
    if P is None:
        for O in range(1, min(128, len(C))):
            P = Tp(C[O:])
            if P:
                break

    if P is None:
        return None

    return {
        "AUID": int(getattr(P, "AccountUID", 0) or 0),
        "Rgn":  getattr(P, "Region", "") or "",
        "Nm":   getattr(P, "AccountName", "") or "",
        "Oip":  getattr(P, "Online_IP_Port", "") or "",
        "Aip":  getattr(P, "AccountIP_Port", "") or "",
    }
async def Gld(P, J, S, Rl):
    import time
    import aiohttp
    try:
        if not S.endswith("/"):
            S += "/"
        Hd = {"Accept":"*/*","Authorization":"Bearer " + str(J),
              "Content-Type":"application/x-www-form-urlencoded",
              "ReleaseVersion": str(Rl),
              "User-Agent":"UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
              "X-GA":"v1 1","X-GA-SV":str(int(time.time())),
              "X-Unity-Version":"2018.4.12f1"}
        async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=10)) as s:
            async with s.post(S + "GetLoginData", headers=Hd, data=P, ssl=False) as r:
                if r.status != 200:
                    Prt(f"Get Login Data Http {r.status}")
                    return None
                c = await r.read()
                return Pld(c)
    except Exception as e:
        Prt(f"Get Login Data Error {e}")
    return None
def Ato(ac, j, ts, k, v):
    from Crypto.Cipher import AES
    from Crypto.Util.Padding import pad
    ct = AES.new(k, AES.MODE_CBC, v).encrypt(pad(j.encode(), AES.block_size))
    return (bytes.fromhex('7319') + int(ac).to_bytes(8,'big')
            + int(ts).to_bytes(4,'big') + b'\x00\x00\x00\x00'
            + len(ct).to_bytes(4,'big') + ct).hex()
def Atc(ac, j, ts, k, v):
    from Crypto.Cipher import AES
    from Crypto.Util.Padding import pad
    ct = AES.new(k, AES.MODE_CBC, v).encrypt(pad(j.encode(), AES.block_size))
    return (bytes.fromhex('6d19') + int(ac).to_bytes(8,'big')
            + int(ts).to_bytes(4,'big') + len(ct).to_bytes(4,'big') + ct).hex()
CS1 = "0200044B122D3B02010000000000000000000000000000E3172CED00"
C141 = b"2" + bytes([len(CS1)]) + CS1.encode() + b"00" * 3
C143 = bytes.fromhex("7e585c521207074f5d030c5c545104570455070f0a555a085201095701025b560601545606010f07100802487d5c4043481e071f081a1709034c0757787500566b45627e7a6548407565577a700e7708627a047e7e041005447b5d655070547e437c607f76565675704e5877525b5a5b515662410a105f5c5a4c1e637f1c7147430b4f6c557778605b67416b50635850500056575e005a7606057005067e0c15060045455e56447a665a6672694b5046524b057b79427c715560577b575f0a120e4b470e631b536262186b0f73406359475343795c481d7918564b47790c13054d1d714b5d75451740515f7e586d414e40595a03000e654e0741507a091b084c6668777b1c4c676517505d6e7a4c4e7d7c791f5269057f42440207041005004d7e5c5977037d4a631f560255026b7a647e6b0007015503746353500e1a0048701a0153626506774f18065e0558610457421856007313771b60010b140745554d7f50477d68770662600646696876026242541c4a49037f74750a1204074f487402135059457f517b415266604a434506064e79004c5a7b4f700d14044a58454a5a7c5e5f5b764354425e1267735041537d6041180a6d694305")
C147 = bytes.fromhex("1d02474b420204030506171d677c716374687d5f557051565753")
C1411 = b"\x03" + b"bbSQ69i8H3F5AdV2KyoVlWj2cgPtsEL3Pi8QcWkc/NJiGxtxXsmeZDDwFPKPbvd56sULGeaD3qha9S6hKIkIb3oXVAAFErlI76uU2p2AqNdJyaucxz1ba5ecHPCBohQR6E5Y1UzpsgpxutURpI8pbqY0tCpeL1bOT+F5UaysgFmTeoIalHxxEYPQx7OVJHElCV5el0vpIs98JSA3nB8FWin6ckz5Fd0sG4n2g0B7OUOvcreqilCT737xI24wPxLdidSr1AJ2MK0/m3ugV1iqzPXhttKyvfmMNVY8DoXBBUcYt3vpK7mgbnietrOqJIbJC3O4ygX6IWl/hkp+ngsjfeOZSornpzFnxM/kkqZgZjVOweXe61FRU6JsGSeTeY63kqA/mbCPfdwodSYJE2hXfVJofxRG1644gFPYRkCPUjJazd2l9WAh9kd86kYbjphbxwz55ciWvZ3sDJR11W96ezyxJPhJPD8FQoQVmno6BP4e7QI1xe+h35bkS1epZq6K6xUP5YtHFvqbhARMNQKUYYzXQWRFMNL1JgAeMJNO0+eCPL57+RXzRKtlgM/rVsIWhNw8Oo9SdP+7wsGrMK+HIOJaF1apAXNRQ9mCqxI="
def O1(F, V):
    if isinstance(V, dict):
        B = Pb(V)
        return Vr(F << 3 | 2) + Vr(len(B)) + B
    if isinstance(V, int):
        return Vr(F << 3) + Vr(V)
    if isinstance(V, (str, bytes)):
        Rw = V.encode() if isinstance(V, str) else V
        return Vr(F << 3 | 2) + Vr(len(Rw)) + Rw
    raise TypeError(type(V))
def Pb(F):
    O = bytearray()
    for Fd, V in F.items():
        if isinstance(V, list):
            for I in V:
                O += O1(Fd, I)
        else:
            O += O1(Fd, V)
    return bytes(O)
def Bjp(C, R, Cv2, K, V):
    from Crypto.Cipher import AES
    from Crypto.Util.Padding import pad
    R = str(R or "IND").upper()
    Rb = 25 if R == "BD" else 20 if R == "IND" else 21
    F9 = {
        1: C141, 2: 40, 3: C143, 4: "w\\Z]", 6: 12, 7: C147,
        8: Cv2 or "1.132.9", 9: 6, 10: 2, 11: C1411,
    }
    F = {
        1: 4,
        2: {
            4: bytes.fromhex("01090a0b121619201d2729"),
            5: str(C),
            6: 6,
            8: 1,
            9: F9,
            11: [{1: "IDC1", 2: 99, 3: R}, {1: "IDC2", 2: 136, 3: R}],
            13: "en",
            16: bytes.fromhex("374f521955"),
            20: [
                {1: 3, 2: 360}, {1: 4, 2: 391}, {1: 5, 2: 156},
                {1: 29, 2: 204}, {1: 22, 2: 118}, {1: 14, 2: 139},
                {1: 21},
            ],
            27: {1: 2, 2: 4},
        },
    }
    P = Pb(F)
    E = AES.new(K, AES.MODE_CBC, V).encrypt(pad(P, 16))
    return bytes([5, Rb]) + len(E).to_bytes(4, "big") + E
def Jtp(tc):
    return Bjp(tc, Reg, Cv, Kb, Iv)
def Ltp():
    from Crypto.Cipher import AES
    from Crypto.Util.Padding import pad
    R = str(Reg or "IND").upper()
    Rb = 25 if R == "BD" else 20 if R == "IND" else 21
    B = Vr(7 << 3 | 0) + Vr(1) + Vr(2 << 3 | 2) + Vr(0)
    E = AES.new(Kb, AES.MODE_CBC, Iv).encrypt(pad(B, 16))
    return bytes([0x05, Rb]) + len(E).to_bytes(4, "big") + E
def Etp(tu, ei):
    F = {1: 21, 2: {1: 804266360, 2: 909000001,
                    5: {1: int(tu), 3: int(ei)}}}
    P = Proto(F).hex()
    r = str(Reg or "IND").lower()
    O = "0514" if r == "ind" else "0519" if r == "bd" else "0515"
    return Pkt(P, O, Kb, Iv)


GroupNtfNames = {
    1: "Create", 6: "Join Ntf", 8: "Leave Ntf", 10: "Start Ntf",
    12: "Stop Ntf", 13: "Dismiss Ntf", 14: "Group Info", 15: "Group Info Ntf",
    16: "Ready Ntf", 18: "Change Ntf", 21: "Show Emote", 22: "Show Emote Ntf",
    23: "Show Pet Action", 24: "Show Pet Action Ntf", 28: "Change Map Ntf",
    32: "Group Code Ntf", 33: "Join", 34: "Join Request Ntf", 35: "Kickout",
    44: "Accept Join Ntf", 47: "Start Room Matchmaking Ntf",
    48: "Stop Room Matchmaking Ntf", 50: "Refuse Ntf",
    56: "Migrate Group Ntf", 57: "Transfer Leader",
    58: "Transfer Leader Ntf", 59: "Teaming Rank Limit Ntf",
    64: "Show Double Emote", 65: "Show Double Emote Ntf",
    88: "Show Transform Emote", 89: "Show Transform Emote Ntf",
}

GrpId      = None
GrpCode    = None
GrpLeader  = None
GrpMembers = {}
GrpJoined  = False
LEmoteId   = None
LEmoteSent = None
LEmoteAt   = 0.0
EmoteAuto  = True
EmoteFan   = True
EmoteReplyId = 909000081
EmoteCd    = 0.0
NtfDumpDir = "/storage/emulated/0/Project/Tcp"
RxBuf      = b""


def Dgr(D):

    F = {}
    if not isinstance(D, (bytes, bytearray)):
        return F
    O = 0
    n = len(D)
    while O < n:
        T, O = Dvr(D, O)
        if T is None:
            break
        Fn, Wt = T >> 3, T & 7
        if Fn == 0:
            break
        if Wt == 0:
            V, O = Dvr(D, O)
            if V is None:
                break
        elif Wt == 2:
            L, O = Dvr(D, O)
            if L is None or L < 0:
                break
            if O + L > n:
                L = n - O
            V = D[O:O + L]
            O += L
        elif Wt == 5:
            V = D[O:O + 4]
            O += 4
        elif Wt == 1:
            V = D[O:O + 8]
            O += 8
        else:
            break
        if Fn in F:
            if isinstance(F[Fn], list):
                F[Fn].append(V)
            else:
                F[Fn] = [F[Fn], V]
        else:
            F[Fn] = V
    return F


def Fv(F, k, i=0):

    V = F.get(k) if isinstance(F, dict) else None
    if isinstance(V, list):
        return V[i] if len(V) > i else None
    return V


def Yu(V):

    return isinstance(V, int) and 100000 < V < 10 ** 12


def Tx(B):

    try:
        T = B.decode("utf-8")
    except Exception:
        return None
    return T if 2 <= len(T) <= 32 and all(32 <= ord(C) < 127 for C in T) else None


def Dab(D):

    from Crypto.Cipher import AES
    try:
        R = AES.new(Kb, AES.MODE_CBC, Iv).decrypt(D)
        n = R[-1] if R else 0
        return R[:-n] if 0 < n <= 16 else R
    except Exception:
        return b""


def Lg2(F):

    uid = Fv(F, 1)
    if not Yu(uid):
        return None
    nick = Fv(F, 2)
    if not (isinstance(nick, bytes) and Tx(nick)):
        nick = None
    else:
        nick = Tx(nick)
    lvl = Fv(F, 5)
    rank = Fv(F, 10)
    Lv = lvl if isinstance(lvl, int) and 0 < lvl < 5000 else None
    Rk = rank if isinstance(rank, int) and 0 < rank < 100000 else None
    for k, v in F.items():
        if k == 1:
            continue
        for I in (v if isinstance(v, list) else [v]):
            if isinstance(I, bytes):
                T = Tx(I)
                if T and nick is None and sum(C.isdigit() for C in T) < len(T):
                    nick = T
            elif isinstance(I, int):
                if k in (4, 5, 6) and Lv is None and 0 < I < 5000:
                    Lv = I
                elif k in (10, 11, 12, 14) and Rk is None and 0 < I < 100000:
                    Rk = I
    return {"uid": uid, "nick": nick, "lvl": Lv, "rank": Rk, "raw": F}


def Tmk(D, Out, Depth=0, Force=False):

    if Depth > 6 or not isinstance(D, dict):
        return Out
    for k, v in D.items():
        IsList = isinstance(v, list)
        for I in (v if IsList else [v]):
            if not isinstance(I, bytes) or len(I) < 2:
                continue
            S = Dgr(I)
            if not S:
                continue
            M = Lg2(S)
            if M and (Force or IsList or len(S) >= 3):
                Out.setdefault(M["uid"], M)
            Tmk(S, Out, Depth + 1, IsList)
    return Out


def Fu(D, Out=None, Depth=0):

    if Out is None:
        Out = []
    if Depth > 5 or not isinstance(D, dict):
        return Out
    for k, v in D.items():
        for I in (v if isinstance(v, list) else [v]):
            if Yu(I):
                if I not in Out:
                    Out.append(I)
            elif isinstance(I, bytes) and len(I) > 1:
                S = Dgr(I)
                if S:
                    Fu(S, Out, Depth + 1)
    return Out


def Nums(F, k):

    V = F.get(k) if isinstance(F, dict) else None
    Out = []
    for I in (V if isinstance(V, list) else [V]):
        if I is None or isinstance(I, bool):
            continue
        if isinstance(I, int):
            Out.append(I)
        elif isinstance(I, bytes):
            O = 0
            while O < len(I):
                X, O = Dvr(I, O)
                if X is None:
                    break
                Out.append(X)
    return Out


def Kd(D, Depth=0):

    if not isinstance(D, dict) or Depth > 3:
        return None
    Cands = []
    Nested = []
    for k in sorted(D.keys()):
        for I in (D[k] if isinstance(D[k], list) else [D[k]]):
            if not isinstance(I, bytes) or len(I) <= 1:
                continue
            T = Tx(I)
            if T:
                Letters = [C for C in T if C.isalpha()]
                if (5 <= len(T) <= 14 and any(C.isdigit() for C in T)
                        and Letters and all(C.isupper() for C in Letters)):
                    Cands.append(T)
            else:
                S = Dgr(I)
                if S:
                    Nested.append(S)
    if Cands:
        return Cands[0]
    for S in Nested:
        R = Kd(S, Depth + 1)
        if R:
            return R
    return None


def MemberList(D, Chain=()):

    if not isinstance(D, dict):
        return {}, []
    Best, BestScore, BestC = {}, (-1, -1), []
    for k, v in D.items():
        if not isinstance(v, list):
            continue
        Got = {}
        AnyStr = 0
        for I in v:
            if not isinstance(I, bytes) or len(I) < 2:
                continue
            S = Dgr(I)
            if not S:
                continue
            M = Lg2(S)
            if not M:
                continue
            if any(isinstance(X, bytes) and Tx(X) for X in S.values()):
                AnyStr = 1
            Got[M["uid"]] = M
        Score = (AnyStr, len(Got))
        if Got and Score > BestScore:
            Best, BestScore, BestC = Got, Score, [D] + list(Chain)
    if Best:
        return Best, BestC
    for k, v in D.items():
        for I in (v if isinstance(v, list) else [v]):
            if isinstance(I, bytes) and len(I) > 1:
                S = Dgr(I)
                if S:
                    Got, C = MemberList(S, (D,) + tuple(Chain))
                    if Got and len(Got) > len(Best):
                        Best, BestC = Got, C
    return Best, BestC


def LeaderOf(Chain, Members):

    Scope = list(Chain)
    if len(Scope) > 1:
        Scope = Scope[:-1]
    for D in Scope:
        Gid = Fv(D, 1)
        if Yu(Gid):
            return Gid
    for D in Scope:
        Gid = Fv(D, 1)
        if Yu(Gid) and Gid in Members:
            return Gid
    if Members:
        return min(Members)
    return None


def Dmp(Name, P):

    import os
    try:
        os.makedirs(NtfDumpDir, exist_ok=True)
        Path = os.path.join(NtfDumpDir, f"ntf_{Name}_{len(P)}.hex")
        with open(Path, "w") as Fh:
            Fh.write(P.hex())
        return Path
    except Exception as e:
        return f"<dump failed: {e}>"


def ParseNtf(P):

    F = Dgr(P)
    Sc = Fv(F, 4)
    if isinstance(Sc, int):
        return F, Sc
    D2 = Dab(P)
    if D2:
        F2 = Dgr(D2)
        if isinstance(Fv(F2, 4), int):
            return F2, Fv(F2, 4)
    for Skip in (1, 2, 3, 4):
        F2 = Dgr(P[Skip:])
        Sc2 = Fv(F2, 4)
        if isinstance(Sc2, int):
            Prt(f"Payload Needed A {Skip} Byte Skip => Frame Layout Differs")
            return F2, Sc2
    return F, None


def Oi(F):

    G5 = Fv(F, 5)
    if isinstance(G5, bytes) and len(G5) > 1:
        R = Dgr(G5)
        if R:
            return R
    return F


def Em(F, Depth=0):

    if not isinstance(F, dict) or Depth > 4:
        return None
    if Yu(Fv(F, 1)) and isinstance(Fv(F, 3), int):
        return Fv(F, 3)
    for k in (5, 2, 6, 7, 3, 4):
        if k not in F:
            continue
        for I in (F[k] if isinstance(F[k], list) else [F[k]]):
            if isinstance(I, bytes) and len(I) > 1:
                S = Dgr(I)
                if S:
                    R = Em(S, Depth + 1)
                    if R:
                        return R
    return None


def Tt(U, M=None):

    N = None
    if M and M.get("nick"):
        N = M["nick"]
    elif U == Aid and Nick:
        N = Nick
    return f"{U}" + (f"({N})" if N else "")


def Tbl(Head, Rows):

    Cs = [[("" if C is None else str(C)) for C in R] for R in Rows]
    W = [len(str(H)) for H in Head]
    for R in Cs:
        for I, C in enumerate(R):
            if I < len(W):
                W[I] = max(W[I], len(C))
    Prt("   ".join(str(H).ljust(W[I]) for I, H in enumerate(Head)).rstrip())
    for R in Cs:
        Prt("   ".join(C if I == len(R) - 1 else C.ljust(W[I])
                       for I, C in enumerate(R)).rstrip())


def Nm():

    if not GrpMembers and not GrpLeader:
        Prt("No Players, Use Join <TeamCode> First")
        return
    Prt("Team")
    Prt(f"Group Id => {GrpId}")
    Prt(f"Team Code => {GrpCode}")
    Prt(f"Leader => {Tt(GrpLeader, GrpMembers.get(GrpLeader))}")
    Prt(f"Players => {len(GrpMembers)}")
    if GrpMembers:
        Prt()
        Tbl(("No", "Uid", "Nick", "Level", "Rank"),
            [(N, U, M.get("nick") or "Unknown", M.get("lvl"), M.get("rank"))
             for N, (U, M) in enumerate(GrpMembers.items(), 1)])


def TeamStr(U):

    return ", ".join(Tt(X, GrpMembers.get(X)) for X in U) if U else "-"


def SetPlayers(New, Replace=True):

    if not New:
        return 0
    if Replace:
        Keep = {}
        for U, M in New.items():
            Old = GrpMembers.get(U) or {}
            if not M.get("nick") and Old.get("nick"):
                M["nick"] = Old["nick"]
            if M.get("lvl") is None and Old.get("lvl") is not None:
                M["lvl"] = Old["lvl"]
            Keep[U] = M
        if Aid in GrpMembers and Aid not in Keep:
            Keep[Aid] = GrpMembers[Aid]
        GrpMembers.clear()
        GrpMembers.update(Keep)
        return len(Keep)
    for U, M in New.items():
        Old = GrpMembers.get(U)
        if Old:
            for K, V in M.items():
                if V not in (None, {}, []):
                    Old[K] = V
        else:
            GrpMembers[U] = M
    return len(GrpMembers)


def LeaverOf(F, Chain, Old, New, Nt):

    Diff = [U for U in Old if U not in New] if New else []
    if Diff:
        return Diff, "Vanished From The New Players"
    Blk = Fv(F, 5)
    if isinstance(Blk, bytes):
        Blk = Dgr(Blk)
    if isinstance(Blk, dict):
        V = Fv(Blk, 1)
        if Yu(V) and V not in New:
            return [V], "Leave Block Leaver Id"
    Gid = Fv(Chain[0], 1) if Chain else None
    for D in list(Chain[1:-1]):
        V = Fv(D, 1)
        if Yu(V) and V != Gid and V != Nt:
            return [V], "Leaver Id"
    if Old and Nt in Old and (not New or Nt not in New):
        return [Nt], "Notifier Is The Leaver"
    return [], "Unknown"


GInfoF = {"id": 1, "region": 2, "members": 6, "code": 11}

GMembF = {"uid": 1, "nick": 2, "region": 3, "joined": 4, "lvl": 5,
          "avatar": 6, "ready": 9, "rank": 10, "role": 14}

CodeKeys = (11, 10, 12, 16, 18)

MemberKeys = (6, 5)


def Kv(D, k):

    return D.get(k) if isinstance(D, dict) else None


def Nk(B):

    if isinstance(B, str):
        T = B
    elif isinstance(B, bytes):
        try:
            T = B.decode("utf-8")
        except Exception:
            T = B.decode("utf-8", "ignore")
    else:
        return None
    T = "".join(C for C in T if C.isprintable()).strip()
    return T if 0 < len(T) <= 32 else None


def CodeOf(G):

    if not isinstance(G, dict):
        return None
    for K in CodeKeys:
        V = Fv(G, K)
        if isinstance(V, bytes):
            V = Tx(V)
        if isinstance(V, str):
            V = V.strip().upper()
            if (4 <= len(V) <= 14 and any(C.isdigit() for C in V)
                    and all(C.isalnum() for C in V)):
                return V
    return Kd(G)


def Mem1(F):

    if isinstance(F, bytes):
        F = Dgr(F)
    if not isinstance(F, dict):
        return None
    uid = Fv(F, GMembF["uid"])
    if not Yu(uid):
        return None
    Nm2 = Nk(Fv(F, GMembF["nick"]))
    Reg = Nk(Fv(F, GMembF["region"]))
    if Nm2 and Reg and Nm2.upper() == Reg.upper() and len(Reg) <= 4:
        Nm2 = None
    Lv = Fv(F, GMembF["lvl"])
    Rk = Fv(F, GMembF["rank"])
    return {"uid": uid, "nick": Nm2,
            "lvl": Lv if isinstance(Lv, int) and 0 < Lv < 5000 else None,
            "rank": Rk if isinstance(Rk, int) and 0 < Rk < 100000 else None,
            "avatar": Fv(F, GMembF["avatar"]),
            "ready": Fv(F, GMembF["ready"]),
            "raw": F}


def GMem(G):

    if isinstance(G, bytes):
        G = Dgr(G)
    if not isinstance(G, dict):
        return {}
    for K in MemberKeys:
        V = Kv(G, K)
        if V is None:
            continue
        Out = {}
        for I in (V if isinstance(V, list) else [V]):
            M = Mem1(I)
            if M:
                Out[M["uid"]] = M
        if not Out and isinstance(V, dict):
            for J in V.values():
                M = Mem1(J)
                if M:
                    Out[M["uid"]] = M
        if Out:
            return Out
    return {}


def Gp(F):

    if not isinstance(F, dict):
        return None
    Seen = set()

    def Ok(V):
        if not isinstance(V, dict) or id(V) in Seen:
            return None
        if not Yu(Fv(V, GInfoF["id"])):
            return None
        HasMem = any(Kv(V, X) is not None for X in MemberKeys)
        HasCode = any(isinstance(Kv(V, X), (bytes, str)) for X in CodeKeys)
        return V if (HasMem or HasCode) else None

    def Walk(D, Depth):
        if Depth > 2 or not isinstance(D, dict):
            return None
        for K in (5, 4, 3, MemberKeys[0]) + tuple(sorted(D.keys(), key=str)):
            V = D.get(K)
            if isinstance(V, bytes):
                V = Dgr(V)
            if isinstance(V, list):
                for I in V:
                    if isinstance(I, bytes):
                        I = Dgr(I)
                    R = Ok(I)
                    if R:
                        return R
                continue
            R = Ok(V)
            if R:
                return R
            if Depth < 2 and isinstance(V, dict):
                Seen.add(id(V))
                R = Walk(V, Depth + 1)
                if R:
                    return R
        return None

    return Walk(F, 0)


def Pj(P):

    global GrpId, GrpLeader, GrpCode, GrpJoined
    F, Sc = ParseNtf(P)
    if not F:
        Prt("Join Ntf Payload Could Not Be Decoded")
        Prt(f"Payload Saved => {Dmp('joinnft_raw', P)}")
        return

    G = Gp(F)
    Members = GMem(G) if G else {}
    if G:
        Gid = Fv(G, GInfoF["id"])
        if Yu(Gid):
            GrpId = Gid
        C = CodeOf(G)
        if C:
            GrpCode = C

    Chain = [G, F] if G else []
    if not Members:
        Members, Chain = MemberList(F)
        if not Chain:
            G5 = Oi(F)
            if isinstance(G5, dict) and G5 is not F:
                Chain = [G5, F]
    Fallback = False
    if not Members:
        Fallback = True
        for U in Fu(F):
            Members.setdefault(U, {"uid": U, "nick": None, "lvl": None,
                                   "rank": None, "raw": {}})
    if not G:
        Root = Chain[0] if Chain else F
        Gid = Fv(Root, 1)
        if Yu(Gid):
            GrpId = Gid
        C = Kd(Root) or Kd(F)
        if C:
            GrpCode = C
    Leader = GrpId if (GrpId and GrpId in Members) else None
    if not Leader:
        for U, M in Members.items():
            R = Fv(M.get("raw") or {}, GMembF["role"])
            if isinstance(R, int) and R > 0:
                Leader = U
                break
    if not Leader:
        Leader = LeaderOf(Chain, Members)
    if not Leader and Members:
        Leader = next(iter(Members))
    if Leader:
        GrpLeader = Leader
        Members.setdefault(Leader, {"uid": Leader, "nick": None, "lvl": None,
                                    "rank": None, "raw": {}})
    if not GrpId and GrpLeader:
        GrpId = GrpLeader
    if Aid and Aid in Members and not Members[Aid].get("nick"):
        Members[Aid]["nick"] = Nick
    for U, M in Members.items():
        GrpMembers.setdefault(U, M)
    GrpJoined = True

    Prt(f"Joined => Group Id {GrpId}, Team Code {GrpCode}, "
          f"Leader {GrpLeader}, Players {len(Members)}"
          + ("   Uid Only Fallback" if Fallback else ""))
    if not Members:
        Path = Dmp("joinnft", P)
        Prt(f"Could Not Split The Member List => Payload Saved {Path}")
    else:
        Nm()
        if Fallback:
            Path = Dmp("joinnft", P)
            Prt(f"Nicknames Unknown => Payload Saved {Path}")


async def El(ei=None, Tf=False):

    import asyncio
    import time as _t
    global LEmoteSent, LEmoteAt
    E = int(ei if ei else (LEmoteId or EmoteReplyId))
    LEmoteSent = E
    if GrpMembers or GrpLeader:
        U = []
        if GrpLeader and GrpLeader in GrpMembers:
            U.append(GrpLeader)
        for X in GrpMembers:
            if X not in U:
                U.append(X)
        U = [X for X in U if Yu(X)]
        if not EmoteFan:
            U = [Aid]
        elif Aid not in U:
            U.append(Aid)
    else:
        Prt("No Players => Emoting On Self Only")
        U = [Aid]
    LEmoteAt = _t.monotonic()
    Prt(f"Emote All => Emote Id {E}, Targets {len(U)}")
    Prt(f"Players: {TeamStr(U)}")
    for X in U:
        if Tf:
            await Dt(X, E)
        else:
            await De(X, E)
        await asyncio.sleep(0.15)


async def Ae(P, Tf=False):

    import time as _t
    global LEmoteId
    if not EmoteAuto:
        Prt("Auto Emote Off, Type Auto To Enable")
        return
    F, _Sc = ParseNtf(P)
    Nt = Fv(F, 1)
    Seen = Em(F)
    if Seen:
        LEmoteId = Seen
    if EmoteCd and _t.monotonic() - LEmoteAt < EmoteCd:
        Prt(f"Cooldown => {EmoteCd}s Skipped")
        return
    Prt(f"Notifier => {Tt(Nt)}, Their Emote {Seen}, "
              f"Reply => {EmoteReplyId} On All Players")
    await El(EmoteReplyId, Tf)


async def Gh(P):

    try:
        await Gh2(P)
    except Exception:
        import traceback
        Path = Dmp("error", P)
        Prt(f"Ntf Error => {traceback.format_exc(limit=1).strip().splitlines()[-1]}")
        Prt(f"Payload Saved => {Path}")
        traceback.print_exc(limit=3)


async def Gh2(P):

    global GrpCode, GrpLeader, GrpJoined, GrpId
    F, Sc = ParseNtf(P)
    if not isinstance(Sc, int):

        for k in sorted(F.keys()):
            V = Fv(F, k)
            if isinstance(V, int) and V in GroupNtfNames and V > 0:
                Sc = V
                Prt(f"Subcmd Taken From Field {k}")
                break
    if not isinstance(Sc, int):
        Path = Dmp("unknown", P)
        Prt(f"Online Ntf Unknown Shape => Len {len(P)}, "
              f"Head {P[:48].hex()}, Payload Saved {Path}")
        return
    Nt = Fv(F, 1)
    Lb = GroupNtfNames.get(Sc, f"GROUP_CMD({Sc})")
    Prt(f"{Lb} => Notifier {Tt(Nt)}, Len {len(P)}")

    if Sc in (6, 44):
        Pj(P)
    elif Sc == 32:
        C = CodeOf(Gp(F)) or Kd(Oi(F)) or Kd(F)
        if C:
            GrpCode = C
        Prt(f"Team Code => {GrpCode}")
    elif Sc == 22:
        await Ae(P, False)
    elif Sc == 89:
        await Ae(P, False)
    elif Sc in (21, 88):
        Prt("Emote Request Echo Ignored")
    elif Sc in (8, 35):

        Old = dict(GrpMembers)
        G = Gp(F)
        New = GMem(G) if G else {}
        Chain = [G, F] if G else []
        if not New:
            New, Chain = MemberList(F)
            if not Chain:
                G5 = Oi(F)
                if isinstance(G5, dict) and G5 is not F:
                    Chain = [G5, F]
        Lv, Why = LeaverOf(F, Chain, Old, New, Nt)
        if New:
            if Lv and Lv[0] in New:
                New.pop(Lv[0], None)
            if (Aid and Aid in GrpMembers and Aid not in New
                    and Aid not in Lv and Aid != Nt):
                New[Aid] = GrpMembers[Aid]
            SetPlayers(New, True)
            for U in Lv:
                GrpMembers.pop(U, None)
        else:
            for U in Lv:
                GrpMembers.pop(U, None)
        Blk = Fv(F, 5)
        if isinstance(Blk, bytes):
            Blk = Dgr(Blk)
        if not isinstance(Blk, dict):
            Blk = F
        Reason = Fv(Blk, 2)
        if not isinstance(Reason, int):
            Reason = None
        Act = "Kicked" if Sc == 35 else "Left"
        Prt(f"{Act} => {TeamStr(Lv) if Lv else 'Leaver Unknown'}, "
              f"Reason {Reason}, By {Tt(Nt)}, {Why}")
        Prt(f"Team Now => {len(GrpMembers)} Players: {TeamStr(list(GrpMembers))}")
        if New:
            Prt("Players Refreshed From The Ntf Snapshot")
        else:
            Prt("No Member List In The Ntf, Removed From The Old Players")
        if Aid and Aid not in GrpMembers:
            GrpJoined = False
            Prt("You Are No Longer In The Team")
        if not Lv:
            Path = Dmp("leave", P)
            Prt(f"Could Not Tell Who Left => Payload Saved {Path}")
    elif Sc == 13:
        GrpMembers.clear()
        GrpLeader = GrpId = GrpCode = None
        GrpJoined = False
        Prt("Group Dismissed => Players Cleared")
    elif Sc in (57, 58):
        for C in Fu(F):
            if C and C != Nt:
                GrpLeader = C
                break
        Prt(f"New Leader => {Tt(GrpLeader)}")
    elif Sc == 15:
        G = Gp(F)
        New = GMem(G) if G else {}
        Chain = [G, F] if G else []
        if G:
            Gid = Fv(G, GInfoF["id"])
            if Yu(Gid):
                GrpId = Gid
            C = CodeOf(G)
            if C:
                GrpCode = C
        if not New:
            New, Chain = MemberList(F)
        if New:
            Leader = GrpId if (GrpId and GrpId in New) else LeaderOf(Chain, New)
            if not Leader:
                Leader = next(iter(New))
            if Leader:
                GrpLeader = Leader
                New.setdefault(Leader, {"uid": Leader, "nick": None, "lvl": None,
                                        "rank": None, "raw": {}})
            SetPlayers(New, True)
            Prt(f"Group Info => {len(GrpMembers)} Players")
            Prt(f"Players: {TeamStr(list(GrpMembers))}")
    elif Sc == 34:
        Prt("Join Request")
    else:

        G = Gp(F)
        Sync = GMem(G) if G else {}
        if G:
            Gid = Fv(G, GInfoF["id"])
            if Yu(Gid):
                GrpId = Gid
            C = CodeOf(G)
            if C:
                GrpCode = C
        if not Sync:
            Sync, _C = MemberList(F)
        if len(Sync) >= 1:
            Bef = len(GrpMembers)
            SetPlayers(Sync, False)
            Prt(f"Players Sync => {Bef} To {len(GrpMembers)}")
            Prt(f"Players: {TeamStr(list(GrpMembers))}")


async def Rx(Bf):

    while len(Bf) >= 5:
        Ty = Bf[0]
        L = int.from_bytes(Bf[1:5], "big")
        Hdr = 5
        if (L == 0 or L > 65535 or Bf[1] == 0) and 10 <= Bf[1] <= 40 and len(Bf) >= 6:
            L2 = int.from_bytes(Bf[2:6], "big")
            if 0 < L2 <= 65535:
                Hdr, L = 6, L2
        if L <= 0 or L > 65535:
            Bf = Bf[1:]
            continue
        if len(Bf) < Hdr + L:
            return Bf
        Pl = Bf[Hdr:Hdr + L]
        Bf = Bf[Hdr + L:]
        if Ty == 5:
            try:
                await Gh(Pl)
            except Exception as e:
                Prt(f"Ntf Error => {e}")
    return Bf


def Gtp(gid=None):

    G = int(gid or GrpId or GrpLeader or 0)
    F = {1: 14, 2: {1: G}}
    P = Proto(F).hex()
    r = str(Reg or "IND").lower()
    O = "0514" if r == "ind" else "0519" if r == "bd" else "0515"
    return Pkt(P, O, Kb, Iv)


async def Sg(gid=None):

    if not OW:
        Prt("Online Not Connected")
        return False
    if not (gid or GrpId or GrpLeader):
        Prt("No Group Id, Use Join <TeamCode> First")
        return False
    try:
        OW.write(Gtp(gid)); await OW.drain()
        Prt(f"Group Info Request Sent => Group Id {gid or GrpId or GrpLeader}")
        return True
    except Exception as e:
        Prt(f"Group Info Error {e}")
        return False


def Et2(tu, ei):

    F = {1: 88, 2: {1: 804266360, 2: 909000001, 5: {1: int(tu), 3: int(ei)}}}
    P = Proto(F).hex()
    r = str(Reg or "IND").lower()
    O = "0514" if r == "ind" else "0519" if r == "bd" else "0515"
    return Pkt(P, O, Kb, Iv)


async def Dt(tu, ei):

    import asyncio
    if not OW:
        Prt("Online Not Connected")
        return False
    try:
        OW.write(Et2(tu, ei))
        await OW.drain()
        Prt(f"Transform Emote Sent => Emote Id {ei}, Target {tu}")
        return True
    except Exception as e:
        Prt(f"Transform Emote Error {e}")
        return False


async def Ton(ip, pt, ah):
    import asyncio
    global OW
    Prt(f"Online Connecting => Ip {ip}, Port {pt}")
    while True:
        try:
            rd, wr = await asyncio.open_connection(ip, int(pt))
            OW = wr
            wr.write(bytes.fromhex(ah)); await wr.drain()
            Prt("Tcp Online")

            async def hb():
                while True:
                    try:
                        await asyncio.sleep(30)
                        if OW:
                            OW.write(bytes.fromhex("0219"))
                            await OW.drain()
                    except Exception: break
            asyncio.create_task(hb())

            global RxBuf
            while True:
                Ch = await rd.read(9999)
                if not Ch: break
                RxBuf = await Rx(RxBuf + Ch)

        except Exception as e:
            Prt(f"Online Error {e}")
            OW = None
        await asyncio.sleep(2)
async def Tch(ip, pt, ah):
    import asyncio
    global CW
    Prt(f"Chat Connecting => Ip {ip}, Port {pt}")
    while True:
        try:
            rd, wr = await asyncio.open_connection(ip, int(pt))
            CW = wr
            wr.write(bytes.fromhex(ah)); await wr.drain()
            Cr.set()
            Prt("Tcp Chat Auth Done")

            async def hb():
                while True:
                    try:
                        await asyncio.sleep(30)
                        if CW:
                            CW.write(bytes.fromhex("0219"))
                            await CW.drain()
                    except Exception: break
            asyncio.create_task(hb())

            while True:
                if not await rd.read(9999): break

        except Exception as e:
            Prt(f"Chat Error {e}")
            CW = None
        await asyncio.sleep(2)
async def Lg():
    import asyncio
    global Aid, Nick, Jwt, Srv, Reg, Kb, Iv, Ts, Cv, Cr

    Cr = asyncio.Event()

    Prt(f"Getting Token For Account => {Uid}")
    at, oi, pl = await Gt(Uid, Pw)
    if not at:
        Prt("Token Request Failed")
        return False

    p1 = Mlp(oi, at, pl, Gv)
    ml = await Ml(p1, Lf, Rv)
    if not ml:
        Prt("Major Login Failed => Account Banned Or Not Registered")
        return False

    Aid = ml.account_id
    Reg = ml.lock_region or "IND"
    Jwt = ml.token
    Srv = ml.server_url or "https://clientbp.ggpolarbear.com"
    Ts = ml.kts
    Cv = Gv

    ak = getattr(ml, "ak", b"")
    aiv = getattr(ml, "aiv", b"")
    if not ak or not aiv:
        Prt("No Key And Iv In Major Login Res")
        return False
    Kb = ak if isinstance(ak, bytes) else bytes.fromhex(ak)
    Iv = aiv if isinstance(aiv, bytes) else bytes.fromhex(aiv)

    Prt(f"Major Login Done => Uid {Aid}, Region {Reg}")

    p2 = Ldp(oi, at, pl, Gv)
    ld = await Gld(p2, Jwt, Srv, Rv)
    if not ld:
        Prt("Get Login Data Failed")
        return False

    Nick = ld.get("Nm", "") or ""
    oip = ld.get("Oip", "") or ""
    aip = ld.get("Aip", "") or ""

    Prt(f"Get Login Data Done => Name {Nick}, Online Ip {oip}, Account Ip {aip}")

    if not oip or ":" not in oip:
        Prt("Online Ip Port Missing Or Invalid")
        return False

    op, opt = oip.split(":")
    aon = Ato(Aid, Jwt, Ts, Kb, Iv)
    asyncio.create_task(Ton(op, opt, aon))

    if aip and ":" in aip:
        cp, cpt = aip.split(":")
        ach = Atc(Aid, Jwt, Ts, Kb, Iv)
        asyncio.create_task(Tch(cp, cpt, ach))
        try:
            await asyncio.wait_for(Cr.wait(), timeout=8)
        except asyncio.TimeoutError:
            Prt("Chat Auth Slow")
    else:
        Prt("No Chat Address, Skipping Chat")

    await asyncio.sleep(1.5)
    Prt("Login Ready")
    return True
async def Dj(c):
    global Tc, GrpCode
    if not OW:
        Prt("Online Not Connected")
        return
    c = str(c).upper().strip()
    try:
        OW.write(Jtp(c)); await OW.drain()
        Tc = c
        GrpCode = c
        Prt(f"Team Join Sent => {c}, Waiting For Join Ntf")
    except Exception as e:
        Prt(f"Team Join Error {e}")
async def Dl():
    global Tc
    if not OW:
        Prt("Online Not Connected")
        return
    try:
        OW.write(Ltp()); await OW.drain()
        Tc = None
        Prt("Team Leave Sent")
    except Exception as e:
        Prt(f"Team Leave Error {e}")
async def De(tu, ei):
    if not OW:
        Prt("Online Not Connected")
        return False
    try:
        OW.write(Etp(tu, ei))
        await OW.drain()
        Prt(f"Emote Sent => Emote Id {ei}, Target {tu}")
        return True
    except Exception as e:
        Prt(f"Emote Error {e}")
        return False
async def Ds(tu, ei, n):
    import asyncio
    n = max(1, min(n, 50))
    for _ in range(n):
        await De(tu, ei)
        await asyncio.sleep(0.15)
def Ps():
    Prt(f"InGameUid => {Aid}")
    Prt(f"InGameName => {Nick}")
    Prt(f"Region => {Reg}")
def Hp():

    Cmds = [
        ("Join <TeamCode> => Join A Team"),
        ("Emote <Uid> <EmoteId> => Send Emote To One Player"),
        ("BotEmote <EmoteId> => Emote On Yourself"),
        ("SpamEmote <Uid> <EmoteId> <Times> => Repeat An Emote"),
        ("AllEmote <EmoteId> => Emote On Leader And All Players"),
        ("AllTransform <EmoteId> => Transform Emote On All Players"),
        ("<EmoteId> => Same As AllEmote"),
        ("Members => Show Team And Players"),
        ("Sync Or Team => Ask Server For Group Info"),
        ("Auto => Toggle Emote On Every Emote Ntf"),
        ("Fan => Toggle Emote On Every Player"),
        ("Rid <EmoteId> => Reply Emote On An Emote Ntf"),
        ("Cd <Seconds> => Auto Emote Cooldown, Zero Means None"),
        ("Leave => Leave The Team"),
        ("Exit Or Quit => Close The Bot"),
    ]
    Rows = []
    for E in Cmds:
        if isinstance(E, str):
            C, _S, D = E.partition(" => ")
        else:
            C, D = (list(E) + ["", ""])[:2]
        Rows.append((C.strip(), str(D).strip()))
    Prt("Cmds")
    for C, D in Rows:
        Prt(f"{C} => {D}" if D else C)
    Prt()


async def Do(ln):
    import os
    ps = ln.strip().split()
    if not ps:
        return
    c = ps[0].lower(); a = ps[1:]
    global EmoteAuto, EmoteFan, EmoteCd, EmoteReplyId

    if c in ("/quit","/q","quit","exit","/x"):  Prt("bye"); os._exit(0)
    elif c in ("/help","help","?","h","cmds","/cmds"):  Hp()
    elif c in ("/join","join") and a:           await Dj(a[0])
    elif c in ("/exit","/leave","leave"):       await Dl()
    elif c in ("/e","emote") and len(a) >= 2:
        try:    await De(int(a[0]), int(a[1]))
        except: Prt("Usage: Emote <InGameUid> <EmoteId>")
    elif c in ("/em","botemote","botem") and a:
        try:    await De(Aid, int(a[0]))
        except: Prt("Usage: BotEmote <EmoteId>")
    elif c in ("/spam","spamemote","spam") and len(a) >= 3:
        try:    await Ds(int(a[0]), int(a[1]), int(a[2]))
        except: Prt("Usage: SpamEmote <InGameUid> <EmoteId> <Times>")
    elif c in ("/all","alle","allemote","emoteall") and a:
        try:    await El(int(a[0]))
        except: Prt("Usage: AllEmote <EmoteId>")
    elif c in ("/allt","alltransform","transformall") and a:
        try:    await El(int(a[0]), True)
        except: Prt("Usage: AllTransform <EmoteId>")
    elif c in ("/members","members","roster","/roster"):
        Nm()
    elif c in ("/auto","auto"):
        EmoteAuto = not EmoteAuto
        Prt(f"Auto Emote => {EmoteAuto}")
    elif c in ("/fan","fan","emotefan"):
        EmoteFan = not EmoteFan
        Prt(f"Emote On Every Player => {EmoteFan}")
    elif c in ("/cd","cd","cooldown") and a:
        try:
            EmoteCd = float(a[0]); Prt(f"Emote Cooldown => {EmoteCd}s")
        except: Prt("Usage: Cd <Seconds>")
    elif c in ("/rid","rid","replyid","emotereply") and a:
        try:
            EmoteReplyId = int(a[0]); Prt(f"Emote Reply Id => {EmoteReplyId}")
        except: Prt("Usage: Rid <EmoteId>")
    elif c in ("/sync","sync","team","/team","who","/who"):
        await Sg(a[0] if a else None)
    elif c.isdigit():
        await El(int(c))
    elif c in ("/ping","ping"):
        await De(Aid, 909000001)
    else:
        Prt("Unknown Command => Cmds For Help")


def Prt(*A, **K):
    G = globals()
    if not G.get("PRaw"):
        print(*A, **K)
        return
    import sys
    Lk = G.get("PLock")
    if Lk:
        Lk.acquire()
    try:
        sys.stdout.write("\r\033[2K")
        print(*A, **K)
        sys.stdout.write("=> " + G.get("PBuf", ""))
        sys.stdout.flush()
    finally:
        if Lk:
            Lk.release()


def Trm(On):
    import sys
    G = globals()
    try:
        import termios, tty
        if not (sys.stdin.isatty() and sys.stdout.isatty()):
            return False
        if On:
            G["TSave"] = termios.tcgetattr(sys.stdin.fileno())
            tty.setcbreak(sys.stdin.fileno())
            G["PRaw"] = True
        else:
            if "TSave" in G:
                termios.tcsetattr(sys.stdin.fileno(), termios.TCSADRAIN, G["TSave"])
            G["PRaw"] = False
        return True
    except Exception:
        G["PRaw"] = False
        return False


def RS(Loop):
    import os
    import sys
    G = globals()
    while G.get("PRaw"):
        try:
            C = os.read(0, 1)
        except Exception:
            break
        if not C:
            break
        Ch = C.decode("utf-8", "ignore")
        with G["PLock"]:
            if Ch in ("\r", "\n"):
                G["PLines"].append(G["PBuf"])
                G["PBuf"] = ""
                sys.stdout.write("\n")
                Loop.call_soon_threadsafe(G["PEv"].set)
            elif Ch in ("\x7f", "\x08"):
                if G["PBuf"]:
                    G["PBuf"] = G["PBuf"][:-1]
                    sys.stdout.write("\b \b")
            elif Ch == "\x03":
                G["PEv"].set()
                break
            elif Ch >= " ":
                G["PBuf"] += Ch
                sys.stdout.write(Ch)
        sys.stdout.flush()


async def Cl():
    import asyncio
    import sys
    import threading
    G = globals()
    if not Trm(True):
        while True:
            try:
                ln = await asyncio.get_event_loop().run_in_executor(None, input, "=> ")
            except (EOFError, KeyboardInterrupt):
                break
            await Do(ln)
        return
    G["PLines"] = []
    G["PBuf"] = ""
    G["PLock"] = threading.Lock()
    G["PEv"] = asyncio.Event()
    sys.stdout.write("=> ")
    sys.stdout.flush()
    threading.Thread(target=RS, args=(asyncio.get_event_loop(),), daemon=True).start()
    try:
        while True:
            await G["PEv"].wait()
            G["PEv"].clear()
            while G["PLines"]:
                await Do(G["PLines"].pop(0))
    finally:
        Trm(False)


async def Mn():
    import asyncio
    Prt("Vai X Tcp")
    if not await Lg():
        Prt("Login Failed, Exiting")
        return
    Ps()
    Hp()
    await Cl()
if __name__ == "__main__":
    import asyncio
    try: asyncio.run(Mn())
    except KeyboardInterrupt: Prt("Done")