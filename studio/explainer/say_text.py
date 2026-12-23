"""Exact sounds for words that the voice would read wrong. Only the spoken text changes, not the text in the lesson file."""
import re
SOUND = {"Cassini": "kəsˈini", "EBCDIC": "ˈɛbsɪdɪk", "Emile": "ɛmˈil", "Baudot": "boʊdˈoʊ", "Ramanujan": "ɹɑmˈɑnʊʤən", "Yuki": "jˈuki"}
DIGIT_A = re.compile(r"\bA(?= (?:zero|one|two|three|four|five|six|seven|eight|nine|is ten|times|[A-F]\b))|(?<=\bbig )A(?=[, ])|(?<=\bsmall )A(?=[, ])|(?<=\bletter )A(?=[, ])|(?<=\band )A(?=,)|(?<=\bA )A\b|(?<=\bN )A(?= N\b)")
def say_text(t, letter_a=False):
    """letter_a: a lesson with hexadecimal numbers, where A before a digit is the letter and not the article"""
    if letter_a: t = DIGIT_A.sub("[A](/ˈA/)", t)
    for w, s in SOUND.items(): t = re.sub(rf"\b{w}\b", f"[{w}](/{s}/)", t)
    return t
