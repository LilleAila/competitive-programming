import sys

# Password: NAGINI
# TELL HVOR MANGE GANGER BOKSTAVEN E STAAR I HELE DETTE BUDSKAPET OG TREKK FRA HVOR MANGE GANGER BOKSTAVEN L STAAR DER.

alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
cipher = "BASILKCDEFGHJMNOPQRTUVWXYZ"
key = {cipher[i]: alphabet[i] for i in range(len(alphabet))}

text = list(sys.stdin.read().replace("\r\n", "\n").strip())

for i in range(len(text)):
    if text[i] in key:
        text[i] = key[text[i]]

result = "".join(text)
print(result)

print(sum(c == "E" for c in result) - sum(c == "L" for c in result), file=sys.stderr)
