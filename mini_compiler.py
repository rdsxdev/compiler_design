#building lexer 
import re #regular expression module
from dataclasses import dataclass #creates simple data holding classes (no need for obj handling)

@dataclass
class Token:
    kind: str #type of token
    value: str #exact text from code
    pos: int #position of original token initial point

#TOKEN_RULES

TOKEN_RULES = [
    ("NUMBER", r"\d+"),   #matches one or more digits
    ("ID",     r"[A-Za-z_][A-Za-z_0-9]*"), #matches the identifier (var/keyw). must start with a letter or underscore, followed by zero/more letters/digits/ underscore.
    ("ASSIGN", r"="), #matches the equal sign
    ("PLUS",   r"\+"), #matches the "+" (needs "/" as it means one or more in regex)
    ("STAR",   r"\*"), #matches the "*" (needs "/" as it means zero or more in regex)
    ("LPAREN", r"\("), #matches "(" and needs "/" as the grouping matters
    ("RPAREN", r"\)"), #same but for the right 
    ("SEMI",   r";"), #matches the ";"
    ("SKIP",   r"\s+"), #matches whitespace chars(spaces, tabs, newlines)
    ("BAD",    r"."), #matches any single character (except a newline)it acts as a catch-all for any invalid symbol that didn't match the rules above (like @, $, or !).
]

#PATTERN
PATTERN = re.compile(  #3 pre-builds regex obj once it is saved in "patterns", doesnt waste time rebuilding when python runs tokenize
    "|".join(f"(?P<{kind}>{rule})" #2 wraps each group in a named capturing group [labeling] 
# "|".join= glues the named groups with "OR" 
             for kind, rule in TOKEN_RULES) #1 loops through every tuple in token_rules
)

#KEYWORDS
KEYWORDS = {"let" : "LET", "print": "PRINT" } #makes a dictionary and maps the special words witht their own token types

def tokenize(source): 
    tokens = [] #stores the 'tokens'obj we find

    for match in PATTERN.finditer(source): #scans sourve from L to R and finds a match for our obj whenever our rule matches
        kind = match.lastgroup #gets the name of the named group that matched
        value = match.group() #get actual matched text

        if kind == "SKIP": #checks out for the whitespaces
            continue #ignores the loop and jumps to the next match

        if kind == "BAD":
            raise SyntaxError(
                f"Unexpected character {value!r}"
                "at postion {match.start()}" 
            )

        if kind == "ID": #checking the token ID value in keywords
            kind = KEYWORDS.get(value, "ID")

            tokens.append(Token(kind, value, match.start()))

        tokens.append(Token("EOF", "", len(source))) 
        #EOF=Parsers use this so they know when there is no more code left to read
        return tokens

tokenize("let x = 5;")
    