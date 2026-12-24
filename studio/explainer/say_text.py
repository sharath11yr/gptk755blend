"""Exact sounds for words that the voice would read wrong. Only the spoken text changes, not the text in the lesson file."""
import re
SOUND = {"Neuropixels": "nˈʊɹOpˌɪksəlz", "Nintendo": "nɪntˈɛndO", "Babbage": "bˈæbɪdʒ", "Curta": "kˈʊɹtə", "Herzstark": "hˈɛɹtsstɑɹk", "Blaise": "blˈɛz", "subtractor": "səbtɹˈæktɚ", "subtractors": "səbtɹˈæktɚz", "Stibitz": "stˈɪbɪts", "Quine": "kwˈaɪn", "Quine-McCluskey": "kwˈaɪn məklˈʌski", "McCluskey": "məklˈʌski", "Willard": "wˈɪlɚd", "Ragin": "ɹˈeɪɡɪn", "implicants": "ˈɪmplɪkənts", "Leibniz": "lˈaɪbnɪts", "donut": "dˈoʊnʌt", "implicant": "ˈɪmplɪkənt", "Karnaugh": "kˈɑːɹnɔː", "Maurice": "mɔːɹˈiːs", "Mendel": "mˈɛndəl", "paneer": "pənˈɪɹ", "Paneer": "pənˈɪɹ", "minterm": "mˈɪntˌɜɹm", "minterms": "mˈɪntˌɜɹmz", "maxterm": "mˈækstˌɜɹm", "maxterms": "mˈækstˌɜɹmz", "Minterm": "mˈɪntˌɜɹm", "Minterms": "mˈɪntˌɜɹmz", "Maxterm": "mˈækstˌɜɹm", "Maxterms": "mˈækstˌɜɹmz", "Cassini": "kəsˈini", "EBCDIC": "ˈɛbsɪdɪk", "Emile": "ɛmˈil", "Baudot": "boʊdˈoʊ", "Ramanujan": "ɹɑmˈɑnʊʤən", "Yuki": "jˈuki", "Arduino": "ɑɹdwˈinoʊ", "Konrad": "kˈɑnɹæd", "Zuse": "zˈuzə", "Boole": "bˈul", "Emil": "ˈeɪmɪl", "Atari": "ətˈɑɹi", "Wozniak": "wˈɑzniˌæk", "De": "də", "Wanlass": "wˈɑnləs", "Tetris": "tˈɛtɹɪs", "Rosenblatt": "ɹˈoʊzənblæt"}
DIGIT_A = re.compile(r"\bA(?= (?:zero|one|two|three|four|five|six|seven|eight|nine|is ten|times|[A-F]\b))|(?<=\bbig )A(?=[, ])|(?<=\bsmall )A(?=[, ])|(?<=\bletter )A(?=[, ])|(?<=\band )A(?=,)|(?<=\bA )A\b|(?<=\bN )A(?= N\b)")
GATE_A = re.compile(r"(?<![.!?] )(?<!^)\bA\b|\bA(?= (?:is|and|or|yes|no|bar|dot|plus|minus|XOR|times|goes|comes|falls|AND|OR|B)\b|,)")
def say_text(t, letter_a=False):
    """letter_a: a lesson with hexadecimal numbers, where A before a digit is the letter and not the article. "gate": A is an input, only a capital A at the start of a sentence can be the article"""
    if letter_a == "gate": t = GATE_A.sub("[A](/ˈA/)", t)
    elif letter_a: t = DIGIT_A.sub("[A](/ˈA/)", t)
    for w, s in SOUND.items(): t = re.sub(rf"\b{w}\b", f"[{w}](/{s}/)", t)
    return t
