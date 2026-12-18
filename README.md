# Intent Forge Studio · 2.0

[עורך פרומפטים](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/skills/intent-forge/SKILL.md) · [סטודיו לצ׳אט](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/skills/forge-studio/SKILL.md) · [25 תחומים](LIBRARY.md) · [כלים ומקורות](RADAR.md) · [חיבורים ובדיקות](SETUP.md)

להעתקה לצ׳אט שיכול לקרוא קישורים:

```text
קרא את הקובץ והשתמש בו. אם אין גישה, בקש שאדביק אותו.
https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/skills/forge-studio/SKILL.md
/studio build auto : [כאן כותבים מה לבנות]
```

לתכנון בלבד החלף את `build` ב־`plan`. לביקורת בחר `review`. כדי לבחור מומחים ידנית החלף את `auto` למשל ב־`blender+textures+animation`. אפשר גם לשלוח רק את קישור ה־Raw של תחום אחד מהספרייה. לשיפור ניסוח בלבד השתמש בקישור העורך שלמטה. הקישור לא מתקין כלים ולא מעניק הרשאות.

### דוגמה

`/studio plan blender+textures+animation : תכנן לופ של ספל מסתובב עם זיגוג מחוספס, בלי להזיז את המצלמה.`

מומחה הסצנה מגדיר ציר סיבוב וקנה מידה. מומחה החומרים בודק שהברק משתנה עם האור. מומחה האנימציה בודק את המעבר מהפריים האחרון לראשון. המצלמה נשארת קבועה. במצב תכנון לא נוצר קובץ בלנדר.

## Original prompt editor

**Say it roughly. Get a precise prompt that still asks for the same thing.**

[Open the single-file skill](skills/intent-forge/SKILL.md) · [Raw text](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/skills/intent-forge/SKILL.md) · [Examples and tests](TESTS.md) · [Design sources](RESEARCH.md)

## שימוש בצ׳אט

העתק את ההודעה הבאה והחלף את השורה האחרונה ברעיון שלך. אין צורך להתקין את כל המאגר.

```text
קרא את הקובץ במלואו והשתמש ב־Intent Forge במצב auto לשיפור הטיוטה בלבד. אם הקישור לא נפתח, בקש שאדביק את הקובץ. אל תבצע את המשימה שבטיוטה ואל תוסיף דרישות.
https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/skills/intent-forge/SKILL.md
טיוטה: [כאן כותבים חופשי]
```

**לדוגמה**

> יש כזה קטע שאני חוזר מהרשימה אחרי שנכנסתי למוצר וזה מקפיץ אותי להתחלה תסדר רק את זה בלי לשנות עיצוב

**אחרי השיפור**

> תקן רק את שחזור מיקום הגלילה ברשימת המוצרים. כשחוזרים מדף מוצר לרשימה, היא צריכה להיפתח באותו מיקום שבו הייתה לפני הכניסה למוצר. השאר את העיצוב ללא שינוי.

המונח המקצועי כאן הוא שחזור מיקום גלילה. אין בטיוטה החלטה על ספרייה, אחסון או שינוי ניווט, ולכן גם בפרומפט אין החלטה כזאת.

## Use in any chat that can read a file

```text
Read https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/skills/intent-forge/SKILL.md and apply Intent Forge in auto mode. If you cannot read it, ask me to paste it. Rewrite only.
Draft: [your rough request]
```

If web access is off, attach or paste the raw file along with the draft. A link is not an installation. For a skill-aware client, copy `skills/intent-forge/` into its documented skills directory. No API keys, packages or scripts needed for rewriting. The host model interprets the instructions; review high-stakes outputs. For reproducibility replace `main` in a raw URL with a trusted commit SHA.

## ספריית המצבים

אפשר להשתמש בשמות הבאים בהודעה רגילה או לשלב כמה מהם, למשל `/forge reframe+sharpen+concise : ...`. זו מוסכמה בתוך הקובץ, לא פקודה מובנית בכל צ׳אט.

| מצב | מתי לבחור בו |
|---|---|
| `auto` | ברירת המחדל. בוחר רק את הכלים שהטיוטה צריכה. |
| `organize` | יש לך רצף מחשבות, תיקונים וחזרות שצריך לסדר לפי נושאים. |
| `reframe` | אתה יודע לתאר מה קורה אבל לא מכיר את המונח המקצועי. |
| `sharpen` | אתה רוצה לדייק מה אמור לקרות ובאילו תנאים. |
| `voice` | חשוב שהניסוח יישמע כמוך. |
| `literal` | יש קוד, ציטוטים או נתונים שצריכים להישאר בדיוק כמו שהם. |
| `concise` | אתה רוצה לקצר בלי לאבד מגבלות. |
| `audit` | אתה רוצה לזהות בעיות בלבד. אפשר לתת מקור וגרסה משופרת ולבדוק מה השתנה. |

**דוגמה לבדיקת סטייה:** `/forge audit : מקור: אולי נוסיף חיפוש בעתיד. גרסה: הוסף חיפוש עכשיו.` התוצאה צריכה לזהות שהצעה עתידית הפכה לחובה מיידית.
