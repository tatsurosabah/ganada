# -*- coding: utf-8 -*-
"""가나다 カリキュラムデータ生成 → data.js"""
import json

# ---- 初声19 / 中声21 (Unicode順) ----
INITIALS = [
    ("ㄱ","g"),("ㄲ","kk"),("ㄴ","n"),("ㄷ","d"),("ㄸ","tt"),("ㄹ","r"),
    ("ㅁ","m"),("ㅂ","b"),("ㅃ","pp"),("ㅅ","s"),("ㅆ","ss"),("ㅇ",""),
    ("ㅈ","j"),("ㅉ","jj"),("ㅊ","ch"),("ㅋ","k"),("ㅌ","t"),("ㅍ","p"),("ㅎ","h"),
]
MEDIALS = [
    ("ㅏ","a"),("ㅐ","ae"),("ㅑ","ya"),("ㅒ","yae"),("ㅓ","eo"),("ㅔ","e"),
    ("ㅕ","yeo"),("ㅖ","ye"),("ㅗ","o"),("ㅘ","wa"),("ㅙ","wae"),("ㅚ","oe"),
    ("ㅛ","yo"),("ㅜ","u"),("ㅝ","wo"),("ㅞ","we"),("ㅟ","wi"),("ㅠ","yu"),
    ("ㅡ","eu"),("ㅢ","ui"),("ㅣ","i"),
]

def syllable(i, m, f=0):
    return chr(0xAC00 + (i*21 + m)*28 + f)

# ---- 字母メタ（名前・形の由来・タイプ） ----
CONSONANT_INFO = {
 "ㄱ":("기역","gi-yeok","舌の付け根が喉をふさぐ形","plain"),
 "ㄴ":("니은","ni-eun","舌先が上の歯ぐきにつく形","plain"),
 "ㄷ":("디귿","di-geut","ㄴに画を足した形","plain"),
 "ㄹ":("리을","ri-eul","舌が巻き上がる形","plain"),
 "ㅁ":("미음","mi-eum","口の形","plain"),
 "ㅂ":("비읍","bi-eup","ㅁに画を足した形","plain"),
 "ㅅ":("시옷","si-ot","歯の形","plain"),
 "ㅇ":("이응","i-eung","喉の形（初声では無音）","plain"),
 "ㅈ":("지읒","ji-eut","ㅅに画を足した形","plain"),
 "ㅊ":("치읓","chi-eut","ㅈに画を足す＝息を強く","aspirate"),
 "ㅋ":("키읔","ki-euk","ㄱに画を足す＝息を強く","aspirate"),
 "ㅌ":("티읕","ti-eut","ㄷに画を足す＝息を強く","aspirate"),
 "ㅍ":("피읖","pi-eup","ㅂの変形＝息を強く","aspirate"),
 "ㅎ":("히읗","hi-eut","ㅇに画を足した形","aspirate"),
 "ㄲ":("쌍기역","ssang-giyeok","ㄱを2つ＝喉を締めて強く","tense"),
 "ㄸ":("쌍디귿","ssang-digeut","ㄷを2つ＝喉を締めて強く","tense"),
 "ㅃ":("쌍비읍","ssang-bieup","ㅂを2つ＝喉を締めて強く","tense"),
 "ㅆ":("쌍시옷","ssang-siot","ㅅを2つ＝喉を締めて強く","tense"),
 "ㅉ":("쌍지읒","ssang-jieut","ㅈを2つ＝喉を締めて強く","tense"),
}
VOWEL_INFO = {
 "ㅏ":("ㅣ＋・（右）","口を大きく「ア」","basic"),
 "ㅑ":("ㅏに画を1本追加","「ヤ」","basic"),
 "ㅓ":("・（左）＋ㅣ","口を少し開けた「オ」","basic"),
 "ㅕ":("ㅓに画を1本追加","「ヨ」","basic"),
 "ㅗ":("ㅡの上に・","唇を丸めた「オ」","basic"),
 "ㅛ":("ㅗに画を1本追加","「ヨ」（唇丸め）","basic"),
 "ㅜ":("ㅡの下に・","唇を丸めた「ウ」","basic"),
 "ㅠ":("ㅜに画を1本追加","「ユ」","basic"),
 "ㅡ":("地（水平線）","唇を横に引く「ウ」","basic"),
 "ㅣ":("人（垂直線）","「イ」","basic"),
 "ㅐ":("ㅏ＋ㅣ","「エ」","compound"),
 "ㅔ":("ㅓ＋ㅣ","「エ」（ㅐとほぼ同じ）","compound"),
 "ㅒ":("ㅑ＋ㅣ","「イェ」","compound"),
 "ㅖ":("ㅕ＋ㅣ","「イェ」","compound"),
 "ㅘ":("ㅗ＋ㅏ","「ワ」","compound"),
 "ㅙ":("ㅗ＋ㅐ","「ウェ」","compound"),
 "ㅚ":("ㅗ＋ㅣ","「ウェ」","compound"),
 "ㅝ":("ㅜ＋ㅓ","「ウォ」","compound"),
 "ㅞ":("ㅜ＋ㅔ","「ウェ」","compound"),
 "ㅟ":("ㅜ＋ㅣ","「ウィ」","compound"),
 "ㅢ":("ㅡ＋ㅣ","「ウィ」（の/eの音にも）","compound"),
}

# ---- STEP 定義（学習順） ----
STEPS = [
  {"id":1,"title":"基本母音 ①","desc":"まずは6つ。ㅓとㅗ、ㅡとㅜの違いが山場",
   "vowels":["ㅏ","ㅓ","ㅗ","ㅜ","ㅡ","ㅣ"],"consonants":[]},
  {"id":2,"title":"基本母音 ②（y系）","desc":"画を1本足すと「ヤ行」になる",
   "vowels":["ㅑ","ㅕ","ㅛ","ㅠ"],"consonants":[]},
  {"id":3,"title":"基本子音","desc":"形は発音する口の形からできている",
   "vowels":[],"consonants":["ㄱ","ㄴ","ㄷ","ㄹ","ㅁ","ㅂ","ㅅ","ㅇ","ㅈ"]},
  {"id":4,"title":"激音","desc":"画を足す＝息を強く出す音",
   "vowels":[],"consonants":["ㅊ","ㅋ","ㅌ","ㅍ","ㅎ"]},
  {"id":5,"title":"濃音","desc":"2つ重ねる＝喉を締めて詰める音。日本人の最難関",
   "vowels":[],"consonants":["ㄲ","ㄸ","ㅃ","ㅆ","ㅉ"]},
  {"id":6,"title":"合成母音","desc":"組み合わせてできる母音",
   "vowels":["ㅐ","ㅔ","ㅒ","ㅖ","ㅘ","ㅙ","ㅚ","ㅝ","ㅞ","ㅟ","ㅢ"],"consonants":[]},
  {"id":7,"title":"パッチム","desc":"文字の下につく子音。日本語はすべて「ン」になるので最難関",
   "vowels":[],"consonants":[],"batchim":True},
]

# ---- パッチム（代表音7つ） ----
# (文字, 代表音rr, 日本語の感覚, 同じ音になる他の文字)
BATCHIM = [
  ("ㄱ","k","「ガッコウ」の詰まる音。息を止める","ㄲ ㅋ ㄳ ㄺ"),
  ("ㄴ","n","「アンナイ」のン。舌先が上の歯ぐきにつく","ㄵ ㄶ"),
  ("ㄷ","t","「アッ」と止める音。舌先で止める","ㅅ ㅆ ㅈ ㅊ ㅌ ㅎ"),
  ("ㄹ","l","英語のL。舌先を巻き上げる","ㄼ ㄽ ㄾ ㅀ"),
  ("ㅁ","m","「サンマ」のン。唇を閉じる","ㄻ"),
  ("ㅂ","p","「アップ」の詰まる音。唇を閉じて止める","ㅍ ㅄ ㄿ"),
  ("ㅇ","ng","「アンガイ」のン。鼻に抜ける","—"),
]
FINAL_INDEX = {"ㄱ":1,"ㄴ":4,"ㄷ":7,"ㄹ":8,"ㅁ":16,"ㅂ":17,"ㅇ":21}
# 聞き分け練習に使う組み合わせ
B_INIT = ["ㄱ","ㄴ","ㄷ","ㅁ","ㅂ","ㅅ","ㅇ","ㅈ"]
B_MED  = ["ㅏ","ㅓ","ㅗ","ㅜ","ㅣ"]

def build():
    consonants=[]
    for ch,(name,name_rr,origin,typ) in CONSONANT_INFO.items():
        rr=dict(INITIALS)[ch]
        consonants.append({"ch":ch,"rr":rr,"name":name,"nameRr":name_rr,"origin":origin,"type":typ})
    vowels=[]
    for ch,(origin,hint,typ) in VOWEL_INFO.items():
        rr=dict(MEDIALS)[ch]
        vowels.append({"ch":ch,"rr":rr,"origin":origin,"hint":hint,"type":typ})

    # 反切表（19×21）
    table=[]
    for i,(ic,irr) in enumerate(INITIALS):
        row=[]
        for m,(mc,mrr) in enumerate(MEDIALS):
            s=syllable(i,m)
            row.append({"s":s,"rr":(irr+mrr) if irr else mrr,"i":ic,"m":mc})
        table.append({"init":ic,"initRr":irr,"cells":row})

    # パッチム情報
    batchim=[{"ch":c,"rr":rr,"hint":hint,"same":same} for c,rr,hint,same in BATCHIM]

    # パッチム練習用の音節（最小対立ペアを作れる組み合わせ）
    ini=[c for c,_ in INITIALS]; med=[m for m,_ in MEDIALS]
    irr=dict(INITIALS); mrr=dict(MEDIALS)
    bsyl=[]
    for i in B_INIT:
        for m in B_MED:
            for b,brr,_,_ in BATCHIM:
                s=chr(0xAC00 + (ini.index(i)*21 + med.index(m))*28 + FINAL_INDEX[b])
                bsyl.append({"s":s,"rr":(irr[i] or '')+mrr[m]+brr,"i":i,"m":m,"b":b})

    data={"consonants":consonants,"vowels":vowels,"steps":STEPS,"table":table,
          "initials":ini,"medials":med,
          "batchim":batchim,"bsyl":bsyl,"finalIndex":FINAL_INDEX}
    return data

if __name__=="__main__":
    d=build()
    js="// 가나다 カリキュラムデータ（自動生成・編集しない）\nconst HANGUL="+json.dumps(d,ensure_ascii=False,separators=(',',':'))+";\n"
    open("/Users/tatsuro/Documents/Playground/Ganada/data.js","w",encoding="utf-8").write(js)
    print("consonants:",len(d["consonants"]),"vowels:",len(d["vowels"]),
          "steps:",len(d["steps"]),"batchim syl:",len(d["bsyl"]),"table rows:",len(d["table"]),
          "syllables:",sum(len(r["cells"]) for r in d["table"]))
    print("sample:", d["table"][0]["cells"][0], d["table"][1]["cells"][0])
    print("bytes:",len(js))
