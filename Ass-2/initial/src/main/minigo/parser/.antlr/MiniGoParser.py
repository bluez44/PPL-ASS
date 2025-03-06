# Generated from d:/QuangVinh/HCMUT/THIRD-YEAR/PPL/ASS/Ass-2/initial/src/main/minigo/parser/MiniGo.g4 by ANTLR 4.13.1
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,65,538,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,20,
        7,20,2,21,7,21,2,22,7,22,2,23,7,23,2,24,7,24,2,25,7,25,2,26,7,26,
        2,27,7,27,2,28,7,28,2,29,7,29,2,30,7,30,2,31,7,31,2,32,7,32,2,33,
        7,33,2,34,7,34,2,35,7,35,2,36,7,36,2,37,7,37,2,38,7,38,2,39,7,39,
        2,40,7,40,2,41,7,41,2,42,7,42,2,43,7,43,2,44,7,44,2,45,7,45,2,46,
        7,46,2,47,7,47,1,0,4,0,98,8,0,11,0,12,0,99,1,0,1,0,1,1,1,1,1,1,1,
        1,1,1,1,1,3,1,110,8,1,1,2,1,2,1,2,1,2,3,2,116,8,2,1,2,1,2,1,3,1,
        3,1,3,1,3,3,3,124,8,3,1,3,1,3,3,3,128,8,3,1,4,1,4,1,4,1,4,3,4,134,
        8,4,1,4,1,4,3,4,138,8,4,1,5,1,5,1,5,1,5,1,5,1,5,1,5,3,5,147,8,5,
        1,6,1,6,1,6,3,6,152,8,6,1,6,1,6,1,6,1,6,1,7,1,7,1,7,1,7,1,7,1,7,
        1,7,1,7,1,7,3,7,167,8,7,1,8,1,8,1,8,1,8,5,8,173,8,8,10,8,12,8,176,
        9,8,1,8,1,8,1,9,1,9,1,9,1,9,1,9,5,9,185,8,9,10,9,12,9,188,9,9,1,
        9,1,9,3,9,192,8,9,1,9,1,9,1,10,1,10,1,10,1,10,1,10,1,10,1,10,1,10,
        5,10,204,8,10,10,10,12,10,207,9,10,1,10,1,10,1,10,1,11,1,11,1,11,
        1,11,1,11,5,11,217,8,11,10,11,12,11,220,9,11,1,11,1,11,1,11,1,12,
        1,12,1,12,3,12,228,8,12,1,12,1,12,3,12,232,8,12,1,12,1,12,1,13,1,
        13,1,14,1,14,1,14,1,15,1,15,1,15,1,15,3,15,245,8,15,1,15,1,15,3,
        15,249,8,15,1,15,1,15,1,16,1,16,1,16,1,16,1,16,1,16,1,16,3,16,260,
        8,16,1,16,1,16,3,16,264,8,16,1,16,1,16,1,17,1,17,1,17,5,17,271,8,
        17,10,17,12,17,274,9,17,1,18,1,18,1,18,1,19,1,19,1,19,5,19,282,8,
        19,10,19,12,19,285,9,19,1,20,1,20,1,20,1,20,1,20,1,20,1,20,3,20,
        294,8,20,1,21,1,21,1,22,1,22,1,23,1,23,1,24,1,24,1,25,1,25,1,26,
        1,26,1,27,1,27,1,27,1,27,4,27,312,8,27,11,27,12,27,313,1,27,1,27,
        1,28,1,28,1,29,1,29,1,29,4,29,323,8,29,11,29,12,29,324,1,30,1,30,
        1,30,1,31,1,31,1,31,1,31,4,31,334,8,31,11,31,12,31,335,1,31,1,31,
        1,31,1,32,1,32,1,32,1,32,5,32,345,8,32,10,32,12,32,348,9,32,1,32,
        1,32,1,32,1,32,5,32,354,8,32,10,32,12,32,357,9,32,3,32,359,8,32,
        1,32,1,32,1,33,1,33,5,33,365,8,33,10,33,12,33,368,9,33,1,33,1,33,
        3,33,372,8,33,1,34,1,34,1,35,1,35,1,35,1,35,1,35,1,35,1,35,1,35,
        3,35,384,8,35,1,36,1,36,1,36,1,36,3,36,390,8,36,1,37,1,37,1,37,3,
        37,395,8,37,1,38,1,38,1,38,1,38,1,38,1,38,3,38,403,8,38,3,38,405,
        8,38,1,39,1,39,1,39,1,39,1,39,1,39,1,39,1,39,1,39,1,39,3,39,417,
        8,39,1,39,1,39,1,39,3,39,422,8,39,1,39,1,39,1,39,3,39,427,8,39,1,
        39,1,39,1,40,1,40,3,40,433,8,40,1,41,1,41,3,41,437,8,41,1,42,1,42,
        3,42,441,8,42,1,42,3,42,444,8,42,1,43,1,43,1,43,3,43,449,8,43,1,
        43,1,43,3,43,453,8,43,1,43,1,43,3,43,457,8,43,1,44,1,44,3,44,461,
        8,44,1,44,1,44,1,44,1,45,3,45,467,8,45,1,45,1,45,3,45,471,8,45,1,
        45,1,45,1,45,1,45,1,45,3,45,478,8,45,1,46,1,46,1,46,1,46,1,46,1,
        46,1,46,1,46,1,46,1,46,3,46,490,8,46,1,46,1,46,1,46,1,46,3,46,496,
        8,46,1,46,1,46,1,46,1,46,3,46,502,8,46,1,46,3,46,505,8,46,1,46,1,
        46,1,46,1,46,3,46,511,8,46,1,46,1,46,1,46,1,46,1,46,1,46,1,46,1,
        46,1,46,1,46,1,46,1,46,5,46,525,8,46,10,46,12,46,528,9,46,1,47,1,
        47,1,47,5,47,533,8,47,10,47,12,47,536,9,47,1,47,0,1,92,48,0,2,4,
        6,8,10,12,14,16,18,20,22,24,26,28,30,32,34,36,38,40,42,44,46,48,
        50,52,54,56,58,60,62,64,66,68,70,72,74,76,78,80,82,84,86,88,90,92,
        94,0,7,2,0,60,60,64,64,2,0,29,29,53,53,1,0,44,49,1,0,32,34,1,0,30,
        31,1,0,35,40,1,0,41,42,584,0,97,1,0,0,0,2,109,1,0,0,0,4,111,1,0,
        0,0,6,119,1,0,0,0,8,129,1,0,0,0,10,139,1,0,0,0,12,148,1,0,0,0,14,
        157,1,0,0,0,16,168,1,0,0,0,18,179,1,0,0,0,20,195,1,0,0,0,22,211,
        1,0,0,0,24,224,1,0,0,0,26,235,1,0,0,0,28,237,1,0,0,0,30,240,1,0,
        0,0,32,252,1,0,0,0,34,267,1,0,0,0,36,275,1,0,0,0,38,278,1,0,0,0,
        40,293,1,0,0,0,42,295,1,0,0,0,44,297,1,0,0,0,46,299,1,0,0,0,48,301,
        1,0,0,0,50,303,1,0,0,0,52,305,1,0,0,0,54,311,1,0,0,0,56,317,1,0,
        0,0,58,322,1,0,0,0,60,326,1,0,0,0,62,333,1,0,0,0,64,340,1,0,0,0,
        66,362,1,0,0,0,68,373,1,0,0,0,70,383,1,0,0,0,72,385,1,0,0,0,74,394,
        1,0,0,0,76,396,1,0,0,0,78,406,1,0,0,0,80,430,1,0,0,0,82,434,1,0,
        0,0,84,438,1,0,0,0,86,445,1,0,0,0,88,458,1,0,0,0,90,477,1,0,0,0,
        92,510,1,0,0,0,94,529,1,0,0,0,96,98,3,2,1,0,97,96,1,0,0,0,98,99,
        1,0,0,0,99,97,1,0,0,0,99,100,1,0,0,0,100,101,1,0,0,0,101,102,5,0,
        0,1,102,1,1,0,0,0,103,110,3,4,2,0,104,110,3,12,6,0,105,110,3,20,
        10,0,106,110,3,22,11,0,107,110,3,30,15,0,108,110,3,32,16,0,109,103,
        1,0,0,0,109,104,1,0,0,0,109,105,1,0,0,0,109,106,1,0,0,0,109,107,
        1,0,0,0,109,108,1,0,0,0,110,3,1,0,0,0,111,115,5,1,0,0,112,116,3,
        6,3,0,113,116,3,8,4,0,114,116,3,10,5,0,115,112,1,0,0,0,115,113,1,
        0,0,0,115,114,1,0,0,0,116,117,1,0,0,0,117,118,7,0,0,0,118,5,1,0,
        0,0,119,127,5,29,0,0,120,123,3,40,20,0,121,122,5,50,0,0,122,124,
        3,92,46,0,123,121,1,0,0,0,123,124,1,0,0,0,124,128,1,0,0,0,125,126,
        5,50,0,0,126,128,3,92,46,0,127,120,1,0,0,0,127,125,1,0,0,0,128,7,
        1,0,0,0,129,137,5,29,0,0,130,133,3,54,27,0,131,132,5,50,0,0,132,
        134,3,62,31,0,133,131,1,0,0,0,133,134,1,0,0,0,134,138,1,0,0,0,135,
        136,5,50,0,0,136,138,3,62,31,0,137,130,1,0,0,0,137,135,1,0,0,0,138,
        9,1,0,0,0,139,146,5,29,0,0,140,141,3,56,28,0,141,142,5,50,0,0,142,
        143,3,18,9,0,143,147,1,0,0,0,144,145,5,50,0,0,145,147,3,18,9,0,146,
        140,1,0,0,0,146,144,1,0,0,0,147,11,1,0,0,0,148,149,5,2,0,0,149,151,
        5,29,0,0,150,152,3,40,20,0,151,150,1,0,0,0,151,152,1,0,0,0,152,153,
        1,0,0,0,153,154,5,50,0,0,154,155,3,92,46,0,155,156,7,0,0,0,156,13,
        1,0,0,0,157,158,5,29,0,0,158,166,5,3,0,0,159,167,5,53,0,0,160,167,
        5,54,0,0,161,167,5,55,0,0,162,167,5,27,0,0,163,167,5,25,0,0,164,
        167,3,62,31,0,165,167,3,16,8,0,166,159,1,0,0,0,166,160,1,0,0,0,166,
        161,1,0,0,0,166,162,1,0,0,0,166,163,1,0,0,0,166,164,1,0,0,0,166,
        165,1,0,0,0,167,15,1,0,0,0,168,169,5,58,0,0,169,174,3,92,46,0,170,
        171,5,4,0,0,171,173,3,92,46,0,172,170,1,0,0,0,173,176,1,0,0,0,174,
        172,1,0,0,0,174,175,1,0,0,0,175,177,1,0,0,0,176,174,1,0,0,0,177,
        178,5,59,0,0,178,17,1,0,0,0,179,180,5,29,0,0,180,191,5,58,0,0,181,
        182,3,14,7,0,182,183,5,4,0,0,183,185,1,0,0,0,184,181,1,0,0,0,185,
        188,1,0,0,0,186,184,1,0,0,0,186,187,1,0,0,0,187,189,1,0,0,0,188,
        186,1,0,0,0,189,192,3,14,7,0,190,192,1,0,0,0,191,186,1,0,0,0,191,
        190,1,0,0,0,192,193,1,0,0,0,193,194,5,59,0,0,194,19,1,0,0,0,195,
        196,5,5,0,0,196,197,5,29,0,0,197,198,5,6,0,0,198,205,5,58,0,0,199,
        200,5,29,0,0,200,201,3,40,20,0,201,202,7,0,0,0,202,204,1,0,0,0,203,
        199,1,0,0,0,204,207,1,0,0,0,205,203,1,0,0,0,205,206,1,0,0,0,206,
        208,1,0,0,0,207,205,1,0,0,0,208,209,5,59,0,0,209,210,7,0,0,0,210,
        21,1,0,0,0,211,212,5,5,0,0,212,213,5,29,0,0,213,214,5,7,0,0,214,
        218,5,58,0,0,215,217,3,24,12,0,216,215,1,0,0,0,217,220,1,0,0,0,218,
        216,1,0,0,0,218,219,1,0,0,0,219,221,1,0,0,0,220,218,1,0,0,0,221,
        222,5,59,0,0,222,223,7,0,0,0,223,23,1,0,0,0,224,225,5,29,0,0,225,
        227,5,8,0,0,226,228,3,34,17,0,227,226,1,0,0,0,227,228,1,0,0,0,228,
        229,1,0,0,0,229,231,5,9,0,0,230,232,3,40,20,0,231,230,1,0,0,0,231,
        232,1,0,0,0,232,233,1,0,0,0,233,234,7,0,0,0,234,25,1,0,0,0,235,236,
        5,29,0,0,236,27,1,0,0,0,237,238,5,29,0,0,238,239,5,29,0,0,239,29,
        1,0,0,0,240,241,5,10,0,0,241,242,3,26,13,0,242,244,5,8,0,0,243,245,
        3,34,17,0,244,243,1,0,0,0,244,245,1,0,0,0,245,246,1,0,0,0,246,248,
        5,9,0,0,247,249,3,40,20,0,248,247,1,0,0,0,248,249,1,0,0,0,249,250,
        1,0,0,0,250,251,3,66,33,0,251,31,1,0,0,0,252,253,5,10,0,0,253,254,
        5,8,0,0,254,255,3,28,14,0,255,256,5,9,0,0,256,257,3,26,13,0,257,
        259,5,8,0,0,258,260,3,34,17,0,259,258,1,0,0,0,259,260,1,0,0,0,260,
        261,1,0,0,0,261,263,5,9,0,0,262,264,3,40,20,0,263,262,1,0,0,0,263,
        264,1,0,0,0,264,265,1,0,0,0,265,266,3,66,33,0,266,33,1,0,0,0,267,
        272,3,36,18,0,268,269,5,4,0,0,269,271,3,36,18,0,270,268,1,0,0,0,
        271,274,1,0,0,0,272,270,1,0,0,0,272,273,1,0,0,0,273,35,1,0,0,0,274,
        272,1,0,0,0,275,276,3,38,19,0,276,277,3,40,20,0,277,37,1,0,0,0,278,
        283,5,29,0,0,279,280,5,4,0,0,280,282,5,29,0,0,281,279,1,0,0,0,282,
        285,1,0,0,0,283,281,1,0,0,0,283,284,1,0,0,0,284,39,1,0,0,0,285,283,
        1,0,0,0,286,294,3,42,21,0,287,294,3,44,22,0,288,294,3,46,23,0,289,
        294,3,48,24,0,290,294,3,50,25,0,291,294,3,54,27,0,292,294,3,56,28,
        0,293,286,1,0,0,0,293,287,1,0,0,0,293,288,1,0,0,0,293,289,1,0,0,
        0,293,290,1,0,0,0,293,291,1,0,0,0,293,292,1,0,0,0,294,41,1,0,0,0,
        295,296,5,11,0,0,296,43,1,0,0,0,297,298,5,12,0,0,298,45,1,0,0,0,
        299,300,5,26,0,0,300,47,1,0,0,0,301,302,5,13,0,0,302,49,1,0,0,0,
        303,304,5,14,0,0,304,51,1,0,0,0,305,306,7,1,0,0,306,53,1,0,0,0,307,
        308,5,15,0,0,308,309,3,52,26,0,309,310,5,16,0,0,310,312,1,0,0,0,
        311,307,1,0,0,0,312,313,1,0,0,0,313,311,1,0,0,0,313,314,1,0,0,0,
        314,315,1,0,0,0,315,316,3,40,20,0,316,55,1,0,0,0,317,318,5,29,0,
        0,318,57,1,0,0,0,319,320,5,15,0,0,320,321,5,53,0,0,321,323,5,16,
        0,0,322,319,1,0,0,0,323,324,1,0,0,0,324,322,1,0,0,0,324,325,1,0,
        0,0,325,59,1,0,0,0,326,327,5,29,0,0,327,328,3,58,29,0,328,61,1,0,
        0,0,329,330,5,15,0,0,330,331,3,52,26,0,331,332,5,16,0,0,332,334,
        1,0,0,0,333,329,1,0,0,0,334,335,1,0,0,0,335,333,1,0,0,0,335,336,
        1,0,0,0,336,337,1,0,0,0,337,338,3,40,20,0,338,339,3,64,32,0,339,
        63,1,0,0,0,340,358,5,58,0,0,341,342,3,64,32,0,342,343,5,4,0,0,343,
        345,1,0,0,0,344,341,1,0,0,0,345,348,1,0,0,0,346,344,1,0,0,0,346,
        347,1,0,0,0,347,349,1,0,0,0,348,346,1,0,0,0,349,359,3,64,32,0,350,
        355,3,92,46,0,351,352,5,4,0,0,352,354,3,92,46,0,353,351,1,0,0,0,
        354,357,1,0,0,0,355,353,1,0,0,0,355,356,1,0,0,0,356,359,1,0,0,0,
        357,355,1,0,0,0,358,346,1,0,0,0,358,350,1,0,0,0,359,360,1,0,0,0,
        360,361,5,59,0,0,361,65,1,0,0,0,362,366,5,58,0,0,363,365,3,70,35,
        0,364,363,1,0,0,0,365,368,1,0,0,0,366,364,1,0,0,0,366,367,1,0,0,
        0,367,369,1,0,0,0,368,366,1,0,0,0,369,371,5,59,0,0,370,372,5,60,
        0,0,371,370,1,0,0,0,371,372,1,0,0,0,372,67,1,0,0,0,373,374,5,17,
        0,0,374,69,1,0,0,0,375,384,3,2,1,0,376,384,3,72,36,0,377,384,3,76,
        38,0,378,384,3,78,39,0,379,384,3,80,40,0,380,384,3,82,41,0,381,384,
        3,84,42,0,382,384,3,86,43,0,383,375,1,0,0,0,383,376,1,0,0,0,383,
        377,1,0,0,0,383,378,1,0,0,0,383,379,1,0,0,0,383,380,1,0,0,0,383,
        381,1,0,0,0,383,382,1,0,0,0,384,71,1,0,0,0,385,386,3,74,37,0,386,
        387,7,2,0,0,387,389,3,92,46,0,388,390,5,60,0,0,389,388,1,0,0,0,389,
        390,1,0,0,0,390,73,1,0,0,0,391,395,5,29,0,0,392,395,3,60,30,0,393,
        395,3,88,44,0,394,391,1,0,0,0,394,392,1,0,0,0,394,393,1,0,0,0,395,
        75,1,0,0,0,396,397,5,18,0,0,397,398,3,92,46,0,398,404,3,66,33,0,
        399,402,5,19,0,0,400,403,3,76,38,0,401,403,3,66,33,0,402,400,1,0,
        0,0,402,401,1,0,0,0,403,405,1,0,0,0,404,399,1,0,0,0,404,405,1,0,
        0,0,405,77,1,0,0,0,406,426,5,20,0,0,407,408,3,72,36,0,408,409,5,
        60,0,0,409,410,3,92,46,0,410,411,5,60,0,0,411,412,3,72,36,0,412,
        427,1,0,0,0,413,427,3,92,46,0,414,417,5,29,0,0,415,417,3,68,34,0,
        416,414,1,0,0,0,416,415,1,0,0,0,417,418,1,0,0,0,418,421,5,4,0,0,
        419,422,5,29,0,0,420,422,3,68,34,0,421,419,1,0,0,0,421,420,1,0,0,
        0,422,423,1,0,0,0,423,424,5,44,0,0,424,425,5,21,0,0,425,427,5,29,
        0,0,426,407,1,0,0,0,426,413,1,0,0,0,426,416,1,0,0,0,427,428,1,0,
        0,0,428,429,3,66,33,0,429,79,1,0,0,0,430,432,5,23,0,0,431,433,5,
        60,0,0,432,431,1,0,0,0,432,433,1,0,0,0,433,81,1,0,0,0,434,436,5,
        24,0,0,435,437,5,60,0,0,436,435,1,0,0,0,436,437,1,0,0,0,437,83,1,
        0,0,0,438,440,5,22,0,0,439,441,3,92,46,0,440,439,1,0,0,0,440,441,
        1,0,0,0,441,443,1,0,0,0,442,444,5,60,0,0,443,442,1,0,0,0,443,444,
        1,0,0,0,444,85,1,0,0,0,445,448,5,29,0,0,446,447,5,51,0,0,447,449,
        5,29,0,0,448,446,1,0,0,0,448,449,1,0,0,0,449,450,1,0,0,0,450,452,
        5,8,0,0,451,453,3,94,47,0,452,451,1,0,0,0,452,453,1,0,0,0,453,454,
        1,0,0,0,454,456,5,9,0,0,455,457,7,0,0,0,456,455,1,0,0,0,456,457,
        1,0,0,0,457,87,1,0,0,0,458,460,5,29,0,0,459,461,3,58,29,0,460,459,
        1,0,0,0,460,461,1,0,0,0,461,462,1,0,0,0,462,463,5,51,0,0,463,464,
        5,29,0,0,464,89,1,0,0,0,465,467,5,31,0,0,466,465,1,0,0,0,466,467,
        1,0,0,0,467,468,1,0,0,0,468,478,5,53,0,0,469,471,5,31,0,0,470,469,
        1,0,0,0,470,471,1,0,0,0,471,472,1,0,0,0,472,478,5,54,0,0,473,478,
        5,27,0,0,474,478,5,55,0,0,475,478,5,25,0,0,476,478,5,29,0,0,477,
        466,1,0,0,0,477,470,1,0,0,0,477,473,1,0,0,0,477,474,1,0,0,0,477,
        475,1,0,0,0,477,476,1,0,0,0,478,91,1,0,0,0,479,480,6,46,-1,0,480,
        481,5,43,0,0,481,511,3,92,46,9,482,483,5,8,0,0,483,484,3,92,46,0,
        484,485,5,9,0,0,485,511,1,0,0,0,486,487,5,29,0,0,487,489,5,8,0,0,
        488,490,3,94,47,0,489,488,1,0,0,0,489,490,1,0,0,0,490,491,1,0,0,
        0,491,511,5,9,0,0,492,511,3,60,30,0,493,495,5,29,0,0,494,496,3,58,
        29,0,495,494,1,0,0,0,495,496,1,0,0,0,496,497,1,0,0,0,497,498,5,51,
        0,0,498,504,5,29,0,0,499,501,5,8,0,0,500,502,3,94,47,0,501,500,1,
        0,0,0,501,502,1,0,0,0,502,503,1,0,0,0,503,505,5,9,0,0,504,499,1,
        0,0,0,504,505,1,0,0,0,505,511,1,0,0,0,506,511,3,90,45,0,507,511,
        3,88,44,0,508,511,3,62,31,0,509,511,3,18,9,0,510,479,1,0,0,0,510,
        482,1,0,0,0,510,486,1,0,0,0,510,492,1,0,0,0,510,493,1,0,0,0,510,
        506,1,0,0,0,510,507,1,0,0,0,510,508,1,0,0,0,510,509,1,0,0,0,511,
        526,1,0,0,0,512,513,10,13,0,0,513,514,7,3,0,0,514,525,3,92,46,14,
        515,516,10,12,0,0,516,517,7,4,0,0,517,525,3,92,46,13,518,519,10,
        11,0,0,519,520,7,5,0,0,520,525,3,92,46,12,521,522,10,10,0,0,522,
        523,7,6,0,0,523,525,3,92,46,11,524,512,1,0,0,0,524,515,1,0,0,0,524,
        518,1,0,0,0,524,521,1,0,0,0,525,528,1,0,0,0,526,524,1,0,0,0,526,
        527,1,0,0,0,527,93,1,0,0,0,528,526,1,0,0,0,529,534,3,92,46,0,530,
        531,5,4,0,0,531,533,3,92,46,0,532,530,1,0,0,0,533,536,1,0,0,0,534,
        532,1,0,0,0,534,535,1,0,0,0,535,95,1,0,0,0,536,534,1,0,0,0,59,99,
        109,115,123,127,133,137,146,151,166,174,186,191,205,218,227,231,
        244,248,259,263,272,283,293,313,324,335,346,355,358,366,371,383,
        389,394,402,404,416,421,426,432,436,440,443,448,452,456,460,466,
        470,477,489,495,501,504,510,524,526,534
    ]

class MiniGoParser ( Parser ):

    grammarFileName = "MiniGo.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'var'", "'const'", "':'", "','", "'type'", 
                     "'struct'", "'interface'", "'('", "')'", "'func'", 
                     "'int'", "'float'", "'string'", "'void'", "'['", "']'", 
                     "'_'", "'if'", "'else'", "'for'", "'range'", "'return'", 
                     "'break'", "'continue'", "'nil'", "'boolean'", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "'+'", "'-'", "'*'", "'/'", 
                     "'%'", "'=='", "'!='", "'<'", "'<='", "'>'", "'>='", 
                     "'&&'", "'||'", "'!'", "':='", "'+='", "'-='", "'*='", 
                     "'/='", "'%='", "'='", "'.'", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "'{'", "'}'", "';'", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "'\\n'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "RETURN", "BREAK", "CONTINUE", 
                      "NIL", "BOOLEAN", "BOOLLIT", "KEYWORD", "ID", "ADD_OP", 
                      "SUB_OP", "MUL_OP", "DIV_OP", "MOD_OP", "EQ_OP", "NEQ_OP", 
                      "LT_OP", "LTEQ_OP", "GT_OP", "GTEQ_OP", "AND_OP", 
                      "OR_OP", "NOT_OP", "ASS_OP", "ADD_ASS_OP", "SUB_ASS_OP", 
                      "MUL_ASS_OP", "DIV_ASS_OP", "MOD_ASS_OP", "INIT_OP", 
                      "ACCESS_OP", "OPERATOR", "INTLIT", "FLOATLIT", "STRINGLIT", 
                      "UNCLOSE_STRING", "ILLEGAL_ESCAPE", "LBRACE", "RBRACE", 
                      "SEMI", "SEPARATOR", "WS", "COMMENT", "NEWLINE", "ERROR_CHAR" ]

    RULE_program = 0
    RULE_decl = 1
    RULE_vardecl = 2
    RULE_vardecl_nor = 3
    RULE_vardecl_array = 4
    RULE_vardecl_obj = 5
    RULE_constdecl = 6
    RULE_funcVar = 7
    RULE_arrayVar = 8
    RULE_structLiteral = 9
    RULE_structdecl = 10
    RULE_interfaceType = 11
    RULE_prototype = 12
    RULE_funcname = 13
    RULE_reciver = 14
    RULE_funcdecl = 15
    RULE_methoddecl = 16
    RULE_paramlist = 17
    RULE_paramdecl = 18
    RULE_ids = 19
    RULE_datatype = 20
    RULE_intType = 21
    RULE_floatType = 22
    RULE_boolType = 23
    RULE_stringType = 24
    RULE_voidType = 25
    RULE_dimenstype = 26
    RULE_arrayType = 27
    RULE_structType = 28
    RULE_arrayAccess = 29
    RULE_arrayCell = 30
    RULE_arrayLiteral = 31
    RULE_multidimarray = 32
    RULE_block = 33
    RULE_blank_id = 34
    RULE_stmt = 35
    RULE_assignstmt = 36
    RULE_lval = 37
    RULE_ifstmt = 38
    RULE_forstmt = 39
    RULE_breakstmt = 40
    RULE_continuestmt = 41
    RULE_returnstmt = 42
    RULE_callstmt = 43
    RULE_fieldAccess = 44
    RULE_term = 45
    RULE_expr = 46
    RULE_arglist = 47

    ruleNames =  [ "program", "decl", "vardecl", "vardecl_nor", "vardecl_array", 
                   "vardecl_obj", "constdecl", "funcVar", "arrayVar", "structLiteral", 
                   "structdecl", "interfaceType", "prototype", "funcname", 
                   "reciver", "funcdecl", "methoddecl", "paramlist", "paramdecl", 
                   "ids", "datatype", "intType", "floatType", "boolType", 
                   "stringType", "voidType", "dimenstype", "arrayType", 
                   "structType", "arrayAccess", "arrayCell", "arrayLiteral", 
                   "multidimarray", "block", "blank_id", "stmt", "assignstmt", 
                   "lval", "ifstmt", "forstmt", "breakstmt", "continuestmt", 
                   "returnstmt", "callstmt", "fieldAccess", "term", "expr", 
                   "arglist" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    T__3=4
    T__4=5
    T__5=6
    T__6=7
    T__7=8
    T__8=9
    T__9=10
    T__10=11
    T__11=12
    T__12=13
    T__13=14
    T__14=15
    T__15=16
    T__16=17
    T__17=18
    T__18=19
    T__19=20
    T__20=21
    RETURN=22
    BREAK=23
    CONTINUE=24
    NIL=25
    BOOLEAN=26
    BOOLLIT=27
    KEYWORD=28
    ID=29
    ADD_OP=30
    SUB_OP=31
    MUL_OP=32
    DIV_OP=33
    MOD_OP=34
    EQ_OP=35
    NEQ_OP=36
    LT_OP=37
    LTEQ_OP=38
    GT_OP=39
    GTEQ_OP=40
    AND_OP=41
    OR_OP=42
    NOT_OP=43
    ASS_OP=44
    ADD_ASS_OP=45
    SUB_ASS_OP=46
    MUL_ASS_OP=47
    DIV_ASS_OP=48
    MOD_ASS_OP=49
    INIT_OP=50
    ACCESS_OP=51
    OPERATOR=52
    INTLIT=53
    FLOATLIT=54
    STRINGLIT=55
    UNCLOSE_STRING=56
    ILLEGAL_ESCAPE=57
    LBRACE=58
    RBRACE=59
    SEMI=60
    SEPARATOR=61
    WS=62
    COMMENT=63
    NEWLINE=64
    ERROR_CHAR=65

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.1")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(MiniGoParser.EOF, 0)

        def decl(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.DeclContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.DeclContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_program




    def program(self):

        localctx = MiniGoParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 97 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 96
                self.decl()
                self.state = 99 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & 1062) != 0)):
                    break

            self.state = 101
            self.match(MiniGoParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def vardecl(self):
            return self.getTypedRuleContext(MiniGoParser.VardeclContext,0)


        def constdecl(self):
            return self.getTypedRuleContext(MiniGoParser.ConstdeclContext,0)


        def structdecl(self):
            return self.getTypedRuleContext(MiniGoParser.StructdeclContext,0)


        def interfaceType(self):
            return self.getTypedRuleContext(MiniGoParser.InterfaceTypeContext,0)


        def funcdecl(self):
            return self.getTypedRuleContext(MiniGoParser.FuncdeclContext,0)


        def methoddecl(self):
            return self.getTypedRuleContext(MiniGoParser.MethoddeclContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_decl




    def decl(self):

        localctx = MiniGoParser.DeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_decl)
        try:
            self.state = 109
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,1,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 103
                self.vardecl()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 104
                self.constdecl()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 105
                self.structdecl()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 106
                self.interfaceType()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 107
                self.funcdecl()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 108
                self.methoddecl()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class VardeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def NEWLINE(self):
            return self.getToken(MiniGoParser.NEWLINE, 0)

        def vardecl_nor(self):
            return self.getTypedRuleContext(MiniGoParser.Vardecl_norContext,0)


        def vardecl_array(self):
            return self.getTypedRuleContext(MiniGoParser.Vardecl_arrayContext,0)


        def vardecl_obj(self):
            return self.getTypedRuleContext(MiniGoParser.Vardecl_objContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_vardecl




    def vardecl(self):

        localctx = MiniGoParser.VardeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_vardecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 111
            self.match(MiniGoParser.T__0)
            self.state = 115
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,2,self._ctx)
            if la_ == 1:
                self.state = 112
                self.vardecl_nor()
                pass

            elif la_ == 2:
                self.state = 113
                self.vardecl_array()
                pass

            elif la_ == 3:
                self.state = 114
                self.vardecl_obj()
                pass


            self.state = 117
            _la = self._input.LA(1)
            if not(_la==60 or _la==64):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Vardecl_norContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def datatype(self):
            return self.getTypedRuleContext(MiniGoParser.DatatypeContext,0)


        def INIT_OP(self):
            return self.getToken(MiniGoParser.INIT_OP, 0)

        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_vardecl_nor




    def vardecl_nor(self):

        localctx = MiniGoParser.Vardecl_norContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_vardecl_nor)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 119
            self.match(MiniGoParser.ID)
            self.state = 127
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [11, 12, 13, 14, 15, 26, 29]:
                self.state = 120
                self.datatype()
                self.state = 123
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==50:
                    self.state = 121
                    self.match(MiniGoParser.INIT_OP)
                    self.state = 122
                    self.expr(0)


                pass
            elif token in [50]:
                self.state = 125
                self.match(MiniGoParser.INIT_OP)
                self.state = 126
                self.expr(0)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Vardecl_arrayContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def arrayType(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayTypeContext,0)


        def INIT_OP(self):
            return self.getToken(MiniGoParser.INIT_OP, 0)

        def arrayLiteral(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayLiteralContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_vardecl_array




    def vardecl_array(self):

        localctx = MiniGoParser.Vardecl_arrayContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_vardecl_array)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 129
            self.match(MiniGoParser.ID)
            self.state = 137
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [15]:
                self.state = 130
                self.arrayType()
                self.state = 133
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==50:
                    self.state = 131
                    self.match(MiniGoParser.INIT_OP)
                    self.state = 132
                    self.arrayLiteral()


                pass
            elif token in [50]:
                self.state = 135
                self.match(MiniGoParser.INIT_OP)
                self.state = 136
                self.arrayLiteral()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Vardecl_objContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def structType(self):
            return self.getTypedRuleContext(MiniGoParser.StructTypeContext,0)


        def INIT_OP(self):
            return self.getToken(MiniGoParser.INIT_OP, 0)

        def structLiteral(self):
            return self.getTypedRuleContext(MiniGoParser.StructLiteralContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_vardecl_obj




    def vardecl_obj(self):

        localctx = MiniGoParser.Vardecl_objContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_vardecl_obj)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 139
            self.match(MiniGoParser.ID)
            self.state = 146
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [29]:
                self.state = 140
                self.structType()
                self.state = 141
                self.match(MiniGoParser.INIT_OP)
                self.state = 142
                self.structLiteral()
                pass
            elif token in [50]:
                self.state = 144
                self.match(MiniGoParser.INIT_OP)
                self.state = 145
                self.structLiteral()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConstdeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def INIT_OP(self):
            return self.getToken(MiniGoParser.INIT_OP, 0)

        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def NEWLINE(self):
            return self.getToken(MiniGoParser.NEWLINE, 0)

        def datatype(self):
            return self.getTypedRuleContext(MiniGoParser.DatatypeContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_constdecl




    def constdecl(self):

        localctx = MiniGoParser.ConstdeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_constdecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 148
            self.match(MiniGoParser.T__1)
            self.state = 149
            self.match(MiniGoParser.ID)
            self.state = 151
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 604043264) != 0):
                self.state = 150
                self.datatype()


            self.state = 153
            self.match(MiniGoParser.INIT_OP)
            self.state = 154
            self.expr(0)
            self.state = 155
            _la = self._input.LA(1)
            if not(_la==60 or _la==64):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FuncVarContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def INTLIT(self):
            return self.getToken(MiniGoParser.INTLIT, 0)

        def FLOATLIT(self):
            return self.getToken(MiniGoParser.FLOATLIT, 0)

        def STRINGLIT(self):
            return self.getToken(MiniGoParser.STRINGLIT, 0)

        def BOOLLIT(self):
            return self.getToken(MiniGoParser.BOOLLIT, 0)

        def NIL(self):
            return self.getToken(MiniGoParser.NIL, 0)

        def arrayLiteral(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayLiteralContext,0)


        def arrayVar(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayVarContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_funcVar




    def funcVar(self):

        localctx = MiniGoParser.FuncVarContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_funcVar)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 157
            self.match(MiniGoParser.ID)
            self.state = 158
            self.match(MiniGoParser.T__2)
            self.state = 166
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [53]:
                self.state = 159
                self.match(MiniGoParser.INTLIT)
                pass
            elif token in [54]:
                self.state = 160
                self.match(MiniGoParser.FLOATLIT)
                pass
            elif token in [55]:
                self.state = 161
                self.match(MiniGoParser.STRINGLIT)
                pass
            elif token in [27]:
                self.state = 162
                self.match(MiniGoParser.BOOLLIT)
                pass
            elif token in [25]:
                self.state = 163
                self.match(MiniGoParser.NIL)
                pass
            elif token in [15]:
                self.state = 164
                self.arrayLiteral()
                pass
            elif token in [58]:
                self.state = 165
                self.arrayVar()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArrayVarContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LBRACE(self):
            return self.getToken(MiniGoParser.LBRACE, 0)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ExprContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ExprContext,i)


        def RBRACE(self):
            return self.getToken(MiniGoParser.RBRACE, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_arrayVar




    def arrayVar(self):

        localctx = MiniGoParser.ArrayVarContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_arrayVar)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 168
            self.match(MiniGoParser.LBRACE)
            self.state = 169
            self.expr(0)
            self.state = 174
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==4:
                self.state = 170
                self.match(MiniGoParser.T__3)
                self.state = 171
                self.expr(0)
                self.state = 176
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 177
            self.match(MiniGoParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StructLiteralContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def LBRACE(self):
            return self.getToken(MiniGoParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(MiniGoParser.RBRACE, 0)

        def funcVar(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.FuncVarContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.FuncVarContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_structLiteral




    def structLiteral(self):

        localctx = MiniGoParser.StructLiteralContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_structLiteral)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 179
            self.match(MiniGoParser.ID)
            self.state = 180
            self.match(MiniGoParser.LBRACE)
            self.state = 191
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [29]:
                self.state = 186
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,11,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 181
                        self.funcVar()
                        self.state = 182
                        self.match(MiniGoParser.T__3) 
                    self.state = 188
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,11,self._ctx)

                self.state = 189
                self.funcVar()
                pass
            elif token in [59]:
                pass
            else:
                raise NoViableAltException(self)

            self.state = 193
            self.match(MiniGoParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StructdeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

        def LBRACE(self):
            return self.getToken(MiniGoParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(MiniGoParser.RBRACE, 0)

        def SEMI(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.SEMI)
            else:
                return self.getToken(MiniGoParser.SEMI, i)

        def NEWLINE(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.NEWLINE)
            else:
                return self.getToken(MiniGoParser.NEWLINE, i)

        def datatype(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.DatatypeContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.DatatypeContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_structdecl




    def structdecl(self):

        localctx = MiniGoParser.StructdeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_structdecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 195
            self.match(MiniGoParser.T__4)
            self.state = 196
            self.match(MiniGoParser.ID)
            self.state = 197
            self.match(MiniGoParser.T__5)
            self.state = 198
            self.match(MiniGoParser.LBRACE)
            self.state = 205
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==29:
                self.state = 199
                self.match(MiniGoParser.ID)
                self.state = 200
                self.datatype()
                self.state = 201
                _la = self._input.LA(1)
                if not(_la==60 or _la==64):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 207
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 208
            self.match(MiniGoParser.RBRACE)
            self.state = 209
            _la = self._input.LA(1)
            if not(_la==60 or _la==64):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InterfaceTypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def LBRACE(self):
            return self.getToken(MiniGoParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(MiniGoParser.RBRACE, 0)

        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def NEWLINE(self):
            return self.getToken(MiniGoParser.NEWLINE, 0)

        def prototype(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.PrototypeContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.PrototypeContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_interfaceType




    def interfaceType(self):

        localctx = MiniGoParser.InterfaceTypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_interfaceType)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 211
            self.match(MiniGoParser.T__4)
            self.state = 212
            self.match(MiniGoParser.ID)
            self.state = 213
            self.match(MiniGoParser.T__6)
            self.state = 214
            self.match(MiniGoParser.LBRACE)
            self.state = 218
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==29:
                self.state = 215
                self.prototype()
                self.state = 220
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 221
            self.match(MiniGoParser.RBRACE)
            self.state = 222
            _la = self._input.LA(1)
            if not(_la==60 or _la==64):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PrototypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def NEWLINE(self):
            return self.getToken(MiniGoParser.NEWLINE, 0)

        def paramlist(self):
            return self.getTypedRuleContext(MiniGoParser.ParamlistContext,0)


        def datatype(self):
            return self.getTypedRuleContext(MiniGoParser.DatatypeContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_prototype




    def prototype(self):

        localctx = MiniGoParser.PrototypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_prototype)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 224
            self.match(MiniGoParser.ID)
            self.state = 225
            self.match(MiniGoParser.T__7)
            self.state = 227
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==29:
                self.state = 226
                self.paramlist()


            self.state = 229
            self.match(MiniGoParser.T__8)
            self.state = 231
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 604043264) != 0):
                self.state = 230
                self.datatype()


            self.state = 233
            _la = self._input.LA(1)
            if not(_la==60 or _la==64):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FuncnameContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_funcname




    def funcname(self):

        localctx = MiniGoParser.FuncnameContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_funcname)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 235
            self.match(MiniGoParser.ID)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ReciverContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

        def getRuleIndex(self):
            return MiniGoParser.RULE_reciver




    def reciver(self):

        localctx = MiniGoParser.ReciverContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_reciver)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 237
            self.match(MiniGoParser.ID)
            self.state = 238
            self.match(MiniGoParser.ID)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FuncdeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def funcname(self):
            return self.getTypedRuleContext(MiniGoParser.FuncnameContext,0)


        def block(self):
            return self.getTypedRuleContext(MiniGoParser.BlockContext,0)


        def paramlist(self):
            return self.getTypedRuleContext(MiniGoParser.ParamlistContext,0)


        def datatype(self):
            return self.getTypedRuleContext(MiniGoParser.DatatypeContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_funcdecl




    def funcdecl(self):

        localctx = MiniGoParser.FuncdeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_funcdecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 240
            self.match(MiniGoParser.T__9)
            self.state = 241
            self.funcname()
            self.state = 242
            self.match(MiniGoParser.T__7)
            self.state = 244
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==29:
                self.state = 243
                self.paramlist()


            self.state = 246
            self.match(MiniGoParser.T__8)
            self.state = 248
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 604043264) != 0):
                self.state = 247
                self.datatype()


            self.state = 250
            self.block()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MethoddeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def reciver(self):
            return self.getTypedRuleContext(MiniGoParser.ReciverContext,0)


        def funcname(self):
            return self.getTypedRuleContext(MiniGoParser.FuncnameContext,0)


        def block(self):
            return self.getTypedRuleContext(MiniGoParser.BlockContext,0)


        def paramlist(self):
            return self.getTypedRuleContext(MiniGoParser.ParamlistContext,0)


        def datatype(self):
            return self.getTypedRuleContext(MiniGoParser.DatatypeContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_methoddecl




    def methoddecl(self):

        localctx = MiniGoParser.MethoddeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_methoddecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 252
            self.match(MiniGoParser.T__9)
            self.state = 253
            self.match(MiniGoParser.T__7)
            self.state = 254
            self.reciver()
            self.state = 255
            self.match(MiniGoParser.T__8)
            self.state = 256
            self.funcname()
            self.state = 257
            self.match(MiniGoParser.T__7)
            self.state = 259
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==29:
                self.state = 258
                self.paramlist()


            self.state = 261
            self.match(MiniGoParser.T__8)
            self.state = 263
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 604043264) != 0):
                self.state = 262
                self.datatype()


            self.state = 265
            self.block()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ParamlistContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def paramdecl(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ParamdeclContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ParamdeclContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_paramlist




    def paramlist(self):

        localctx = MiniGoParser.ParamlistContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_paramlist)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 267
            self.paramdecl()
            self.state = 272
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==4:
                self.state = 268
                self.match(MiniGoParser.T__3)
                self.state = 269
                self.paramdecl()
                self.state = 274
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ParamdeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ids(self):
            return self.getTypedRuleContext(MiniGoParser.IdsContext,0)


        def datatype(self):
            return self.getTypedRuleContext(MiniGoParser.DatatypeContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_paramdecl




    def paramdecl(self):

        localctx = MiniGoParser.ParamdeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_paramdecl)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 275
            self.ids()
            self.state = 276
            self.datatype()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IdsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

        def getRuleIndex(self):
            return MiniGoParser.RULE_ids




    def ids(self):

        localctx = MiniGoParser.IdsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_ids)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 278
            self.match(MiniGoParser.ID)
            self.state = 283
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==4:
                self.state = 279
                self.match(MiniGoParser.T__3)
                self.state = 280
                self.match(MiniGoParser.ID)
                self.state = 285
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DatatypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def intType(self):
            return self.getTypedRuleContext(MiniGoParser.IntTypeContext,0)


        def floatType(self):
            return self.getTypedRuleContext(MiniGoParser.FloatTypeContext,0)


        def boolType(self):
            return self.getTypedRuleContext(MiniGoParser.BoolTypeContext,0)


        def stringType(self):
            return self.getTypedRuleContext(MiniGoParser.StringTypeContext,0)


        def voidType(self):
            return self.getTypedRuleContext(MiniGoParser.VoidTypeContext,0)


        def arrayType(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayTypeContext,0)


        def structType(self):
            return self.getTypedRuleContext(MiniGoParser.StructTypeContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_datatype




    def datatype(self):

        localctx = MiniGoParser.DatatypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 40, self.RULE_datatype)
        try:
            self.state = 293
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [11]:
                self.enterOuterAlt(localctx, 1)
                self.state = 286
                self.intType()
                pass
            elif token in [12]:
                self.enterOuterAlt(localctx, 2)
                self.state = 287
                self.floatType()
                pass
            elif token in [26]:
                self.enterOuterAlt(localctx, 3)
                self.state = 288
                self.boolType()
                pass
            elif token in [13]:
                self.enterOuterAlt(localctx, 4)
                self.state = 289
                self.stringType()
                pass
            elif token in [14]:
                self.enterOuterAlt(localctx, 5)
                self.state = 290
                self.voidType()
                pass
            elif token in [15]:
                self.enterOuterAlt(localctx, 6)
                self.state = 291
                self.arrayType()
                pass
            elif token in [29]:
                self.enterOuterAlt(localctx, 7)
                self.state = 292
                self.structType()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IntTypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return MiniGoParser.RULE_intType




    def intType(self):

        localctx = MiniGoParser.IntTypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 42, self.RULE_intType)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 295
            self.match(MiniGoParser.T__10)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FloatTypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return MiniGoParser.RULE_floatType




    def floatType(self):

        localctx = MiniGoParser.FloatTypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 44, self.RULE_floatType)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 297
            self.match(MiniGoParser.T__11)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BoolTypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def BOOLEAN(self):
            return self.getToken(MiniGoParser.BOOLEAN, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_boolType




    def boolType(self):

        localctx = MiniGoParser.BoolTypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 46, self.RULE_boolType)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 299
            self.match(MiniGoParser.BOOLEAN)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StringTypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return MiniGoParser.RULE_stringType




    def stringType(self):

        localctx = MiniGoParser.StringTypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 48, self.RULE_stringType)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 301
            self.match(MiniGoParser.T__12)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class VoidTypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return MiniGoParser.RULE_voidType




    def voidType(self):

        localctx = MiniGoParser.VoidTypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 50, self.RULE_voidType)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 303
            self.match(MiniGoParser.T__13)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DimenstypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INTLIT(self):
            return self.getToken(MiniGoParser.INTLIT, 0)

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_dimenstype




    def dimenstype(self):

        localctx = MiniGoParser.DimenstypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 52, self.RULE_dimenstype)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 305
            _la = self._input.LA(1)
            if not(_la==29 or _la==53):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArrayTypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def datatype(self):
            return self.getTypedRuleContext(MiniGoParser.DatatypeContext,0)


        def dimenstype(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.DimenstypeContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.DimenstypeContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_arrayType




    def arrayType(self):

        localctx = MiniGoParser.ArrayTypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 54, self.RULE_arrayType)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 311 
            self._errHandler.sync(self)
            _alt = 1
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt == 1:
                    self.state = 307
                    self.match(MiniGoParser.T__14)
                    self.state = 308
                    self.dimenstype()
                    self.state = 309
                    self.match(MiniGoParser.T__15)

                else:
                    raise NoViableAltException(self)
                self.state = 313 
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,24,self._ctx)

            self.state = 315
            self.datatype()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StructTypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_structType




    def structType(self):

        localctx = MiniGoParser.StructTypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 56, self.RULE_structType)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 317
            self.match(MiniGoParser.ID)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArrayAccessContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INTLIT(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.INTLIT)
            else:
                return self.getToken(MiniGoParser.INTLIT, i)

        def getRuleIndex(self):
            return MiniGoParser.RULE_arrayAccess




    def arrayAccess(self):

        localctx = MiniGoParser.ArrayAccessContext(self, self._ctx, self.state)
        self.enterRule(localctx, 58, self.RULE_arrayAccess)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 322 
            self._errHandler.sync(self)
            _alt = 1
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt == 1:
                    self.state = 319
                    self.match(MiniGoParser.T__14)
                    self.state = 320
                    self.match(MiniGoParser.INTLIT)
                    self.state = 321
                    self.match(MiniGoParser.T__15)

                else:
                    raise NoViableAltException(self)
                self.state = 324 
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,25,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArrayCellContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def arrayAccess(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayAccessContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_arrayCell




    def arrayCell(self):

        localctx = MiniGoParser.ArrayCellContext(self, self._ctx, self.state)
        self.enterRule(localctx, 60, self.RULE_arrayCell)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 326
            self.match(MiniGoParser.ID)
            self.state = 327
            self.arrayAccess()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArrayLiteralContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def datatype(self):
            return self.getTypedRuleContext(MiniGoParser.DatatypeContext,0)


        def multidimarray(self):
            return self.getTypedRuleContext(MiniGoParser.MultidimarrayContext,0)


        def dimenstype(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.DimenstypeContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.DimenstypeContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_arrayLiteral




    def arrayLiteral(self):

        localctx = MiniGoParser.ArrayLiteralContext(self, self._ctx, self.state)
        self.enterRule(localctx, 62, self.RULE_arrayLiteral)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 333 
            self._errHandler.sync(self)
            _alt = 1
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt == 1:
                    self.state = 329
                    self.match(MiniGoParser.T__14)
                    self.state = 330
                    self.dimenstype()
                    self.state = 331
                    self.match(MiniGoParser.T__15)

                else:
                    raise NoViableAltException(self)
                self.state = 335 
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,26,self._ctx)

            self.state = 337
            self.datatype()
            self.state = 338
            self.multidimarray()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MultidimarrayContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LBRACE(self):
            return self.getToken(MiniGoParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(MiniGoParser.RBRACE, 0)

        def multidimarray(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.MultidimarrayContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.MultidimarrayContext,i)


        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ExprContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ExprContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_multidimarray




    def multidimarray(self):

        localctx = MiniGoParser.MultidimarrayContext(self, self._ctx, self.state)
        self.enterRule(localctx, 64, self.RULE_multidimarray)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 340
            self.match(MiniGoParser.LBRACE)
            self.state = 358
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [58]:
                self.state = 346
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,27,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 341
                        self.multidimarray()
                        self.state = 342
                        self.match(MiniGoParser.T__3) 
                    self.state = 348
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,27,self._ctx)

                self.state = 349
                self.multidimarray()
                pass
            elif token in [8, 15, 25, 27, 29, 31, 43, 53, 54, 55]:
                self.state = 350
                self.expr(0)
                self.state = 355
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==4:
                    self.state = 351
                    self.match(MiniGoParser.T__3)
                    self.state = 352
                    self.expr(0)
                    self.state = 357
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass
            else:
                raise NoViableAltException(self)

            self.state = 360
            self.match(MiniGoParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BlockContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LBRACE(self):
            return self.getToken(MiniGoParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(MiniGoParser.RBRACE, 0)

        def stmt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.StmtContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.StmtContext,i)


        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_block




    def block(self):

        localctx = MiniGoParser.BlockContext(self, self._ctx, self.state)
        self.enterRule(localctx, 66, self.RULE_block)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 362
            self.match(MiniGoParser.LBRACE)
            self.state = 366
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 567542822) != 0):
                self.state = 363
                self.stmt()
                self.state = 368
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 369
            self.match(MiniGoParser.RBRACE)
            self.state = 371
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==60:
                self.state = 370
                self.match(MiniGoParser.SEMI)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Blank_idContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return MiniGoParser.RULE_blank_id




    def blank_id(self):

        localctx = MiniGoParser.Blank_idContext(self, self._ctx, self.state)
        self.enterRule(localctx, 68, self.RULE_blank_id)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 373
            self.match(MiniGoParser.T__16)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def decl(self):
            return self.getTypedRuleContext(MiniGoParser.DeclContext,0)


        def assignstmt(self):
            return self.getTypedRuleContext(MiniGoParser.AssignstmtContext,0)


        def ifstmt(self):
            return self.getTypedRuleContext(MiniGoParser.IfstmtContext,0)


        def forstmt(self):
            return self.getTypedRuleContext(MiniGoParser.ForstmtContext,0)


        def breakstmt(self):
            return self.getTypedRuleContext(MiniGoParser.BreakstmtContext,0)


        def continuestmt(self):
            return self.getTypedRuleContext(MiniGoParser.ContinuestmtContext,0)


        def returnstmt(self):
            return self.getTypedRuleContext(MiniGoParser.ReturnstmtContext,0)


        def callstmt(self):
            return self.getTypedRuleContext(MiniGoParser.CallstmtContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_stmt




    def stmt(self):

        localctx = MiniGoParser.StmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 70, self.RULE_stmt)
        try:
            self.state = 383
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,32,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 375
                self.decl()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 376
                self.assignstmt()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 377
                self.ifstmt()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 378
                self.forstmt()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 379
                self.breakstmt()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 380
                self.continuestmt()
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 381
                self.returnstmt()
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 382
                self.callstmt()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AssignstmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def lval(self):
            return self.getTypedRuleContext(MiniGoParser.LvalContext,0)


        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def ASS_OP(self):
            return self.getToken(MiniGoParser.ASS_OP, 0)

        def ADD_ASS_OP(self):
            return self.getToken(MiniGoParser.ADD_ASS_OP, 0)

        def SUB_ASS_OP(self):
            return self.getToken(MiniGoParser.SUB_ASS_OP, 0)

        def MUL_ASS_OP(self):
            return self.getToken(MiniGoParser.MUL_ASS_OP, 0)

        def DIV_ASS_OP(self):
            return self.getToken(MiniGoParser.DIV_ASS_OP, 0)

        def MOD_ASS_OP(self):
            return self.getToken(MiniGoParser.MOD_ASS_OP, 0)

        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_assignstmt




    def assignstmt(self):

        localctx = MiniGoParser.AssignstmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 72, self.RULE_assignstmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 385
            self.lval()
            self.state = 386
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 1108307720798208) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 387
            self.expr(0)
            self.state = 389
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,33,self._ctx)
            if la_ == 1:
                self.state = 388
                self.match(MiniGoParser.SEMI)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LvalContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def arrayCell(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayCellContext,0)


        def fieldAccess(self):
            return self.getTypedRuleContext(MiniGoParser.FieldAccessContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_lval




    def lval(self):

        localctx = MiniGoParser.LvalContext(self, self._ctx, self.state)
        self.enterRule(localctx, 74, self.RULE_lval)
        try:
            self.state = 394
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,34,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 391
                self.match(MiniGoParser.ID)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 392
                self.arrayCell()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 393
                self.fieldAccess()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IfstmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def block(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.BlockContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.BlockContext,i)


        def ifstmt(self):
            return self.getTypedRuleContext(MiniGoParser.IfstmtContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_ifstmt




    def ifstmt(self):

        localctx = MiniGoParser.IfstmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 76, self.RULE_ifstmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 396
            self.match(MiniGoParser.T__17)
            self.state = 397
            self.expr(0)
            self.state = 398
            self.block()
            self.state = 404
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==19:
                self.state = 399
                self.match(MiniGoParser.T__18)
                self.state = 402
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [18]:
                    self.state = 400
                    self.ifstmt()
                    pass
                elif token in [58]:
                    self.state = 401
                    self.block()
                    pass
                else:
                    raise NoViableAltException(self)



        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ForstmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def block(self):
            return self.getTypedRuleContext(MiniGoParser.BlockContext,0)


        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def assignstmt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.AssignstmtContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.AssignstmtContext,i)


        def SEMI(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.SEMI)
            else:
                return self.getToken(MiniGoParser.SEMI, i)

        def ASS_OP(self):
            return self.getToken(MiniGoParser.ASS_OP, 0)

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

        def blank_id(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.Blank_idContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.Blank_idContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_forstmt




    def forstmt(self):

        localctx = MiniGoParser.ForstmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 78, self.RULE_forstmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 406
            self.match(MiniGoParser.T__19)
            self.state = 426
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,39,self._ctx)
            if la_ == 1:
                self.state = 407
                self.assignstmt()
                self.state = 408
                self.match(MiniGoParser.SEMI)
                self.state = 409
                self.expr(0)
                self.state = 410
                self.match(MiniGoParser.SEMI)
                self.state = 411
                self.assignstmt()
                pass

            elif la_ == 2:
                self.state = 413
                self.expr(0)
                pass

            elif la_ == 3:
                self.state = 416
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [29]:
                    self.state = 414
                    self.match(MiniGoParser.ID)
                    pass
                elif token in [17]:
                    self.state = 415
                    self.blank_id()
                    pass
                else:
                    raise NoViableAltException(self)

                self.state = 418
                self.match(MiniGoParser.T__3)
                self.state = 421
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [29]:
                    self.state = 419
                    self.match(MiniGoParser.ID)
                    pass
                elif token in [17]:
                    self.state = 420
                    self.blank_id()
                    pass
                else:
                    raise NoViableAltException(self)

                self.state = 423
                self.match(MiniGoParser.ASS_OP)
                self.state = 424
                self.match(MiniGoParser.T__20)
                self.state = 425
                self.match(MiniGoParser.ID)
                pass


            self.state = 428
            self.block()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BreakstmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def BREAK(self):
            return self.getToken(MiniGoParser.BREAK, 0)

        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_breakstmt




    def breakstmt(self):

        localctx = MiniGoParser.BreakstmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 80, self.RULE_breakstmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 430
            self.match(MiniGoParser.BREAK)
            self.state = 432
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==60:
                self.state = 431
                self.match(MiniGoParser.SEMI)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ContinuestmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CONTINUE(self):
            return self.getToken(MiniGoParser.CONTINUE, 0)

        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_continuestmt




    def continuestmt(self):

        localctx = MiniGoParser.ContinuestmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 82, self.RULE_continuestmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 434
            self.match(MiniGoParser.CONTINUE)
            self.state = 436
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==60:
                self.state = 435
                self.match(MiniGoParser.SEMI)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ReturnstmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def RETURN(self):
            return self.getToken(MiniGoParser.RETURN, 0)

        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_returnstmt




    def returnstmt(self):

        localctx = MiniGoParser.ReturnstmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 84, self.RULE_returnstmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 438
            self.match(MiniGoParser.RETURN)
            self.state = 440
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,42,self._ctx)
            if la_ == 1:
                self.state = 439
                self.expr(0)


            self.state = 443
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==60:
                self.state = 442
                self.match(MiniGoParser.SEMI)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CallstmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

        def ACCESS_OP(self):
            return self.getToken(MiniGoParser.ACCESS_OP, 0)

        def arglist(self):
            return self.getTypedRuleContext(MiniGoParser.ArglistContext,0)


        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def NEWLINE(self):
            return self.getToken(MiniGoParser.NEWLINE, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_callstmt




    def callstmt(self):

        localctx = MiniGoParser.CallstmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 86, self.RULE_callstmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 445
            self.match(MiniGoParser.ID)
            self.state = 448
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==51:
                self.state = 446
                self.match(MiniGoParser.ACCESS_OP)
                self.state = 447
                self.match(MiniGoParser.ID)


            self.state = 450
            self.match(MiniGoParser.T__7)
            self.state = 452
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 63059193728368896) != 0):
                self.state = 451
                self.arglist()


            self.state = 454
            self.match(MiniGoParser.T__8)
            self.state = 456
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==60 or _la==64:
                self.state = 455
                _la = self._input.LA(1)
                if not(_la==60 or _la==64):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FieldAccessContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

        def ACCESS_OP(self):
            return self.getToken(MiniGoParser.ACCESS_OP, 0)

        def arrayAccess(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayAccessContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_fieldAccess




    def fieldAccess(self):

        localctx = MiniGoParser.FieldAccessContext(self, self._ctx, self.state)
        self.enterRule(localctx, 88, self.RULE_fieldAccess)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 458
            self.match(MiniGoParser.ID)
            self.state = 460
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==15:
                self.state = 459
                self.arrayAccess()


            self.state = 462
            self.match(MiniGoParser.ACCESS_OP)
            self.state = 463
            self.match(MiniGoParser.ID)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TermContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INTLIT(self):
            return self.getToken(MiniGoParser.INTLIT, 0)

        def SUB_OP(self):
            return self.getToken(MiniGoParser.SUB_OP, 0)

        def FLOATLIT(self):
            return self.getToken(MiniGoParser.FLOATLIT, 0)

        def BOOLLIT(self):
            return self.getToken(MiniGoParser.BOOLLIT, 0)

        def STRINGLIT(self):
            return self.getToken(MiniGoParser.STRINGLIT, 0)

        def NIL(self):
            return self.getToken(MiniGoParser.NIL, 0)

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_term




    def term(self):

        localctx = MiniGoParser.TermContext(self, self._ctx, self.state)
        self.enterRule(localctx, 90, self.RULE_term)
        self._la = 0 # Token type
        try:
            self.state = 477
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,50,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 466
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==31:
                    self.state = 465
                    self.match(MiniGoParser.SUB_OP)


                self.state = 468
                self.match(MiniGoParser.INTLIT)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 470
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==31:
                    self.state = 469
                    self.match(MiniGoParser.SUB_OP)


                self.state = 472
                self.match(MiniGoParser.FLOATLIT)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 473
                self.match(MiniGoParser.BOOLLIT)
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 474
                self.match(MiniGoParser.STRINGLIT)
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 475
                self.match(MiniGoParser.NIL)
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 476
                self.match(MiniGoParser.ID)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NOT_OP(self):
            return self.getToken(MiniGoParser.NOT_OP, 0)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ExprContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ExprContext,i)


        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

        def arglist(self):
            return self.getTypedRuleContext(MiniGoParser.ArglistContext,0)


        def arrayCell(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayCellContext,0)


        def ACCESS_OP(self):
            return self.getToken(MiniGoParser.ACCESS_OP, 0)

        def arrayAccess(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayAccessContext,0)


        def term(self):
            return self.getTypedRuleContext(MiniGoParser.TermContext,0)


        def fieldAccess(self):
            return self.getTypedRuleContext(MiniGoParser.FieldAccessContext,0)


        def arrayLiteral(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayLiteralContext,0)


        def structLiteral(self):
            return self.getTypedRuleContext(MiniGoParser.StructLiteralContext,0)


        def MUL_OP(self):
            return self.getToken(MiniGoParser.MUL_OP, 0)

        def DIV_OP(self):
            return self.getToken(MiniGoParser.DIV_OP, 0)

        def MOD_OP(self):
            return self.getToken(MiniGoParser.MOD_OP, 0)

        def ADD_OP(self):
            return self.getToken(MiniGoParser.ADD_OP, 0)

        def SUB_OP(self):
            return self.getToken(MiniGoParser.SUB_OP, 0)

        def EQ_OP(self):
            return self.getToken(MiniGoParser.EQ_OP, 0)

        def NEQ_OP(self):
            return self.getToken(MiniGoParser.NEQ_OP, 0)

        def LT_OP(self):
            return self.getToken(MiniGoParser.LT_OP, 0)

        def LTEQ_OP(self):
            return self.getToken(MiniGoParser.LTEQ_OP, 0)

        def GT_OP(self):
            return self.getToken(MiniGoParser.GT_OP, 0)

        def GTEQ_OP(self):
            return self.getToken(MiniGoParser.GTEQ_OP, 0)

        def AND_OP(self):
            return self.getToken(MiniGoParser.AND_OP, 0)

        def OR_OP(self):
            return self.getToken(MiniGoParser.OR_OP, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_expr



    def expr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = MiniGoParser.ExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 92
        self.enterRecursionRule(localctx, 92, self.RULE_expr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 510
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,55,self._ctx)
            if la_ == 1:
                self.state = 480
                self.match(MiniGoParser.NOT_OP)
                self.state = 481
                self.expr(9)
                pass

            elif la_ == 2:
                self.state = 482
                self.match(MiniGoParser.T__7)
                self.state = 483
                self.expr(0)
                self.state = 484
                self.match(MiniGoParser.T__8)
                pass

            elif la_ == 3:
                self.state = 486
                self.match(MiniGoParser.ID)
                self.state = 487
                self.match(MiniGoParser.T__7)
                self.state = 489
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 63059193728368896) != 0):
                    self.state = 488
                    self.arglist()


                self.state = 491
                self.match(MiniGoParser.T__8)
                pass

            elif la_ == 4:
                self.state = 492
                self.arrayCell()
                pass

            elif la_ == 5:
                self.state = 493
                self.match(MiniGoParser.ID)
                self.state = 495
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==15:
                    self.state = 494
                    self.arrayAccess()


                self.state = 497
                self.match(MiniGoParser.ACCESS_OP)
                self.state = 498
                self.match(MiniGoParser.ID)
                self.state = 504
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,54,self._ctx)
                if la_ == 1:
                    self.state = 499
                    self.match(MiniGoParser.T__7)
                    self.state = 501
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if (((_la) & ~0x3f) == 0 and ((1 << _la) & 63059193728368896) != 0):
                        self.state = 500
                        self.arglist()


                    self.state = 503
                    self.match(MiniGoParser.T__8)


                pass

            elif la_ == 6:
                self.state = 506
                self.term()
                pass

            elif la_ == 7:
                self.state = 507
                self.fieldAccess()
                pass

            elif la_ == 8:
                self.state = 508
                self.arrayLiteral()
                pass

            elif la_ == 9:
                self.state = 509
                self.structLiteral()
                pass


            self._ctx.stop = self._input.LT(-1)
            self.state = 526
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,57,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 524
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,56,self._ctx)
                    if la_ == 1:
                        localctx = MiniGoParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 512
                        if not self.precpred(self._ctx, 13):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 13)")
                        self.state = 513
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 30064771072) != 0)):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 514
                        self.expr(14)
                        pass

                    elif la_ == 2:
                        localctx = MiniGoParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 515
                        if not self.precpred(self._ctx, 12):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 12)")
                        self.state = 516
                        _la = self._input.LA(1)
                        if not(_la==30 or _la==31):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 517
                        self.expr(13)
                        pass

                    elif la_ == 3:
                        localctx = MiniGoParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 518
                        if not self.precpred(self._ctx, 11):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 11)")
                        self.state = 519
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 2164663517184) != 0)):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 520
                        self.expr(12)
                        pass

                    elif la_ == 4:
                        localctx = MiniGoParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 521
                        if not self.precpred(self._ctx, 10):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 10)")
                        self.state = 522
                        _la = self._input.LA(1)
                        if not(_la==41 or _la==42):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 523
                        self.expr(11)
                        pass

             
                self.state = 528
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,57,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class ArglistContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ExprContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ExprContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_arglist




    def arglist(self):

        localctx = MiniGoParser.ArglistContext(self, self._ctx, self.state)
        self.enterRule(localctx, 94, self.RULE_arglist)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 529
            self.expr(0)
            self.state = 534
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==4:
                self.state = 530
                self.match(MiniGoParser.T__3)
                self.state = 531
                self.expr(0)
                self.state = 536
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[46] = self.expr_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def expr_sempred(self, localctx:ExprContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 13)
         

            if predIndex == 1:
                return self.precpred(self._ctx, 12)
         

            if predIndex == 2:
                return self.precpred(self._ctx, 11)
         

            if predIndex == 3:
                return self.precpred(self._ctx, 10)
         




