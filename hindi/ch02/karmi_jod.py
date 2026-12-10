# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# कर्मवेद : अध्याय 2 : कर्मी : कर्मानुक्रम का सहायक
# https://github.com/Sangkrit-org/karmved

# कर्मवेद, अध्याय 2: ये पङ्क्तियाँ बुद्धिवेद के sahayak.py में,
# SWAROOP = {...} के बाद और def main() से पहले जोड़ो।
from datetime import timedelta

KARM_FILE = GHAR / "karm.csv"
SADACHAR = ["निर्मलन", "निरामिष", "कूटभेद", "लोकसंवाद"]
MAAN = {"हाँ": 1.0, "आधा": 0.5, "नहीं": 0.0}

def sadachar_darj(nirmalan: str, niramish: str, kootbhed: str, loksamvad: str) -> str:
    """आज के चारों सदाचार दर्ज करता है। हर मान हाँ, आधा या नहीं हो।

    Args:
      nirmalan: आज सफ़ाई की? हाँ, आधा या नहीं
      niramish: आज घर की रसोई का भोजन? हाँ, आधा या नहीं
      kootbhed: आज किसी समस्या का सूत्र खोजा या प्रोग्राम लिखा?
      loksamvad: आज लोकहित पर कुछ लिखा?
    """
    maan = [nirmalan, niramish, kootbhed, loksamvad]
    if any(m not in MAAN for m in maan):
        return "हर मान हाँ, आधा या नहीं होना चाहिए।"
    _jodo(KARM_FILE, ["तिथि"] + SADACHAR, [date.today().isoformat()] + maan)
    return "दर्ज किया: " + ", ".join(f"{s} {m}" for s, m in zip(SADACHAR, maan))

def sadachar_saransh(din: int = 7) -> str:
    """पिछले कुछ दिनों में हर सदाचार कितना निभा, प्रतिशत में बताता है।

    Args:
      din: कितने दिन देखने हैं, जैसे 7
    """
    se = (date.today() - timedelta(days=int(din) - 1)).isoformat()
    pankti = [k for k in _padho(KARM_FILE) if k["तिथि"] >= se]
    if not pankti:
        return f"पिछले {din} दिनों में कुछ दर्ज नहीं है।"
    nateeja = [f"{s}: {100 * sum(MAAN[k[s]] for k in pankti) / len(pankti):.0f}%" for s in SADACHAR]
    return f"{len(pankti)} दिन दर्ज:\n" + "\n".join(nateeja)

UPKARAN["sadachar_darj"] = sadachar_darj
UPKARAN["sadachar_saransh"] = sadachar_saransh
BINA_PUCHHE.add("sadachar_saransh")

SWAROOP["karmi"] = {
    "naam": "कर्मी",
    "kaam": ("तुम मेरे कर्मानुक्रम के सहायक हो। रात को मुझसे चारों सदाचार पूछ कर दर्ज करो, "
             "सप्ताह का सार बताओ, और जो सदाचार सब से कमज़ोर हो, उसके लिए कल का एक छोटा काम सुझाओ। "
             "कोई मान अनुमान से मत भरो, पूछ लो।"),
    "upkaran": ["aaj_ki_tithi", "sadachar_darj", "sadachar_saransh", "kaam_jodo", "file_likho"],
}
