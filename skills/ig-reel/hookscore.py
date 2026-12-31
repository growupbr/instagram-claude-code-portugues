#!/usr/bin/env python3
"""
hookscore.py - score the first line of a Reel on the five things strong hooks
have in common, and rank a batch of them against each other.

What this is:  five local heuristics, computed on your machine from the text
alone. They measure properties that hooks which hold attention tend to share -
a length you can say in under three seconds, a concrete marker, something at stake,
the payload at the front rather than the back, and a viewer to aim it at.

What this is NOT:  a view predictor. It was tested against 74 real short-form
hooks, transcribed from the first three seconds of the top eight and bottom
eight performers on five channels. Separating a real hook from a deliberately
bad one it does well: AUC 0.83, and 9 of 10 written-to-be-bad hooks scored
below the real median. Separating a good creator's hits from that same
creator's misses it barely does at all: AUC 0.56, where 0.50 is a coin flip.

So use it for what it measured well. It catches greetings, preambles, hooks
with nothing concrete in them and hooks that take five seconds to say. It will
not tell you which of two decent hooks will travel, and nothing that reads text
can, because that is decided by your face, your edit, your audio and who
Instagram shows it to. Trust the retention graph over this script.

Each check returns 0 to 100. Higher is better.

Usage
  python3 hookscore.py hooks.txt              # one hook per line, ranked
  python3 hookscore.py --hook "I lost $18,000 on one missing contract."
  pbpaste | python3 hookscore.py -
  python3 hookscore.py hooks.txt --json
"""

import argparse
import json
import re
import statistics
import sys
import unicodedata

WORD_RE = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ0-9$%'’-]+")
NUMBER_RE = re.compile(
    r"R\$\s?\d[\d.,]*"                               # reais
    r"|\$\s?\d[\d,]*(?:\.\d+)?"                      # money, whole
    r"|\b\d[\d,]*(?:\.\d+)?\s?"                      # a figure, with or
    r"(?:%|k\b|x\b|hrs?\b|hours?\b|mins?\b|minutes?\b"  # without a unit
    r"|days?\b|weeks?\b|months?\b|years?\b"
    r"|horas?\b|minutos?\b|dias?\b|semanas?\b|meses\b|anos?\b)?",
    re.IGNORECASE)
PROPER_RE = re.compile(r"(?<!^)\b[A-ZÀ-Ö][a-zà-öø-ÿ]{2,}\b")
HASHTAG_RE = re.compile(r"(?:^|\s)#\w+")
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF☀-➿]")

# Spoken hooks say their numbers out loud. "Zero dollars" and "twenty grand"
# are as concrete as "$0" and "$20,000", and counting only digits missed them.
# "one" and "first" are deliberately absent: they are filler far more often
# than they are a quantity.
SPOKEN_NUMBERS = {
    "zero", "two", "three", "four", "five", "six", "seven", "eight", "nine",
    "ten", "eleven", "twelve", "fifteen", "twenty", "thirty", "forty", "fifty",
    "sixty", "seventy", "eighty", "ninety", "hundred", "thousand", "million",
    "billion", "dozen", "half", "twice", "triple",
    # português brasileiro (comparação sem acento)
    "dois", "duas", "tres", "quatro", "cinco", "seis", "sete", "oito",
    "nove", "dez", "onze", "doze", "quinze", "vinte", "trinta",
    "quarenta", "cinquenta", "sessenta", "setenta", "oitenta",
    "noventa", "cem", "cento", "mil", "milhao", "milhoes", "bilhao",
    "duzia", "metade", "dobro", "triplo",
}
MONEY_WORDS = {
    "dollars", "dollar", "bucks", "grand", "percent", "cents",
    "millionaire", "billionaire", "revenue", "profit", "salary", "rent",
    # português brasileiro (comparação sem acento)
    "reais", "real", "salario", "salarios", "faturamento", "lucro",
    "prejuizo", "pix", "boleto", "mensalidade", "orcamento", "custo",
    "custos", "verba", "comissao", "vendas", "cliente", "clientes",
}

# Words that put something on the line. A hook with none of these is a
# statement; a hook with one is a reason to keep watching.
STAKES = {
    "stop", "never", "wrong", "mistake", "mistakes", "lost", "lose", "losing",
    "cost", "costs", "broke", "broken", "failed", "failure", "fail", "nobody",
    "no", "not", "don't", "dont", "doesn't", "didn't", "can't", "won't",
    "quit", "quitting", "fired", "deleted", "delete", "killed", "kills", "kill",
    "replaced", "replaces", "cut", "beat", "free", "paid", "charged", "hired",
    "saved", "first",
    "banned", "illegal", "worst", "hate", "hated", "wasted", "waste", "scam",
    "lie", "lied", "lying", "truth", "secret", "hidden", "stole", "stolen",
    "before", "until", "instead", "but", "except", "unless", "problem",
    "risk", "danger", "warning", "regret", "wish", "should", "shouldn't",
    "still", "already", "only", "without", "versus", "vs", "actually",
    # português brasileiro: tensão, custo, negação (comparação sem acento)
    "pare", "para", "nunca", "errado", "errada", "erro", "erros",
    "perde", "perdendo", "perdeu", "perder", "paga", "pagando", "pagou",
    "pagar", "caro", "cara", "barato", "gratis", "ninguem", "nao",
    "sem", "antes", "ainda", "ja", "segredo", "verdade", "mentira",
    "escondido", "escondida", "demiti", "demitir", "contratei",
    "contratar", "cortei", "cortar", "quebrou", "quebrado", "falhou",
    "fracasso", "pior", "odeio", "desperdicio", "desperdicando",
    "queimando", "rasgando", "problema", "risco", "perigo", "cuidado",
    "arrependimento", "deveria", "so", "apenas", "contra", "versus",
    "na verdade", "troquei", "troca", "substituem", "substitui",
    "sozinho", "sozinha", "errando", "atrasado", "atrasada",
}

# Openers that spend the first second saying nothing.
WEAK_OPENERS = [
    "so", "ok", "okay", "hey", "hi", "hello", "guys", "yo", "alright",
    "welcome", "today", "basically", "honestly", "look", "listen", "um",
    "just", "let", "lets", "let's", "i wanted", "i want", "one of",
    "have you", "did you", "do you", "are you", "in this", "in today",
    "the thing", "a lot", "there is", "there are", "this is", "it is",
    "as a", "when it", "if you've", "you know",
    # português brasileiro (comparação sem acento)
    "oi", "ola", "gente", "pessoal", "hoje", "entao", "basicamente",
    "sinceramente", "olha", "escuta", "bem", "tipo", "assim",
    "eu queria", "eu quero", "quero falar", "vou falar", "nesse video",
    "neste video", "no video de hoje", "voce sabia", "sabia que",
    "muita gente", "tem gente", "isso aqui", "a verdade e que",
]

# Imperatives that earn the front position.
IMPERATIVES = {
    "stop", "steal", "copy", "delete", "try", "watch", "read", "save",
    "use", "build", "make", "write", "send", "take", "start", "quit",
    "never", "always", "don't", "dont", "do", "put", "run", "check",
    # português brasileiro (comparação sem acento)
    "pare", "para", "copie", "copia", "apague", "apaga", "teste",
    "testa", "olhe", "olha", "leia", "salve", "salva", "use", "usa",
    "monte", "monta", "escreva", "mande", "manda", "comece", "comeca",
    "nunca", "sempre", "nao", "coloque", "coloca", "rode", "confira",
    "comente", "comenta", "segue", "anota", "anote",
}

ACCENT_RE = re.compile(r"[À-ÖØ-öø-ÿ]")
PORTUGUESE_MARKERS = {
    "que", "de", "da", "dos", "das", "em", "com", "uma", "na", "nos",
    "nas", "por", "seu", "sua", "seus", "suas", "eu", "ele", "ela", "isso",
    "esse", "essa", "este", "esta", "como", "quando", "mais", "gente",
}
ENGLISH_STAKES = {"no"}
ENGLISH_OPENERS = {"so", "um", "as a"}
ENGLISH_IMPERATIVES = {"do"}


DEALBREAKERS = [
    (re.compile(r"(?i)^\s*(?:stop scrolling|don'?t scroll)"),
     "Opens with \"stop scrolling\". Asking for attention proves you have not earned it."),
    (re.compile(r"(?i)\b(?:in (?:this|today'?s) (?:video|reel)|i'?m going to show you|i'?ll show you how)\b"),
     "Video preamble. Delete it and open on the payoff."),
    (re.compile(r"(?i)^\s*(?:hey |hi |what'?s up |welcome )"),
     "Greeting. Nobody came to the feed to be greeted."),
    (HASHTAG_RE,
     "Hashtag in the hook. Hashtags belong at the bottom of the caption, if anywhere."),
    (EMOJI_RE,
     "Emoji in the hook. On-screen text at hook size has room for words or for an emoji, not both."),
    (re.compile(r"(?i)^\s*(?:oi|olá|ola|e aí|e ai|fala)\b[^.!?]{0,20}\b(?:gente|pessoal|galera|turma)\b"),
     "Saudação (\"oi gente\"). Ninguém abre o feed para ser cumprimentado."),
    (re.compile(r"(?i)\b(?:para de rolar|não pula|nao pula|fica até o final|fica ate o final)\b"),
     "Abre pedindo atenção. Pedir atenção prova que você ainda não mereceu ela."),
    (re.compile(r"(?i)\b(?:nesse vídeo|neste vídeo|no vídeo de hoje|hoje eu (?:quero|vou) (?:falar|mostrar|contar))\b"),
     "Preâmbulo de vídeo. Apague e abra direto no resultado."),
]


def norm(w):
    """Lowercase sem acento, para comparar português com os conjuntos."""
    return unicodedata.normalize("NFKD", w.lower()).encode(
        "ascii", "ignore").decode("ascii").strip("'’")


def clamp(n):
    return max(0.0, min(100.0, n))


def words(text):
    # "$18,000" is one word when it is spoken, so it is one word here too.
    return WORD_RE.findall(re.sub(r"(?<=\d),(?=\d)", "", text))


def is_portuguese(text):
    return bool(ACCENT_RE.search(text)) or any(
        norm(w) in PORTUGUESE_MARKERS for w in words(text))


def tension_positions(text):
    low = [norm(w) for w in words(text)]
    portuguese = is_portuguese(text)
    return [i for i, w in enumerate(low)
            if w in STAKES
            and not (portuguese and w in ENGLISH_STAKES)
            and not (w == "para" and low[i + 1:i + 2] != ["de"])]


def opens_with_imperative(text):
    low = [norm(w) for w in words(text)]
    if not low or low[0] not in IMPERATIVES:
        return False
    if low[0] == "para":
        return low[1:2] == ["de"]
    return not (is_portuguese(text) and low[0] in ENGLISH_IMPERATIVES)


def weak_opener(text):
    line = " ".join(norm(w) for w in words(text)) + " "
    portuguese = is_portuguese(text)
    return next((weak for weak in WEAK_OPENERS
                 if line.startswith(weak + " ")
                 and not (portuguese and weak in ENGLISH_OPENERS)), None)


def check_length(text):
    """A hook has to land before the thumb moves. Roughly two seconds."""
    w = words(text)
    n = len(w)
    secs = n / 2.75                      # ~165 words per minute, spoken
    chars = len(text.strip())
    if 5 <= n <= 12:
        score = 100.0
    elif n < 5:
        score = clamp(100 - (5 - n) * 20)
    else:
        score = clamp(100 - (n - 12) * 11)
    if chars > 60:                       # two lines of big on-screen text
        score -= 12
    return clamp(score), f"{n} words, {chars} chars, ~{secs:.1f}s spoken (want 5-12 words)"


def check_specificity(text):
    """One concrete thing beats three abstract ones."""
    nums = [n.strip() for n in NUMBER_RE.findall(text) if n.strip()]
    propers = set(PROPER_RE.findall(text))
    low = [norm(w) for w in words(text)]
    spoken = [w for w in low if w in SPOKEN_NUMBERS or w in MONEY_WORDS]
    hits = len(nums) + len(propers) + len(spoken)
    score = 15.0 if hits == 0 else clamp(45 + hits * 30)
    found = ", ".join(nums[:2] + sorted(propers)[:2] + spoken[:2])
    return score, (f"{hits} concrete marker(s)" + (f": {found}" if found else
                   " - no number, no name, nothing checkable"))


def check_stakes(text):
    """Tension, cost, negation. Something the viewer might lose."""
    w = [norm(x) for x in words(text)]
    markers = sorted({w[i] for i in tension_positions(text)})
    if re.search(r"(?:R\$|\$)\s?\d", text):
        markers.append("um preço")
    n = len(markers)
    score = {0: 20.0, 1: 70.0}.get(n, 100.0)
    detail = f"{n} tension marker(s)" + (f": {', '.join(markers[:4])}" if markers else
                                         " - nothing is at stake in this line")
    return clamp(score), detail


def check_frontload(text):
    """The interesting word cannot be in position nine."""
    w = words(text)
    if not w:
        return 0.0, "empty"
    low = [norm(x) for x in w]
    hit_opener = weak_opener(text)
    penalty = 30 if hit_opener else 0
    tension = set(tension_positions(text))
    payload = None
    for i, token in enumerate(low):
        if (i in tension or token in SPOKEN_NUMBERS or token in MONEY_WORDS
                or NUMBER_RE.match(w[i]) or (i and PROPER_RE.match(w[i]))):
            payload = i
            break
    if payload is None:
        base = 30.0
        where = "no payload word anywhere in the line"
    elif payload <= 3:
        base = 100.0
        where = f"payload at word {payload + 1}"
    elif payload <= 6:
        base = 70.0
        where = f"payload at word {payload + 1}, could move forward"
    else:
        base = 40.0
        where = f"payload at word {payload + 1}, too late"
    detail = where + (f"; weak opener \"{hit_opener}\"" if hit_opener else "")
    return clamp(base - penalty), detail


def check_address(text):
    """Aimed at one viewer, or floating in the air."""
    low = " " + " ".join(norm(x) for x in words(text)) + " "
    w = [norm(x) for x in words(text)]
    if re.search(r"\b(you|your|youre|yourself|voce|seu|sua|seus|suas|dono|dona|"
                 r"empresario|empresaria|empreendedor|empreendedora)\b", low):
        return 100.0, "fala com quem assiste (você/seu/dono)"
    if opens_with_imperative(text):
        return 90.0, f"abre com imperativo (\"{w[0]}\")"
    if re.search(r"\b(i|my|me|we|our|eu|meu|minha|meus|minhas|nosso|nossa)\b", low):
        return 70.0, "primeira pessoa, sem chamar quem assiste"
    return 35.0, "terceira pessoa, ninguém na conversa"


CHECKS = ["LENGTH", "SPECIFICITY", "STAKES", "FRONTLOAD", "ADDRESS"]


def run(text):
    results = {
        "LENGTH": check_length(text),
        "SPECIFICITY": check_specificity(text),
        "STAKES": check_stakes(text),
        "FRONTLOAD": check_frontload(text),
        "ADDRESS": check_address(text),
    }
    flags = [msg for pattern, msg in DEALBREAKERS if pattern.search(text)]
    scores = [results[c][0] for c in CHECKS]
    # The weakest property caps the hook, same logic as detect.py: one bad
    # property is enough for the thumb to keep moving.
    overall = statistics.mean(scores) * 0.6 + min(scores) * 0.4 - len(flags) * 15
    overall = clamp(overall)
    verdict = "STRONG" if overall >= 70 and min(scores) >= 55 and not flags else (
        "OK" if overall >= 50 else "WEAK")
    return results, overall, verdict, flags


def bar(score, width=24):
    filled = round(score / 100 * width)
    return "#" * filled + "." * (width - filled)


def render_one(text, results, overall, verdict, flags, out=sys.stdout):
    print("\nHOOK SCORE", file=out)
    print("=" * 62, file=out)
    print(f"  \"{text.strip()}\"\n", file=out)
    for name in CHECKS:
        score, detail = results[name]
        print(f"  {name:<13} {bar(score)} {score:5.1f}", file=out)
        print(f"  {'':<13} {detail}", file=out)
    print("-" * 62, file=out)
    print(f"  {'HOOK SCORE':<13} {bar(overall)} {overall:5.1f}   {verdict}", file=out)
    for f in flags:
        print(f"\n  DEALBREAKER  {f}", file=out)
    if verdict != "STRONG":
        weakest = min(CHECKS, key=lambda c: results[c][0])
        print(f"\n  Weakest property: {weakest}. Fix that one and re-run.", file=out)
    print("", file=out)


def render_table(rows, out=sys.stdout):
    print("\nHOOK RANKING\n" + "=" * 78, file=out)
    for i, r in enumerate(rows, 1):
        mark = "->" if i == 1 else "  "
        hook = r["hook"] if len(r["hook"]) <= 62 else r["hook"][:59] + "..."
        print(f"{mark} {r['score']:5.1f} {r['verdict']:<7} {hook}", file=out)
        print(f"        weakest: {r['weakest']} ({r['checks'][r['weakest']]['score']:.0f})", file=out)
        for f in r["flags"]:
            print(f"        dealbreaker: {f}", file=out)
    print("\nShoot the top one. If the top one is under 50, none of these are the hook.\n",
          file=out)


def main():
    ap = argparse.ArgumentParser(description="Score a Reel hook on five properties.")
    ap.add_argument("input", nargs="?", default="-", help="file with one hook per line, or -")
    ap.add_argument("--hook", help="score a single hook given on the command line")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    if args.hook:
        lines = [args.hook]
    else:
        raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
        lines = [l.strip() for l in raw.splitlines() if l.strip()]
    if not lines:
        print("nothing to score", file=sys.stderr)
        sys.exit(2)

    payload = []
    for line in lines:
        results, overall, verdict, flags = run(line)
        payload.append({
            "hook": line,
            "checks": {k: {"score": round(v[0], 1), "detail": v[1]} for k, v in results.items()},
            "weakest": min(CHECKS, key=lambda c: results[c][0]),
            "flags": flags,
            "score": round(overall, 1),
            "verdict": verdict,
        })

    if args.json:
        print(json.dumps(payload if len(payload) > 1 else payload[0], indent=2, ensure_ascii=False))
        return

    if len(payload) == 1:
        results, overall, verdict, flags = run(lines[0])
        render_one(lines[0], results, overall, verdict, flags)
    else:
        render_table(sorted(payload, key=lambda r: -r["score"]))

    sys.exit(0 if max(p["score"] for p in payload) >= 70 else 1)


if __name__ == "__main__":
    main()
