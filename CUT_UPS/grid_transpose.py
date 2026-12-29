import random
import sys
from math import sqrt, ceil

usage = """
[USAGE] grid_transpose.py <input_text_file> <output_text_file> <option 1|2>

this program takes two files, one text file for input containing any amount of words, 
and an output file which will be overwritten if it already exists.
this program does a classic cut-up transform, by transposing the text from the input
file onto a grid, then slicing the grid into 4 quadrants, then rearranging the 
quadrants to form a new output. 

There are two options:
    1. grid transpose (original): this assumes each sentence is on a new line, or the 
       lines are split by newlines such that they form a paragraph. empty lines will
       be ignored. the quadrants are created from the actual layout of the text, by
       splitting lines in half and splitting the total number of lines in half. this
       is meant to mimic the basic cut-up technique of brion gysin and william s. 
       burroughs on a standard sheet of typed paper. there are tools in the TOOLS/
       subdirectory to help arrange your text for this and other similar methods.
    2. grid transpose (square): the word count is transposed onto a grid of the next
       highest square number. the quadrants are then cut from this n-sized grid into
       (n/2)*(n/2) sized squares, rounding if necessary. 

both options will output a random arangement of the grid to to the output file, 
where the four quadrants will be randomly arranged.
"""

def _usage(message=None):
    if message:
        print("{}\n".format(message))
    print(usage)
    sys.exit(1)
    
if len(sys.argv) != 4:
    _usage()

if sys.argv[3] not in ["1", "2"]:
    _usage("[ERROR] options must be from [1, 2]")

infile  = open(sys.argv[1], "rt")
outfile = open(sys.argv[2], "wt")

if sys.argv[3] == "2":

    words = []

    line = infile.readline()
    while line:
        line = line.strip().split(" ")
        line = [x for x in line if len(x.strip()) != 0]
        words += line
        line = infile.readline()
    infile.close()

    grid_size = ceil(sqrt(len(words)))
    word_grid = []

    for i in range(len(words)):
        # look i don't use AI and i one-shot this who cares about efficiency of storage 
        row = i // grid_size
        if len(word_grid) == row:
            word_grid.append([])
        word_grid[row].append(words[i])

        
    # once again i should use pandas or something but..... 
    grid_length = len(word_grid)
    half_grid_length = ceil(grid_length / 2)
    quad1_start, quad1_end = (0,0), (half_grid_length, half_grid_length)
    quad2_start, quad2_end = (0,half_grid_length), (half_grid_length, grid_length)
    quad3_start, quad3_end = (half_grid_length, 0), (grid_length, half_grid_length)
    quad4_start, quad4_end = (half_grid_length, half_grid_length), (grid_length, grid_length)

    def get_sub_grid(grid, start, end):
        sub_grid = []
        for i in range(start[0], end[0]):
            sub_grid.append(grid[i][start[1]:end[1]])
        return sub_grid
          
    quads = {}
    quads[0] = get_sub_grid(word_grid, quad1_start, quad1_end)
    quads[1] = get_sub_grid(word_grid, quad2_start, quad2_end)
    quads[2] = get_sub_grid(word_grid, quad3_start, quad3_end)
    quads[3] = get_sub_grid(word_grid, quad4_start, quad4_end)
                    

    def get_orientation_random():
        # only one can retain its original position
        l = [0, 1, 2, 3]
        while True:
            random.shuffle(l)
            ordercount = 0
            for i in range(3):
                if l[i] == i:
                    ordercount += 1
            if ordercount > 1:
                continue
            else:
                return(l)
                

    # repack
    orientation = get_orientation_random()
    new_grid = []

    for i in range(len(quads[orientation[0]])):
        c0 = [] if len(quads[orientation[0]]) <= i else quads[orientation[0]][i]
        c1 = [] if len(quads[orientation[1]]) <= i else quads[orientation[1]][i]
        new_grid.append( (c0 + c1) )
    for i in range(len(quads[orientation[2]])):
        c2 = [] if len(quads[orientation[2]]) <= i else quads[orientation[2]][i]
        c3 = [] if len(quads[orientation[3]]) <= i else quads[orientation[3]][i]
        new_grid.append( (c2 + c3) )

    print()
    for i in new_grid:
        for ii in i:
            print(ii + " ", end="")
            outfile.write(ii + " ")
        print()
        outfile.write("\n")
    print()
    

infile.close()
outfile.close()






