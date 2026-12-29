

import sys

usage = """[USAGE] python3 arrange_by_line_length.py <infile> <outfile> <chars_per_lines (optional)>

this program takes in a <infile> in any orientation (can have multiple lines or just one) 
and writes it out to and <outfile> with <chars_per_line> number of chars on each line. it
if and when the length of the line splits a word, it just uses that whole word so as to 
not break any words in half. trims all whitespace seperators and splits each token by
a single space, leaving no whitespace on eather side except for a newline

<chars_per_line> defaults to 80
"""

if len(sys.argv) < 3:
    print(usage)
    sys.exit(1)


infile  = open(sys.argv[1], "rt")
outfile = open(sys.argv[2], "wt")
length = 80 if len(sys.argv) != 4 else int(sys.argv[3])

words = []

line = infile.readline()

while line:
    line = line.strip().split()
    line = [x for x in line if len(x.strip()) > 0]
    words += line
    line = infile.readline()

infile.close()

words = " ".join(words)

while True:
    line = words[0:length]
    words = words[length:]

    if len(line) < length:
        outfile.write("{}\n".format(line.strip()))
        break
    elif line[-1] == " ":
        outfile.write("{}\n".format(line.strip()))
    else:
        # need to make sure a word isn't being cut off
        while True:
            if words[0] == " ":
                outfile.write("{}\n".format(line.strip()))
                break
            else:
                line += words[0]
                words = words[1:]
                # in case of edge case (lol)
                if len(words.strip()) == 0:
                    outfile.write("{}\n".format(line.strip()))
                    break

   
outfile.close()

print("\ninput file:  {}".format(sys.argv[1]))
print("output file: {}".format(sys.argv[2]))
print("line length: {}".format(length))
print("DONE!\n\n")
