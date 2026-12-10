# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# कर्मवेद : अध्याय 2 : रात का अपने-आप सार
# https://github.com/Sangkrit-org/karmved

"""हर रविवार रात अपने-आप चलने वाला सप्ताह का सदाचार-सार (कर्मवेद, अध्याय 2)

बुद्धिवेद के dainik_saar.py जैसा ही; इसमें केवल पढ़ने वाला उपकरण है,
इसलिए यह बिना पूछे चल सकता है। पहले karmi_jod.py की पङ्क्तियाँ sahayak.py में जोड़ लो।
परिणाम: sahayak_data/karya/saptahik_YYYY-MM-DD.md
"""
from datetime import date

import ollama

from sahayak import KARYA, MODEL, sadachar_saransh

aaj = date.today()
saar = sadachar_saransh(7)

prashn = f"""आज {aaj.isoformat()} है। नीचे पिछले सात दिनों में मेरे चारों सदाचारों का प्रतिशत है।
तीन हिस्सों में छोटा सार लिखो:
1. कौन-सा सदाचार सब से अच्छा निभा, और कौन-सा सब से कमज़ोर
2. कमज़ोर सदाचार के लिए कल का एक छोटा, ठोस काम
3. एक पङ्क्ति का प्रोत्साहन
केवल नीचे दी गई जानकारी का प्रयोग करो।

{saar}"""

r = ollama.chat(model=MODEL, messages=[{"role": "user", "content": prashn}], think=False)
file = KARYA / f"saptahik_{aaj.isoformat()}.md"
file.write_text(f"# सप्ताह का सदाचार-सार, {aaj.isoformat()}\n\n{r.message.content}\n", encoding="utf-8")
print("सार बना:", file)
