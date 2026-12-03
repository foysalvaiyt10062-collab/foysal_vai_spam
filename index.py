from flask import Flask, request, jsonify
import os, json, requests, time, ssl, random, socket, threading, urllib3
from Crypto.Util.Padding import pad, unpad
from Crypto.Cipher import AES

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

app = Flask(__name__)

xK, xV = b'Yg&tc%DEuh6%Zc^8', b'6oyZDr22E3ychjM%'

# ================= PROTOBUF & ENCRYPTION HELPERS =================
def EnV_VaRiAnT(n):
    d = []
    while True:
        b = n & 0x7F
        n >>= 7
        if n: b |= 0x80
        d.append(b)
        if not n: break
    return bytes(d)

def ProToBuF(Fields):
    p = bytearray()
    for f, v in Fields.items():
        if isinstance(v, bool):
            p.extend(EnV_VaRiAnT((f << 3) | 0)); p.extend(EnV_VaRiAnT(1 if v else 0))
        elif isinstance(v, int):
            p.extend(EnV_VaRiAnT((f << 3) | 0)); p.extend(EnV_VaRiAnT(v))
        elif isinstance(v, str):
            d = v.encode(); p.extend(EnV_VaRiAnT((f << 3) | 2)); p.extend(EnV_VaRiAnT(len(d))); p.extend(d)
        elif isinstance(v, (bytes, bytearray)):
            d = bytes(v); p.extend(EnV_VaRiAnT((f << 3) | 2)); p.extend(EnV_VaRiAnT(len(d))); p.extend(d)
    return bytes(p)

def Read_VaRiAnT(data, pos):
    result = 0; shift = 0
    while pos < len(data):
        b = data[pos]; pos += 1; result |= (b & 0x7F) << shift
        if not (b & 0x80): break
        shift += 7
    return result, pos

def Parse_ProToBuF(data):
    fields = {}; pos = 0; n = len(data)
    while pos < n:
        try: key, pos = Read_VaRiAnT(data, pos)
        except: break
        fn = key >> 3; wt = key & 0x07
        try:
            if wt == 0: val, pos = Read_VaRiAnT(data, pos)
            elif wt == 2: ln, pos = Read_VaRiAnT(data, pos); val = data[pos:pos + ln]; pos += ln
            elif wt == 5: val = data[pos:pos + 4]; pos += 4
            elif wt == 1: val = data[pos:pos + 8]; pos += 8
            else: break
        except: break
        fields.setdefault(fn, []).append(val)
    return fields

def Ua():
    return random.choice(['4.0.18P6','4.0.19P7','4.0.20P1','4.1.0P3','4.1.5P2','4.2.1P8','4.2.3P1','5.0.1B2','5.0.2P4','5.1.0P1','5.2.0B1','5.2.5P3','5.3.0B1','5.3.2P2','5.4.0P1','5.4.3B2','5.5.0P1','5.5.2P3'])

def EnC_PacKeT(HeX, K, V):
    return AES.new(K, AES.MODE_CBC, V).encrypt(pad(bytes.fromhex(HeX), 16)).hex()

def EnC_Vr(N):
    H = []
    while True:
        BesTo = N & 0x7F
        N >>= 7
        if N: BesTo |= 0x80
        H.append(BesTo)
        if not N: break
    return bytes(H)

def CrEaTe_VarianT(field_number, value):
    return EnC_Vr((field_number << 3) | 0) + EnC_Vr(value)

def CrEaTe_LenGTh(field_number, value):
    encoded_value = value.encode() if isinstance(value, str) else value
    return EnC_Vr((field_number << 3) | 2) + EnC_Vr(len(encoded_value)) + encoded_value

def CrEaTe_ProTo(fields):
    packet = bytearray()
    for field, value in fields.items():
        if isinstance(value, dict):
            packet.extend(CrEaTe_LenGTh(field, CrEaTe_ProTo(value)))
        elif isinstance(value, int):
            packet.extend(CrEaTe_VarianT(field, value))
        elif isinstance(value, str) or isinstance(value, bytes):
            packet.extend(CrEaTe_LenGTh(field, value))
    return packet

def DecodE_HeX(H):
    F = str(hex(H))[2:]
    return "0" + F if len(F) == 1 else F

def GeneRaTePk(Pk, N, K, V):
    PkEnc = EnC_PacKeT(Pk, K, V)
    _ = DecodE_HeX(int(len(PkEnc) // 2))
    if len(_) == 2: HeadEr = N + "000000"
    elif len(_) == 3: HeadEr = N + "00000"
    elif len(_) == 4: HeadEr = N + "0000"
    elif len(_) == 5: HeadEr = N + "000"
    else: HeadEr = N + "00000"
    return bytes.fromhex(HeadEr + _ + PkEnc)

def SendSq(bot_uid, uid, K, V):
    Vals = [1048576, 32768, 2048, 64, 11233, 262144]
    r = random.choice(Vals)
    fields = {1: 33, 2: {1: int(uid), 2: "ME", 3: 1, 4: 1, 6: "yyt", 7: 330, 8: 1000, 9: 100, 10: "DZ", 12: 1, 13: int(uid), 16: 1, 17: {2: 159, 4: "y[WW", 6: 11, 8: "1.132.9", 9: 3, 10: 1}, 18: 306, 19: 18, 24: 902027027, 26: {}, 27: {1: 11, 2: int(bot_uid), 3: 1000}, 28: {}, 31: {1: 1, 2: r}, 32: r, 34: {1: int(bot_uid), 2: 8, 3: "\u0010\u0015\b\n\u000b\u0013\f\u000f\u0011\u0004\u0007\u0002\u0003\r\u000e\u0012\u0001\u0005\u0006"}}}
    return GeneRaTePk(str(CrEaTe_ProTo(fields).hex()), '0515', K, V)

def PyL(access_token, open_id):
    P = {}
    P[3] = time.strftime("%Y-%m-%d %H:%M:%S"); P[4]="free fire"; P[5]=1; P[7]="1.132.9"
    P[8]="Android OS 14 / API-34 (UP1A.231005.007/V816.0.15.0.UNQMIXM)"
    P[9]="Handheld"; P[10]="Grameenphone"; P[11]="CarrierDataNetwork"
    P[12]=1666; P[13]=750; P[14]="352"; P[15]="ARM64 FP ASIMD AES | 2400 | 8"
    P[16]=5563; P[17]="Mali-G57 MC2"; P[18]="OpenGL ES 3.2 v1.r32p1-01eac0.0a0b917d9265b4c01be9925306306139"
    P[19]="Google|9cc73f7a-91f6-40f6-87ec-5b67e597eb8c"; P[20]="59.152.5.188"; P[21]="en"; P[22]=open_id; P[23]="8"; P[24]="Handheld"
    P[25]="Xiaomi 2312DRAABI"; P[26]="BD"; P[29]=access_token; P[30]=1; P[41]="Grameenphone"; P[42]="Cellular"
    P[57]="7428b253defc164018c604a1ebbfebdf"; P[60]=109685; P[61]=58294; P[62]=797; P[63]=18000; P[64]=58818; P[65]=109685
    P[66]=58818; P[67]=109685; P[73]=2; P[74]="/data/app/~~cqQgpdMykLQEM3odipXatw==/com.dts.freefireth-G6e5yOt1dtuXG5Ambhj18g==/lib/arm64"
    P[76]=1; P[77]="b8e0cd5e295eee42f5860d3c86e483dd|/data/app/~~cqQgpdMykLQEM3odipXatw==/com.dts.freefireth-G6e5yOt1dtuXG5Ambhj18g==/base.apk"
    P[78]=3; P[79]=2; P[81]="64"; P[83]="2019121229"; P[85]=3; P[86]="OpenGLES2"; P[87]=4095; P[88]=8
    P[89]=b"FwQVTgUPX1UaUllDDwcWCRBpWAUOUgsvA1snWlBaO1kFYg=="; P[90]="Dhaka"; P[91]="C"; P[92]=8043; P[93]="android"
    P[94]="KqsHT4XbSZhqerDNUhjbS3DxG/4+I62zQU2tZFJN91kBUICAlZ5yujshLKvjlk/KiShfKfis8EeB1PMhFHIodWPncZC4fCHYF3TcTwNj95aWY/S3"
    P[95]=111207; P[96]='{"cur_rate":[60,90,120],"support_etc2":false}'; P[97]=1; P[98]=1; P[99]="4"; P[100]="4"; P[102]="GQ]        e"; P[103]=1
    P[104]=45174; P[105]=1; P[106]="https://dl-bs.ggpolarbear.com/live/ABHotUpdates/|https://core-bs.ggpolarbear.com/live/ABHotUpdates/|a4332cb1c1a84e51dd77441e4856ed5a"; P[107]="1.9393e7b8e53e8aeb"
    return AES.new(xK, AES.MODE_CBC, xV).encrypt(pad(ProToBuF(P), 16))

def Strip_MajorLogin_Prefix(body):
    if len(body) <= 64: return body
    try:
        if 8 in Parse_ProToBuF(body): return body
    except: pass
    try:
        if 8 in Parse_ProToBuF(body[64:]): return body[64:]
    except: pass
    return body[64:]

def GeT_AccEss(uid, password):
    url = "https://100067.connect.garena.com/api/v2/oauth/guest/token:grant"
    headers = {"User-Agent": Ua(), "Content-Type": "application/json; charset=utf-8"}
    try:
        R = requests.post(url, headers=headers, json={"client_id": 100067, "client_secret": "2ee44819e9b4598845141067b281621874d0d5d7af9d8f7e00c1e54715b7d1e3", "client_type": 2, "device_id": "", "password": password, "response_type": "token", "uid": int(uid)}, verify=False, timeout=15)
    except: return None
    if R.status_code not in (200, 201): return None
    try: J = R.json()
    except: return None
    if J.get("code") != 0: return None
    d = J.get("data", {})
    return {"access_token": d.get("access_token"), "open_id": d.get("open_id")}

def MajorLogin(Payload):
    url = "https://loginbp.ppmainecoonghj.com/MajorLogin"
    headers = {"User-Agent": "UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)", "Accept": "*/*", "Accept-Encoding": "deflate, gzip", "X-GA-SV": str(int(time.time())), "Authorization": "Bearer ", "X-GA": "v1 1", "ReleaseVersion": "OB55", "Content-Type": "application/x-www-form-urlencoded", "X-Unity-Version": "2018.4.12f1"}
    try: R = requests.post(url, headers=headers, data=Payload, verify=False, timeout=15)
    except: return None
    return R.content if R.status_code in (200, 201) and R.content else None

def GeTLoginDaTa(client_url, payload, jwt):
    url = f"{client_url}/GetLoginData"
    headers = {"User-Agent": "UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)", "Accept": "*/*", "Accept-Encoding": "deflate, gzip", "X-GA-SV": str(int(time.time())), "Authorization": f"Bearer {jwt}", "X-GA": "v1 1", "ReleaseVersion": "OB55", "Content-Type": "application/x-www-form-urlencoded", "X-Unity-Version": "2018.4.12f1"}
    try: R = requests.post(url, headers=headers, data=payload, verify=False, timeout=15)
    except: return None
    return R.content if R.status_code == 200 and R.content else None

def _gv(fields, n):
    v = fields.get(n)
    if v is None: return None
    if isinstance(v, list): v = v[0]
    return v

def ExtractMajorLogin(ml_resp):
    body = Strip_MajorLogin_Prefix(ml_resp)
    f = Parse_ProToBuF(body)
    jwt_b = _gv(f, 8); url_b = _gv(f, 10); ts_v = _gv(f, 21); key_b = _gv(f, 22); iv_b = _gv(f, 23); acct_v = _gv(f, 1)
    jwt = jwt_b.decode() if isinstance(jwt_b, bytes) else jwt_b
    url = url_b.decode() if isinstance(url_b, bytes) else url_b
    ts = ts_v if isinstance(ts_v, int) else None
    acct = acct_v if isinstance(acct_v, int) else None
    if not jwt or not isinstance(key_b, bytes) or not isinstance(iv_b, bytes): return None
    return {"jwt": jwt, "url": url, "ts": ts, "key": key_b, "iv": iv_b, "account_id": acct}

def BuildAuthToken(uid, jwt_str, ts, key, iv, mode="online"):
    ah = f"{int(uid):x}"
    if len(ah) > 16: raise ValueError("uid hex too long")
    ah = ah.zfill(16)
    enc = AES.new(key, AES.MODE_CBC, iv).encrypt(pad(jwt_str.encode(), 16)).hex()
    th = f"{int(ts):x}"
    if len(th) % 2: th = "0" + th
    tsz = f"{len(enc)//2:02x}"
    pad_ = "00000" if mode == "chat" else "0000000000000"
    return f"9015{ah}{th}{pad_}{tsz}{enc}"

def _TuneSock(s):
    s.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)
    try:
        s.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPIDLE, 30)
        s.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPINTVL, 10)
        s.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPCNT, 3)
    except: pass

# ================= BACKGROUND WORKER LOGIC =================
def _Session(host, port, state, uid, jwt, ts, key, iv, mode, tag, target_uid):
    s = None
    try:
        s = socket.create_connection((host, int(port)), timeout=15)
        s.settimeout(20)
        _TuneSock(s)
        auth_hex = BuildAuthToken(uid, jwt, ts, key, iv, mode=mode)
        s.sendall(bytes.fromhex(auth_hex))
        state["ready"] = True
        state["online" if tag == "ChaT" else "online2"] = True
        time.sleep(1.0) # অথেনটিকেশন শেষে অপেক্ষা
        
        pkt = SendSq(uid, target_uid, key, iv)
        spam_count = 0
        SPAM_LIMIT = 50 # এখানে ৫০ বার পাঠানোর লিমিট দেওয়া হলো
        s.settimeout(1.0)
        
        while spam_count < SPAM_LIMIT:
            try:
                s.sendall(pkt)
                spam_count += 1
                state["sent"] = state.get("sent", 0) + 1
            except:
                return
            
            try:
                # সার্ভার রেসপন্স না দিলেও লুপ চলবে, কোনো ব্লক করবে না
                resp = s.recv(9999)
                if resp:
                    pass 
            except socket.timeout:
                pass
            except:
                return
            
            # গেমের স্প্যাম ফিল্টার এড়াতে ১.২ সেকেন্ড অপেক্ষা
            time.sleep(1.2) 
            
        return
    except:
        return
    finally:
        state["online" if tag == "ChaT" else "online2"] = False
        state["ready"] = False

def ChaT(host, port, state, uid, jwt, ts, key, iv, target_uid):
    _Session(host, port, state, uid, jwt, ts, key, iv, "online", "ChaT", target_uid)

def OnLinE(host2, port2, state, uid, jwt, ts, key, iv, target_uid):
    _Session(host2, port2, state, uid, jwt, ts, key, iv, "chat", "OnLinE", target_uid)

# ================= FLASK ROUTES =================
@app.route("/", methods=["GET"])
def home():
    return jsonify({"api": "Room Spam API", "status": "running"})

@app.route("/spam", methods=["GET"])
def handle_spam():
    uid = request.args.get("uid")
    pwd = request.args.get("pwd")
    target = request.args.get("target")

    if not all([uid, pwd, target]):
        return jsonify({"error": "uid, pwd, target প্যারামিটারগুলো দিতে হবে"}), 400

    try:
        td = GeT_AccEss(uid, pwd)
        if not td: return jsonify({"error": "OAuth Failed"}), 500
        
        access_token = td["access_token"]; open_id = td["open_id"]
        login_payload = PyL(access_token, open_id)
        ml = MajorLogin(login_payload)
        if not ml: return jsonify({"error": "MajorLogin Failed"}), 500

        ad = ExtractMajorLogin(ml)
        if not ad: return jsonify({"error": "Extract Login Failed"}), 500

        jwt = ad["jwt"]; ts = ad["ts"]; key = ad["key"]; iv = ad["iv"]
        url = ad["url"] or "https://clientbp.ppmainecoonghj.com"
        if not url.startswith(("http://", "https://")): url = "https://" + url
        account_id = ad["account_id"]

        ld = GeTLoginDaTa(url, login_payload, jwt)
        if not ld: return jsonify({"error": "GetLoginData Failed"}), 500

        gl = Parse_ProToBuF(ld)
        def gv(n):
            v = gl.get(n)
            if v is None: return None
            if isinstance(v, list): v = v[0]
            return v
        def gs(n):
            v = gv(n)
            return v.decode() if isinstance(v, bytes) else v

        func_addr = gs(14)
        info_addr = gs(32)
        if not func_addr or not info_addr: return jsonify({"error": "No ip:port found"}), 500
        
        ip, port = func_addr.split(":")
        ip2, port2 = info_addr.split(":")

        if not account_id: account_id = gv(1) or gv(5) or 0
        state = {"sent": 0, "online": False, "online2": False, "ready": False}
        
        # ব্যাকগ্রাউন্ডে থ্রেড শুরু করা
        t1 = threading.Thread(target=ChaT, args=(ip, port, state, account_id, jwt, ts, key, iv, target), daemon=True)
        t2 = threading.Thread(target=OnLinE, args=(ip2, port2, state, account_id, jwt, ts, key, iv, target), daemon=True)
        t1.start()
        t2.start()

        # সাথে সাথে রেসপন্স পাঠানো
        return jsonify({
            "status": "success",
            "message": "স্প্যাম প্রসেস ব্যাকগ্রাউন্ডে শুরু হয়েছে!",
            "target": target,
            "uid": uid
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)
