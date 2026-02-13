eng_letters="KAMOHBERXCTopyxaec"
rus_letters="КАМОНВЕРХСТорухаес"

def decode(text):
    with open("input.txt","r", encoding="utf-8") as f:input_text=f.read()
    all_bins="".join([str(bin(ord(t))).replace("0b","") for t in text])
    read_bin=0
    for i,sim in enumerate(input_text):
        if sim in eng_letters or sim in rus_letters:
            if read_bin >= len(all_bins):break
            text_list=list(input_text)
            text_list[i]=rus_letters[eng_letters.index(sim)]if all_bins[read_bin]=="1" else sim
            input_text="".join(text_list)
            read_bin+=1
    with open("output.txt","w", encoding="utf-8") as f:f.write(input_text)

def encode(lang):
    with open("output.txt", "r", encoding="utf-8") as f: input_text = f.read()
    all_bins=""
    for i, sim in enumerate(input_text):
        if sim in eng_letters or sim in rus_letters:
            all_bins+="0" if (sim in eng_letters and lang=="eng") or (sim in rus_letters and lang=="rus") else "1"
    all_bins=[all_bins[i:i+7] for i in range(0, len(all_bins), 7)]
    text = "".join([chr(int(b,2))for b in all_bins])
    return text

decode("hello")
print(encode("eng"))
