"""Offline routing suggestions. Never launches agents or external actions."""
import json, re, sys
from pathlib import Path

CARDS = json.loads(Path(__file__).with_name('cards.json').read_text(encoding='utf8'))

SYNONYMS = {
    'blender': ['low poly', 'low-poly', 'פוליגון', 'פוליגונים', 'blender', 'בלנדר', 'modeling', 'מידול', '3d model', '3d modeling', 'סצנת 3d', 'מידול 3d', 'תלת מימד', 'תלת-מימד', '3d scene', '3d object', '3d mesh'],
    'textures': ['textures', 'טקסטור', 'חומרים', 'pbr', 'texture', 'roughness', 'מרקמים', 'טקסטורה', 'שיידר', 'shader', 'shaders', 'materials', 'albedo', 'normal map', 'uv map', 'uv mapping', 'uv unwrapping'],
    'geometry': ['geometry', 'geometry nodes', 'גיאומטריה', 'procedural', 'גיאומטריה נודס', 'גאומטריה', 'פרוצדורלי', 'procedural geometry', 'geom nodes'],
    'rig': ['rig', 'rigging', 'ריג', 'armature', 'שלד', 'ארמטורה', 'יצירת ריג', 'bone', 'bones', 'עצמות', 'skeleton'],
    'animation': ['קיפריימים', 'לופ', 'loop animation', 'animation', 'אנימציה', 'keyframe', 'loop', 'הנפשה', 'מונפש', 'הנפשת', 'קיפריים', 'קיפרימים', 'לולאה', 'animated', 'keyframes', 'keyframing'],
    'render': ['render', 'תאורה', 'רינדור', 'lighting', 'תאורות', 'רנדור', 'סצנת תאורה', 'illuminate', 'cycles', 'eevee', 'raytracing', 'ray tracing'],
    'web3d': ['web3d', 'glb', 'gltf', 'three.js', 'threejs', 'webgl', 'babylon', 'babylonjs', 'canvas3d', '3d web', 'web 3d'],
    'ui': ['landing page', 'עמוד נחיתה', 'ui', 'ui/ux', 'עיצוב', 'interface', 'dashboard', 'ממשק', 'user interface', 'ux', 'דשבורד', 'עיצוב ממשק', 'ui design', 'ux design', 'wireframe', 'wireframes', 'user experience'],
    'type': ['type', 'טיפוגרפיה', 'rtl', 'typography', 'פונט', 'פונטים', 'גופן', 'גופנים', 'hebrew text', 'rtl text', 'font', 'fonts', 'kerning', 'typesetting'],
    'access': ['access', 'נגישות', 'wcag', 'accessibility', 'מונגש', 'a11y', 'screen reader', 'קורא מסך', 'נגיש', 'הנגשה', 'screenreaders', 'aria'],
    'graphics': ['graphics', 'גרפיקה', 'poster', 'פוסטר', 'illustration', 'איור', 'איורים', 'כרזה', 'graphics composition', 'וקטור', 'vector', 'layout', 'איור וקטורי'],
    'motion': ['motion', 'מעברים', 'gsap', 'transition', 'אנימציות ממשק', 'transitions', 'אינטראקציות', 'micro-interactions', 'ui animation', 'framer-motion', 'motion design'],
    'figma': ['figma', 'פיגמה', 'fig jam', 'figjam', 'figma design'],
    'charts': ['line chart', 'bar chart', 'charts', 'גרפים', 'chart', 'גרף', 'דיאגרמה', 'דיאגרמות', 'visualization', 'visualising data', 'data viz', 'chart.js', 'd3', 'd3.js', 'plot', 'plots', 'plotting', 'תרשים', 'תרשימים'],
    'search': ['search', 'חיפוש', 'מחקר', 'research', 'בדיקת עובדות', 'מחקר מקורות', 'fact check', 'fact-checking', 'fact checking'],
    'ai': ['מודלי שפה', 'מודל שפה', 'language model', 'language models', 'open weights', 'ai', 'מודל', 'hugging face', 'llm', 'model card', 'בינה מלאכותית', 'מודל שפה', 'prompt engineering', 'huggingface', 'lora', 'fine-tuning', 'gpt', 'claude', 'transformers'],
    'asr': ['transcribe', 'transcribed', 'transcribing', 'subtitles', 'subtitle', 'כתוביות', 'כתובית', 'asr', 'תמלול', 'whisper', 'transcription', 'זיהוי דיבור', 'אודיו לטקסט', 'audio to text', 'speech to text', 'speech-to-text', 'stt'],
    'speech': ['speech', 'קריינות', 'tts', 'narration', 'טקסט לדיבור', 'text to speech', 'סינתזת דיבור', 'voice synthesis', 'voiceover', 'voice over', 'text-to-speech'],
    'image': ['תמונת', 'image', 'תמונה', 'image generation', 'diffusers', 'comfyui', 'מחולל תמונות', 'מחולל איורים', 'יצירת תמונה', 'midjourney', 'stable diffusion', 'flux', 'text-to-image', 'יצירת תמונות'],
    'video': ['video', 'וידאו', 'סרטון', 'video editing', 'ffmpeg', 'clip', 'clips', 'movie', 'animation video', 'סרטונים', 'וידיאו', 'footage', 'captions', 'caption', 'vertical video', 'short-form video', 'קליפ', 'קטע וידאו'],
    'eval': ['eval', 'הערכה', 'benchmark', 'evaluation', 'מטריקות', 'metrics', 'testing model', 'evaluation framework', 'בנצ\'מרק', 'בנצמרק', 'model evaluation'],
    'dataset': ['dataset', 'דאטהסט', 'נתונים', 'dataset preparation', 'corpus', 'קורפוס', 'מאגר נתונים', 'דאטה סט', 'datasets', 'data curation'],
    'security': ['credential', 'credentials', 'leaked', 'secret', 'security', 'privacy', 'פרטיות', 'אבטחה', 'gdpr', 'anonymization', 'אנונימיזציה', 'pii', 'redaction', 'הסתרת פרטים', 'אבטחת מידע', 'data privacy', 'מאובטח'],
    'code': ['code', 'python', 'javascript', 'typescript', 'react', 'קוד', 'כתיבת קוד', 'פיתוח', 'פונקציה', 'סקריפט', 'script'],
    'mcp': ['mcp', 'model context protocol', 'stdio', 'mcp server', 'mcp tool', 'mcp integration', 'fastmcp'],
    'qa': ['unit test', 'integration test', 'qa', 'בדיקות', 'test suite', 'testing', 'unit tests', 'integration tests', 'איכות', 'טסטים', 'בדיקות איכות', 'בדיקות תוכנה', 'test cases', 'automated tests'],
    'sound': ['מוזיקת', 'מוזיקה', 'music', 'sfx', 'צליל', 'צלילים', 'נקישה', 'רעש', 'sound effect', 'click sound', 'sound', 'sound design', 'sound effects', 'sfx', 'foley', 'music', 'chime', 'audio', 'wav', 'אפקטים קוליים', 'סאונד', 'עיצוב סאונד', 'אפקטים', 'שמע', 'מוזיקה', 'פסקול', 'עיצוב שמע']
}

for k, v in CARDS.items():
    extra = SYNONYMS.get(k, [])
    SYNONYMS[k] = list(dict.fromkeys(v['keywords'] + extra))

def _is_false_positive(key: str, term: str, text: str, m_start: int, m_end: int) -> bool:
    sub = text[max(0, m_start-30):min(len(text), m_end+30)]
    
    if key == 'code':
        if term == 'קוד':
            if re.search(r'קוד\s+פתוח|open[\s-]?source', sub):
                return True
    if key == 'type':
        if term == 'type':
            if re.search(r'\b(?:script|proto|typeof|data|file|mime|return|error|content|system|inference|cast|input|event|def)\b', sub):
                return True
    elif key == 'access':
        if term == 'access':
            acc_kw = r'\b(?:wcag|a11y|screen reader|screenreader|נגיש|נגישות|הנגשה|contrast|aria|accessibility|disab|keyboard|focus|alt text)\b'
            if not re.search(acc_kw, text):
                return True
    elif key == 'qa':
        if term in ('איכות', 'quality'):
            if re.search(r'(?:הגבוהה|גבוהה|תמונה|שמע|קול|וידאו|high|image|audio|video|picture|render)', sub):
                return True
    elif key == 'ai':
        if term in ('מודל', 'model'):
            if re.search(r'(?:עסקי|נתונים|כלכלי|מתמטי|פיננסי|business|data|financial|economic|mathematical|3d|blender|פוליגון|פוליגונים|poly|mesh|low)', sub):
                return True
    elif key == 'eval':
        if term == 'הערכה':
            if re.search(r'(?:מחיר|זמן|שווי|עלות|מחירים|זמנים|price|cost|time|value)', sub):
                return True
    elif key == 'dataset':
        if term == 'נתונים':
            if re.search(r'(?:אבטחת|בסיס|מערך|עיבוד|מאגר|database|security|protection|processing)', sub):
                return True
    elif key == 'speech':
        if term in ('speech', 'tts', 'קריינות', 'narration'):
            if re.search(r'\bspeech[\s\-]to[\s\-]text\b|אודיו לטקסט|\bstt\b|תמלול', text):
                return True
    elif key == 'charts':
        if term in ('גרף', 'charts', 'chart'):
            if re.search(r'מגרפה|גורף|הישג גורף', sub):
                return True
    elif key == 'textures':
        if term == 'חומרים':
            if re.search(r'(?:לימודיים|קריאה|עזר|גלם|קורס|גלעיניים)', sub):
                return True
    elif key == 'rig':
        if term == 'armature':
            if re.search(r'\b(?:motor|winding|electrical|voltage|current|magnetic|coil|stator)\b', sub):
                return True
    elif key == 'geometry':
        if term == 'procedural':
            if re.search(r'\b(?:rules|debate|law|vote|committee|policy|hearing|parliamentary)\b', sub):
                return True
    elif key == 'blender':
        if term == 'modeling':
            if re.search(r'\b(?:financial|spreadsheet|revenue|costs|excel|economic|business)\b', sub):
                return True
    elif key == 'motion':
        if term == 'transition':
            if re.search(r'\b(?:leadership|executive|career|phase|period|government|policy|organizational)\b', sub):
                return True
    elif key == 'image':
        if term == 'תמונה':
            if re.search(r'(?:עסקי|דוח|פעילות|מצב|תמונה מלאה)', sub):
                return True

    return False

def _is_negated(text: str, m_start: int, m_end: int) -> bool:
    pre_text = text[:m_start]
    clause = re.split(r'[\,\.\;\!\?\n\|]|\bbut\b|\bאבל\b|\bhowever\b|\bאלא\b|\brather\b', pre_text)[-1]
    
    neg_direct = (
        r'(?:\b(?:without|not|no|don\'t|dont|do not|never|exclude|excluding|except|skip|omit|drop|avoid|avoiding|free of|lack of|minus|remove|delete|cancel|no need for|dont need|do not need|bypassing|bypass)\b'
        r'|(?<![\u0590-\u05fe])[בלהמשכו]?(?:בלי|ללא|לא|אין|אל|להוציא|פרט ל|חוץ מ|למעט|אין צורך ב|ללא שום|בלתי|מבלי|לא כולל|חופשי מ|לוותר על|בטל|ביטול|בטלו)(?![\u0590-\u05fe]))\s*(?:[\w\u0590-\u05fe]+\s+){0,3}[בלהמשכו]?[-–]?$'
    )
    if re.search(neg_direct, clause):
        return True

    sub_direct = (
        r'(?:\b(?:instead of|rather than)\b'
        r'|(?:במקום))\s*(?:[\w\u0590-\u05fe]+\s+){0,2}$'
    )
    if re.search(sub_direct, clause):
        return True

    post_text = text[m_end:]
    post_clause = post_text.lstrip(' ,:;-')
    post_clause_head = re.split(r'[\.\;\!\?\n\|]', post_clause)[0]
    
    neg_post_pattern = (
        r'^\s*(?:(?::|-|\bis\b)\s*)?(?:\b(?:no|not needed|disabled|omitted|cancelled|false|none|off|scratch that|scrap that|never mind|cancel)\b'
        r'|(?:לא|ללא|אין צורך|מבוטל|מיותר))\b'
    )
    if re.search(neg_post_pattern, post_clause_head):
        return True

    if re.search(r'\b(?:scratch that|never mind|already completed|already done|בעצם לא|אבל בטלו)\b', post_text):
        return True

    return False

def route(brief: str, select: str = 'auto', reasons: bool = False) -> dict:
    if not brief.strip() or len(brief) > 20000:
        raise ValueError('Expected 1 to 20000 characters')
    
    if select == 'auto':
        # Remove code blocks and quoted slash commands
        text = re.sub(r'```.*?```', ' ', brief.lower(), flags=re.S)
        text = re.sub(r'["\'`“«״]\s*/[a-zA-Z0-9_-]+[^"\'`”»״]*["\'`”»״]', ' ', text, flags=re.S)
        
        # If instruction explicitly scopes task to "X only" / "רק X" / "X בלבד":
        # Handle "only X" or "X בלבד"
        scope_match = re.search(r'(?:only|רק)\s+([a-z0-9_\u0590-\u05fe\s]{2,30})|(?:צריך|משימה).*?(?:קוד|code|security|אבטחה)\s+(?:בלבד|only)', text)
        
        # Also clean single-quoted prompt text if explicitly passed as prompt/string
        text = re.sub(r'(?:prompt|string|קובץ|טקסט|הנחיה)\s*:\s*[\'"].*?[\'"]', ' ', text)
        
        matched_keys = []
        reasons_map = {}
        
        for k in CARDS.keys():
            terms = SYNONYMS.get(k, CARDS[k]['keywords'])
            found_valid_match = False
            best_term = None
            
            for term in terms:
                if term.isascii():
                    pattern = r'(?<![a-z0-9_])' + re.escape(term) + r'(?![a-z0-9_])'
                else:
                    prefix = r'(?:^|(?<=[^\u0590-\u05fe0-9a-z_]))(?:[בלהמשכו]|וב|ול|ומ|וש|וכ|וה|שב|של|מה)?'
                    suffix = r'(?:יות|ים|ות|יהם|ינו|כם|הם|נו|יו|ית|ה|ת)?(?![a-z0-9_\u0590-\u05fe])'
                    pattern = prefix + re.escape(term) + suffix
                
                # Check all occurrences of this term
                matches = list(re.finditer(pattern, text))
                if not matches:
                    continue
                    
                # If ANY occurrence is explicitly negated with direct negation like "not X", "don't need X", "בעצם לא X", "ללא X"
                # or if all matches are invalid, treat term as negated.
                any_negated = False
                any_valid = False
                
                for m in matches:
                    m_start, m_end = m.start(), m.end()
                    if _is_false_positive(k, term, text, m_start, m_end):
                        continue
                    if _is_negated(text, m_start, m_end):
                        any_negated = True
                    else:
                        any_valid = True
                        
                if any_valid and not any_negated:
                    found_valid_match = True
                    best_term = term
                    break
                    
            if found_valid_match:
                matched_keys.append(k)
                reasons_map[k] = f"Matched keyword '{best_term}'"
                
        keys = matched_keys
    else:
        keys = list(dict.fromkeys(select.split('+')))
        if not all(k in CARDS for k in keys):
            raise ValueError('Unknown specialist')
        reasons_map = {k: "Explicitly requested" for k in keys}
        
    out = {
        'advisory_only': True,
        'review_negation_and_scope': True,
        'specialists': keys,
        'batches': [keys[i:i+4] for i in range(0, len(keys), 4)]
    }
    if reasons:
        out['reasons'] = reasons_map
    return out

def card(key: str) -> dict:
    if key not in CARDS:
        raise ValueError('Unknown specialist')
    return CARDS[key]

if __name__ == '__main__':
    print(json.dumps(route(*sys.argv[1:], reasons=True), ensure_ascii=False, indent=2))