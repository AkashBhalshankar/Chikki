"""Instant, polite replies to greetings, thanks and goodbyes.

These need no resume facts and no model, so they are answered at once (and the audio for each is cached after
the first time). Only a message that is nothing but the greeting counts: "thanks, now tell me about his
projects" goes to the model as usual.
"""

import random
import re

_FILLER = r"(?:\s+(?:so much|a lot|very much|chikki|again|buddy|bro|friend|there|everyone|all|to you|too))*"


def _pattern(words: str) -> re.Pattern:
    return re.compile(rf"^\s*(?:(?:ok|okay|hey|hi|so|well|great|cool|nice|alright)[\s,]+)?(?:{words}){_FILLER}[\s.!?,।]*$", re.IGNORECASE)


KINDS = {
    "thanks": (
        _pattern(r"thanks|thank you|thank u|thx|ty|many thanks|much appreciated|i appreciate it|ధన్యవాదాలు|థాంక్స్|థ్యాంక్స్|ధన్యవాదములు|धन्यवाद|शुक्रिया|थैंक्स|थैंक यू|थैंक"),
        "grateful",
        {
            "en-IN": [
                "You're very welcome! It was a pleasure. Is there anything else you'd like to know about Akash?",
                "Happy to help! If you'd like, I can tell you more about his projects or skills.",
            ],
            "te-IN": ["చాలా సంతోషం! ఆకాశ్ గురించి ఇంకేమైనా తెలుసుకోవాలనుకుంటే అడగండి."],
            "hi-IN": ["आपका बहुत स्वागत है! आकाश के बारे में कुछ और जानना हो तो ज़रूर पूछिए।"],
        },
    ),
    "bye": (
        _pattern(r"bye|goodbye|good bye|bye bye|see you|see ya|see you later|take care|good night|talk to you later|ttyl|that's all|that is all|that'?s it|i'?m done|శెలవు|బై|గుడ్ నైట్|अलविदा|बाय|गुड नाइट"),
        "happy",
        {
            "en-IN": [
                "Thank you for stopping by! If you'd like to reach Akash, the Contact button is right here. Take care!",
                "It was lovely talking with you. Have a wonderful day, and feel free to come back anytime!",
            ],
            "te-IN": ["వచ్చినందుకు ధన్యవాదాలు! ఆకాశ్‌ను సంప్రదించాలంటే Contact బటన్ ఇక్కడే ఉంది. జాగ్రత్త!"],
            "hi-IN": ["आने के लिए धन्यवाद! आकाश से संपर्क करना हो तो Contact बटन यहीं है। अपना ख्याल रखिए!"],
        },
    ),
    "how_are_you": (
        _pattern(r"how are you(?: doing)?(?: today| now| these days)?|how are u|how r u|how'?re you|how do you do|how'?s it going|how is it going|how'?s everything|what'?s up|whats up|sup|are you (?:ok|okay|fine|good|well)|how have you been|kaise ho|kaisi ho|kese ho|ela unnaru|ela unnavu|ela unnaru chikki|ఎలా ఉన్నారు|ఎలా ఉన్నావు|ఎలా ఉన్నారు చిక్కీ|कैसे हो|कैसी हो|आप कैसे हैं|आप कैसी हैं|क्या हाल है"),
        "happy",
        {
            "en-IN": [
                "I'm doing great, thank you for asking! How about you? Ask me anything about Akash whenever you like.",
                "Doing wonderful, thanks! And you? I'm ready whenever you want to hear about Akash's work.",
                "All good here, thank you! How are you? Go ahead and ask me about Akash's projects or skills.",
            ],
            "te-IN": ["నేను బాగున్నాను, అడిగినందుకు ధన్యవాదాలు! మీరు ఎలా ఉన్నారు? ఆకాశ్ గురించి ఏమైనా అడగండి."],
            "hi-IN": ["मैं बहुत अच्छी हूँ, पूछने के लिए धन्यवाद! आप कैसे हैं? आकाश के बारे में कुछ भी पूछिए।"],
        },
    ),
    "who_are_you": (
        _pattern(r"who are you|who are u|who r u|what are you|what is your name|what'?s your name|your name|are you (?:a )?(?:bot|robot|ai|real|human)|are you chikki|tum kaun ho|aap kaun hain|nuvvu evaru|meeru evaru"),
        "happy",
        {
            "en-IN": [
                "I'm Chikki, Akash's AI assistant. I'm not a person, but I can tell you about his work, projects and skills.",
                "I'm Chikki, an AI assistant built by Akash. Ask me about his experience, projects or skills.",
            ],
            "te-IN": ["నేను చిక్కీని, ఆకాశ్ AI అసిస్టెంట్‌ని. ఆయన పని, ప్రాజెక్టులు, నైపుణ్యాల గురించి అడగండి."],
            "hi-IN": ["मैं चिक्की हूँ, आकाश की AI असिस्टेंट। उनके काम, प्रोजेक्ट और स्किल्स के बारे में पूछिए।"],
        },
    ),
    "what_can_you_do": (
        _pattern(r"what can you do|what do you do|how can you help(?: me)?|how do you work|help|help me|what can i ask(?: you)?|what should i ask(?: you)?|what can u do"),
        "happy",
        {
            "en-IN": [
                "I can talk about Akash's experience, projects, skills and education, share his resume, or pass a message to him. Just ask, by voice or text.",
                "Ask me about Akash's work at UBS, his projects like Chikki and ShareInSync, or his skills. I can also send him a message.",
            ],
            "te-IN": ["ఆకాశ్ అనుభవం, ప్రాజెక్టులు, నైపుణ్యాల గురించి చెప్పగలను, రెజ్యూమ్ ఇవ్వగలను, ఆయనకు సందేశం కూడా పంపగలను."],
            "hi-IN": ["मैं आकाश के अनुभव, प्रोजेक्ट और स्किल्स के बारे में बता सकती हूँ, रिज़्यूमे दे सकती हूँ और उन्हें संदेश भी भेज सकती हूँ।"],
        },
    ),
    "praise": (
        _pattern(r"good job|great job|well done|nice one|awesome|amazing|excellent|wonderful|impressive|you'?re (?:great|good|awesome|amazing|smart)|you are (?:great|good|awesome|amazing|smart)|nice|good|great|cool|perfect|super|wow"),
        "happy",
        {
            "en-IN": [
                "Thank you, that's kind of you! Anything else you'd like to know about Akash?",
                "Glad you liked it! Ask me more about his projects or skills.",
            ],
            "te-IN": ["ధన్యవాదాలు, చాలా సంతోషం! ఆకాశ్ గురించి ఇంకేమైనా అడగండి."],
            "hi-IN": ["धन्यवाद, बहुत अच्छा लगा! आकाश के बारे में और कुछ पूछिए।"],
        },
    ),
    "hello": (
        _pattern(r"hi|hello|hey|hii+|heya|hey chikki|hello chikki|hi chikki|good morning|good afternoon|good evening|namaste|namaskar|నమస్తే|నమస్కారం|హలో|హాయ్|नमस्ते|नमस्कार|हेलो|हैलो|हाय"),
        "happy",
        {
            "en-IN": [
                "Hello, and welcome! I'm Chikki, Akash's assistant. What would you like to know about him?",
                "Hi there! Lovely to meet you. Ask me anything about Akash's work, projects or skills.",
            ],
            "te-IN": ["నమస్తే! నేను చిక్కీని, ఆకాశ్ అసిస్టెంట్‌ని. ఆయన గురించి ఏమి తెలుసుకోవాలనుకుంటున్నారు?"],
            "hi-IN": ["नमस्ते! मैं चिक्की हूँ, आकाश की असिस्टेंट। आप उनके बारे में क्या जानना चाहेंगे?"],
        },
    ),
}


def quick_reply(message: str, language: str = "en-IN", rng=random) -> str | None:
    """The full reply (with its hidden mood tag) for a plain greeting, thanks or goodbye, or None."""
    text = message.strip()
    if not text or len(text.split()) > 6:
        return None
    for pattern, mood, replies in KINDS.values():
        if pattern.match(text):
            options = replies.get(language) or replies["en-IN"]
            return f"[[mood:{mood}]] {rng.choice(options)}"
    return None
