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
        4,1,65,522,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,20,
        7,20,2,21,7,21,2,22,7,22,2,23,7,23,2,24,7,24,2,25,7,25,2,26,7,26,
        2,27,7,27,2,28,7,28,2,29,7,29,2,30,7,30,2,31,7,31,2,32,7,32,2,33,
        7,33,2,34,7,34,2,35,7,35,2,36,7,36,2,37,7,37,2,38,7,38,2,39,7,39,
        2,40,7,40,2,41,7,41,1,0,4,0,86,8,0,11,0,12,0,87,1,0,1,0,1,1,1,1,
        1,1,1,1,1,1,3,1,97,8,1,1,2,1,2,1,2,1,2,3,2,103,8,2,1,2,1,2,1,3,1,
        3,1,3,1,3,1,3,1,3,5,3,113,8,3,10,3,12,3,116,9,3,1,3,3,3,119,8,3,
        1,3,1,3,1,3,1,3,5,3,125,8,3,10,3,12,3,128,9,3,1,3,3,3,131,8,3,1,
        4,1,4,1,4,1,4,1,5,1,5,1,5,1,5,1,6,1,6,1,6,1,6,1,6,1,6,1,7,1,7,1,
        7,1,7,3,7,151,8,7,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,3,8,162,8,
        8,1,9,1,9,1,9,1,9,5,9,168,8,9,10,9,12,9,171,9,9,1,9,1,9,1,10,1,10,
        1,10,1,10,1,10,5,10,180,8,10,10,10,12,10,183,9,10,1,10,1,10,3,10,
        187,8,10,1,10,1,10,1,11,1,11,1,11,1,11,1,11,1,11,5,11,197,8,11,10,
        11,12,11,200,9,11,1,11,1,11,1,11,1,12,1,12,1,12,5,12,208,8,12,10,
        12,12,12,211,9,12,1,12,1,12,1,12,1,13,1,13,1,13,3,13,219,8,13,1,
        13,1,13,3,13,223,8,13,1,13,1,13,1,14,1,14,1,14,1,14,3,14,231,8,14,
        1,14,1,14,3,14,235,8,14,1,14,1,14,1,15,1,15,1,15,1,15,1,15,5,15,
        244,8,15,10,15,12,15,247,9,15,1,15,1,15,1,15,1,15,1,15,1,15,3,15,
        255,8,15,1,15,1,15,3,15,259,8,15,1,15,1,15,1,16,1,16,1,16,5,16,266,
        8,16,10,16,12,16,269,9,16,1,17,1,17,1,17,1,18,1,18,1,18,5,18,277,
        8,18,10,18,12,18,280,9,18,1,19,1,19,1,19,1,19,1,19,1,19,1,19,1,19,
        3,19,290,8,19,1,20,1,20,1,21,1,21,1,22,1,22,1,23,1,23,1,24,1,24,
        1,25,1,25,1,25,4,25,305,8,25,11,25,12,25,306,1,25,1,25,1,26,1,26,
        1,26,4,26,314,8,26,11,26,12,26,315,1,26,3,26,319,8,26,1,26,3,26,
        322,8,26,1,27,1,27,1,27,1,27,5,27,328,8,27,10,27,12,27,331,9,27,
        1,27,1,27,1,27,1,27,5,27,337,8,27,10,27,12,27,340,9,27,3,27,342,
        8,27,1,27,1,27,1,28,1,28,5,28,348,8,28,10,28,12,28,351,9,28,1,28,
        1,28,3,28,355,8,28,1,29,1,29,1,30,1,30,1,30,1,30,1,30,1,30,1,30,
        1,30,3,30,367,8,30,1,31,1,31,1,31,1,31,3,31,373,8,31,1,32,1,32,1,
        32,1,32,1,32,3,32,380,8,32,1,33,1,33,1,33,1,33,1,33,1,33,1,33,1,
        33,5,33,390,8,33,10,33,12,33,393,9,33,1,33,1,33,3,33,397,8,33,1,
        34,1,34,1,34,1,34,1,34,1,34,1,34,1,34,1,34,1,34,3,34,409,8,34,1,
        34,1,34,1,34,3,34,414,8,34,1,34,1,34,1,34,3,34,419,8,34,1,34,1,34,
        1,35,1,35,3,35,425,8,35,1,36,1,36,3,36,429,8,36,1,37,1,37,3,37,433,
        8,37,1,37,3,37,436,8,37,1,38,1,38,1,38,3,38,441,8,38,1,38,1,38,3,
        38,445,8,38,1,38,1,38,3,38,449,8,38,1,39,3,39,452,8,39,1,39,1,39,
        3,39,456,8,39,1,39,1,39,1,39,1,39,3,39,462,8,39,1,40,1,40,1,40,1,
        40,1,40,1,40,1,40,1,40,1,40,3,40,473,8,40,1,40,1,40,3,40,477,8,40,
        1,40,1,40,1,40,3,40,482,8,40,1,40,1,40,1,40,1,40,3,40,488,8,40,1,
        40,3,40,491,8,40,1,40,1,40,3,40,495,8,40,1,40,1,40,1,40,1,40,1,40,
        1,40,1,40,1,40,1,40,1,40,1,40,1,40,5,40,509,8,40,10,40,12,40,512,
        9,40,1,41,1,41,1,41,5,41,517,8,41,10,41,12,41,520,9,41,1,41,0,1,
        80,42,0,2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,34,36,38,40,
        42,44,46,48,50,52,54,56,58,60,62,64,66,68,70,72,74,76,78,80,82,0,
        7,2,0,60,60,64,64,2,0,29,29,53,53,1,0,44,49,1,0,32,34,1,0,30,31,
        1,0,35,40,1,0,41,43,572,0,85,1,0,0,0,2,96,1,0,0,0,4,98,1,0,0,0,6,
        106,1,0,0,0,8,132,1,0,0,0,10,136,1,0,0,0,12,140,1,0,0,0,14,146,1,
        0,0,0,16,152,1,0,0,0,18,163,1,0,0,0,20,174,1,0,0,0,22,190,1,0,0,
        0,24,204,1,0,0,0,26,215,1,0,0,0,28,226,1,0,0,0,30,238,1,0,0,0,32,
        262,1,0,0,0,34,270,1,0,0,0,36,273,1,0,0,0,38,289,1,0,0,0,40,291,
        1,0,0,0,42,293,1,0,0,0,44,295,1,0,0,0,46,297,1,0,0,0,48,299,1,0,
        0,0,50,304,1,0,0,0,52,313,1,0,0,0,54,323,1,0,0,0,56,345,1,0,0,0,
        58,356,1,0,0,0,60,366,1,0,0,0,62,368,1,0,0,0,64,379,1,0,0,0,66,381,
        1,0,0,0,68,398,1,0,0,0,70,422,1,0,0,0,72,426,1,0,0,0,74,430,1,0,
        0,0,76,437,1,0,0,0,78,461,1,0,0,0,80,494,1,0,0,0,82,513,1,0,0,0,
        84,86,3,2,1,0,85,84,1,0,0,0,86,87,1,0,0,0,87,85,1,0,0,0,87,88,1,
        0,0,0,88,89,1,0,0,0,89,90,5,0,0,1,90,1,1,0,0,0,91,97,3,4,2,0,92,
        97,3,12,6,0,93,97,3,14,7,0,94,97,3,28,14,0,95,97,3,30,15,0,96,91,
        1,0,0,0,96,92,1,0,0,0,96,93,1,0,0,0,96,94,1,0,0,0,96,95,1,0,0,0,
        97,3,1,0,0,0,98,102,5,1,0,0,99,103,3,6,3,0,100,103,3,8,4,0,101,103,
        3,10,5,0,102,99,1,0,0,0,102,100,1,0,0,0,102,101,1,0,0,0,103,104,
        1,0,0,0,104,105,7,0,0,0,105,5,1,0,0,0,106,130,3,36,18,0,107,118,
        3,38,19,0,108,114,5,50,0,0,109,110,3,80,40,0,110,111,5,2,0,0,111,
        113,1,0,0,0,112,109,1,0,0,0,113,116,1,0,0,0,114,112,1,0,0,0,114,
        115,1,0,0,0,115,117,1,0,0,0,116,114,1,0,0,0,117,119,3,80,40,0,118,
        108,1,0,0,0,118,119,1,0,0,0,119,131,1,0,0,0,120,126,5,50,0,0,121,
        122,3,80,40,0,122,123,5,2,0,0,123,125,1,0,0,0,124,121,1,0,0,0,125,
        128,1,0,0,0,126,124,1,0,0,0,126,127,1,0,0,0,127,129,1,0,0,0,128,
        126,1,0,0,0,129,131,3,80,40,0,130,107,1,0,0,0,130,120,1,0,0,0,131,
        7,1,0,0,0,132,133,3,36,18,0,133,134,5,50,0,0,134,135,3,52,26,0,135,
        9,1,0,0,0,136,137,3,36,18,0,137,138,5,50,0,0,138,139,3,20,10,0,139,
        11,1,0,0,0,140,141,5,3,0,0,141,142,5,29,0,0,142,143,5,50,0,0,143,
        144,3,80,40,0,144,145,7,0,0,0,145,13,1,0,0,0,146,147,5,4,0,0,147,
        150,5,29,0,0,148,151,3,22,11,0,149,151,3,24,12,0,150,148,1,0,0,0,
        150,149,1,0,0,0,151,15,1,0,0,0,152,153,5,29,0,0,153,161,5,5,0,0,
        154,162,5,53,0,0,155,162,5,54,0,0,156,162,5,55,0,0,157,162,5,27,
        0,0,158,162,5,25,0,0,159,162,3,52,26,0,160,162,3,18,9,0,161,154,
        1,0,0,0,161,155,1,0,0,0,161,156,1,0,0,0,161,157,1,0,0,0,161,158,
        1,0,0,0,161,159,1,0,0,0,161,160,1,0,0,0,162,17,1,0,0,0,163,164,5,
        58,0,0,164,169,3,80,40,0,165,166,5,2,0,0,166,168,3,80,40,0,167,165,
        1,0,0,0,168,171,1,0,0,0,169,167,1,0,0,0,169,170,1,0,0,0,170,172,
        1,0,0,0,171,169,1,0,0,0,172,173,5,59,0,0,173,19,1,0,0,0,174,175,
        5,29,0,0,175,186,5,58,0,0,176,177,3,16,8,0,177,178,5,2,0,0,178,180,
        1,0,0,0,179,176,1,0,0,0,180,183,1,0,0,0,181,179,1,0,0,0,181,182,
        1,0,0,0,182,184,1,0,0,0,183,181,1,0,0,0,184,187,3,16,8,0,185,187,
        1,0,0,0,186,181,1,0,0,0,186,185,1,0,0,0,187,188,1,0,0,0,188,189,
        5,59,0,0,189,21,1,0,0,0,190,191,5,6,0,0,191,198,5,58,0,0,192,193,
        5,29,0,0,193,194,3,38,19,0,194,195,7,0,0,0,195,197,1,0,0,0,196,192,
        1,0,0,0,197,200,1,0,0,0,198,196,1,0,0,0,198,199,1,0,0,0,199,201,
        1,0,0,0,200,198,1,0,0,0,201,202,5,59,0,0,202,203,7,0,0,0,203,23,
        1,0,0,0,204,205,5,7,0,0,205,209,5,58,0,0,206,208,3,26,13,0,207,206,
        1,0,0,0,208,211,1,0,0,0,209,207,1,0,0,0,209,210,1,0,0,0,210,212,
        1,0,0,0,211,209,1,0,0,0,212,213,5,59,0,0,213,214,7,0,0,0,214,25,
        1,0,0,0,215,216,5,29,0,0,216,218,5,8,0,0,217,219,3,32,16,0,218,217,
        1,0,0,0,218,219,1,0,0,0,219,220,1,0,0,0,220,222,5,9,0,0,221,223,
        3,38,19,0,222,221,1,0,0,0,222,223,1,0,0,0,223,224,1,0,0,0,224,225,
        7,0,0,0,225,27,1,0,0,0,226,227,5,10,0,0,227,228,5,29,0,0,228,230,
        5,8,0,0,229,231,3,32,16,0,230,229,1,0,0,0,230,231,1,0,0,0,231,232,
        1,0,0,0,232,234,5,9,0,0,233,235,3,38,19,0,234,233,1,0,0,0,234,235,
        1,0,0,0,235,236,1,0,0,0,236,237,3,56,28,0,237,29,1,0,0,0,238,239,
        5,10,0,0,239,245,5,8,0,0,240,241,5,29,0,0,241,242,5,29,0,0,242,244,
        5,2,0,0,243,240,1,0,0,0,244,247,1,0,0,0,245,243,1,0,0,0,245,246,
        1,0,0,0,246,248,1,0,0,0,247,245,1,0,0,0,248,249,5,29,0,0,249,250,
        5,29,0,0,250,251,5,9,0,0,251,252,5,29,0,0,252,254,5,8,0,0,253,255,
        3,32,16,0,254,253,1,0,0,0,254,255,1,0,0,0,255,256,1,0,0,0,256,258,
        5,9,0,0,257,259,3,38,19,0,258,257,1,0,0,0,258,259,1,0,0,0,259,260,
        1,0,0,0,260,261,3,56,28,0,261,31,1,0,0,0,262,267,3,34,17,0,263,264,
        5,2,0,0,264,266,3,34,17,0,265,263,1,0,0,0,266,269,1,0,0,0,267,265,
        1,0,0,0,267,268,1,0,0,0,268,33,1,0,0,0,269,267,1,0,0,0,270,271,3,
        36,18,0,271,272,3,38,19,0,272,35,1,0,0,0,273,278,5,29,0,0,274,275,
        5,2,0,0,275,277,5,29,0,0,276,274,1,0,0,0,277,280,1,0,0,0,278,276,
        1,0,0,0,278,279,1,0,0,0,279,37,1,0,0,0,280,278,1,0,0,0,281,290,3,
        40,20,0,282,290,3,42,21,0,283,290,3,44,22,0,284,290,3,46,23,0,285,
        290,3,48,24,0,286,290,5,29,0,0,287,290,3,50,25,0,288,290,3,20,10,
        0,289,281,1,0,0,0,289,282,1,0,0,0,289,283,1,0,0,0,289,284,1,0,0,
        0,289,285,1,0,0,0,289,286,1,0,0,0,289,287,1,0,0,0,289,288,1,0,0,
        0,290,39,1,0,0,0,291,292,5,11,0,0,292,41,1,0,0,0,293,294,5,12,0,
        0,294,43,1,0,0,0,295,296,5,26,0,0,296,45,1,0,0,0,297,298,5,13,0,
        0,298,47,1,0,0,0,299,300,5,14,0,0,300,49,1,0,0,0,301,302,5,15,0,
        0,302,303,7,1,0,0,303,305,5,16,0,0,304,301,1,0,0,0,305,306,1,0,0,
        0,306,304,1,0,0,0,306,307,1,0,0,0,307,308,1,0,0,0,308,309,3,38,19,
        0,309,51,1,0,0,0,310,311,5,15,0,0,311,312,7,1,0,0,312,314,5,16,0,
        0,313,310,1,0,0,0,314,315,1,0,0,0,315,313,1,0,0,0,315,316,1,0,0,
        0,316,318,1,0,0,0,317,319,3,38,19,0,318,317,1,0,0,0,318,319,1,0,
        0,0,319,321,1,0,0,0,320,322,3,54,27,0,321,320,1,0,0,0,321,322,1,
        0,0,0,322,53,1,0,0,0,323,341,5,58,0,0,324,325,3,54,27,0,325,326,
        5,2,0,0,326,328,1,0,0,0,327,324,1,0,0,0,328,331,1,0,0,0,329,327,
        1,0,0,0,329,330,1,0,0,0,330,332,1,0,0,0,331,329,1,0,0,0,332,342,
        3,54,27,0,333,338,3,80,40,0,334,335,5,2,0,0,335,337,3,80,40,0,336,
        334,1,0,0,0,337,340,1,0,0,0,338,336,1,0,0,0,338,339,1,0,0,0,339,
        342,1,0,0,0,340,338,1,0,0,0,341,329,1,0,0,0,341,333,1,0,0,0,342,
        343,1,0,0,0,343,344,5,59,0,0,344,55,1,0,0,0,345,349,5,58,0,0,346,
        348,3,60,30,0,347,346,1,0,0,0,348,351,1,0,0,0,349,347,1,0,0,0,349,
        350,1,0,0,0,350,352,1,0,0,0,351,349,1,0,0,0,352,354,5,59,0,0,353,
        355,5,60,0,0,354,353,1,0,0,0,354,355,1,0,0,0,355,57,1,0,0,0,356,
        357,5,17,0,0,357,59,1,0,0,0,358,367,3,2,1,0,359,367,3,62,31,0,360,
        367,3,66,33,0,361,367,3,68,34,0,362,367,3,70,35,0,363,367,3,72,36,
        0,364,367,3,74,37,0,365,367,3,76,38,0,366,358,1,0,0,0,366,359,1,
        0,0,0,366,360,1,0,0,0,366,361,1,0,0,0,366,362,1,0,0,0,366,363,1,
        0,0,0,366,364,1,0,0,0,366,365,1,0,0,0,367,61,1,0,0,0,368,369,3,64,
        32,0,369,370,7,2,0,0,370,372,3,80,40,0,371,373,5,60,0,0,372,371,
        1,0,0,0,372,373,1,0,0,0,373,63,1,0,0,0,374,380,5,29,0,0,375,380,
        3,80,40,0,376,377,5,29,0,0,377,378,5,51,0,0,378,380,5,29,0,0,379,
        374,1,0,0,0,379,375,1,0,0,0,379,376,1,0,0,0,380,65,1,0,0,0,381,382,
        5,18,0,0,382,383,3,80,40,0,383,391,3,56,28,0,384,385,5,19,0,0,385,
        386,5,18,0,0,386,387,3,80,40,0,387,388,3,56,28,0,388,390,1,0,0,0,
        389,384,1,0,0,0,390,393,1,0,0,0,391,389,1,0,0,0,391,392,1,0,0,0,
        392,396,1,0,0,0,393,391,1,0,0,0,394,395,5,19,0,0,395,397,3,56,28,
        0,396,394,1,0,0,0,396,397,1,0,0,0,397,67,1,0,0,0,398,418,5,20,0,
        0,399,400,3,62,31,0,400,401,5,60,0,0,401,402,3,80,40,0,402,403,5,
        60,0,0,403,404,3,62,31,0,404,419,1,0,0,0,405,419,3,80,40,0,406,409,
        5,29,0,0,407,409,3,58,29,0,408,406,1,0,0,0,408,407,1,0,0,0,409,410,
        1,0,0,0,410,413,5,2,0,0,411,414,5,29,0,0,412,414,3,58,29,0,413,411,
        1,0,0,0,413,412,1,0,0,0,414,415,1,0,0,0,415,416,5,44,0,0,416,417,
        5,21,0,0,417,419,5,29,0,0,418,399,1,0,0,0,418,405,1,0,0,0,418,408,
        1,0,0,0,419,420,1,0,0,0,420,421,3,56,28,0,421,69,1,0,0,0,422,424,
        5,23,0,0,423,425,5,60,0,0,424,423,1,0,0,0,424,425,1,0,0,0,425,71,
        1,0,0,0,426,428,5,24,0,0,427,429,5,60,0,0,428,427,1,0,0,0,428,429,
        1,0,0,0,429,73,1,0,0,0,430,432,5,22,0,0,431,433,3,80,40,0,432,431,
        1,0,0,0,432,433,1,0,0,0,433,435,1,0,0,0,434,436,5,60,0,0,435,434,
        1,0,0,0,435,436,1,0,0,0,436,75,1,0,0,0,437,440,5,29,0,0,438,439,
        5,51,0,0,439,441,5,29,0,0,440,438,1,0,0,0,440,441,1,0,0,0,441,442,
        1,0,0,0,442,444,5,8,0,0,443,445,3,82,41,0,444,443,1,0,0,0,444,445,
        1,0,0,0,445,446,1,0,0,0,446,448,5,9,0,0,447,449,7,0,0,0,448,447,
        1,0,0,0,448,449,1,0,0,0,449,77,1,0,0,0,450,452,5,31,0,0,451,450,
        1,0,0,0,451,452,1,0,0,0,452,453,1,0,0,0,453,462,5,53,0,0,454,456,
        5,31,0,0,455,454,1,0,0,0,455,456,1,0,0,0,456,457,1,0,0,0,457,462,
        5,54,0,0,458,462,5,27,0,0,459,462,5,55,0,0,460,462,5,25,0,0,461,
        451,1,0,0,0,461,455,1,0,0,0,461,458,1,0,0,0,461,459,1,0,0,0,461,
        460,1,0,0,0,462,79,1,0,0,0,463,464,6,40,-1,0,464,465,5,8,0,0,465,
        466,3,80,40,0,466,467,5,9,0,0,467,495,1,0,0,0,468,495,5,29,0,0,469,
        470,5,29,0,0,470,472,5,8,0,0,471,473,3,82,41,0,472,471,1,0,0,0,472,
        473,1,0,0,0,473,474,1,0,0,0,474,495,5,9,0,0,475,477,5,29,0,0,476,
        475,1,0,0,0,476,477,1,0,0,0,477,478,1,0,0,0,478,495,3,52,26,0,479,
        481,5,29,0,0,480,482,3,52,26,0,481,480,1,0,0,0,481,482,1,0,0,0,482,
        483,1,0,0,0,483,484,5,51,0,0,484,490,5,29,0,0,485,487,5,8,0,0,486,
        488,3,82,41,0,487,486,1,0,0,0,487,488,1,0,0,0,488,489,1,0,0,0,489,
        491,5,9,0,0,490,485,1,0,0,0,490,491,1,0,0,0,491,495,1,0,0,0,492,
        495,3,78,39,0,493,495,3,20,10,0,494,463,1,0,0,0,494,468,1,0,0,0,
        494,469,1,0,0,0,494,476,1,0,0,0,494,479,1,0,0,0,494,492,1,0,0,0,
        494,493,1,0,0,0,495,510,1,0,0,0,496,497,10,11,0,0,497,498,7,3,0,
        0,498,509,3,80,40,12,499,500,10,10,0,0,500,501,7,4,0,0,501,509,3,
        80,40,11,502,503,10,9,0,0,503,504,7,5,0,0,504,509,3,80,40,10,505,
        506,10,8,0,0,506,507,7,6,0,0,507,509,3,80,40,9,508,496,1,0,0,0,508,
        499,1,0,0,0,508,502,1,0,0,0,508,505,1,0,0,0,509,512,1,0,0,0,510,
        508,1,0,0,0,510,511,1,0,0,0,511,81,1,0,0,0,512,510,1,0,0,0,513,518,
        3,80,40,0,514,515,5,2,0,0,515,517,3,80,40,0,516,514,1,0,0,0,517,
        520,1,0,0,0,518,516,1,0,0,0,518,519,1,0,0,0,519,83,1,0,0,0,520,518,
        1,0,0,0,60,87,96,102,114,118,126,130,150,161,169,181,186,198,209,
        218,222,230,234,245,254,258,267,278,289,306,315,318,321,329,338,
        341,349,354,366,372,379,391,396,408,413,418,424,428,432,435,440,
        444,448,451,455,461,472,476,481,487,490,494,508,510,518
    ]

class MiniGoParser ( Parser ):

    grammarFileName = "MiniGo.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'var'", "','", "'const'", "'type'", "':'", 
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
                      "ASSETS_OP", "OPERATOR", "INTLIT", "FLOATLIT", "STRINGLIT", 
                      "UNCLOSE_STRING", "ILLEGAL_ESCAPE", "LBRACE", "RBRACE", 
                      "SEMI", "SEPARATOR", "WS", "COMMENT", "NEWLINE", "ERROR_CHAR" ]

    RULE_program = 0
    RULE_decl = 1
    RULE_vardecl = 2
    RULE_vardecl_nor = 3
    RULE_vardecl_array = 4
    RULE_vardecl_obj = 5
    RULE_constdecl = 6
    RULE_typedef = 7
    RULE_funcVar = 8
    RULE_arrayVar = 9
    RULE_structtype = 10
    RULE_structdecl = 11
    RULE_interfacedecl = 12
    RULE_prototype = 13
    RULE_funcdecl = 14
    RULE_methoddecl = 15
    RULE_paramlist = 16
    RULE_paramdecl = 17
    RULE_ids = 18
    RULE_datatype = 19
    RULE_inttype = 20
    RULE_floattype = 21
    RULE_booltype = 22
    RULE_stringtype = 23
    RULE_voidtype = 24
    RULE_arraytype = 25
    RULE_arraylit = 26
    RULE_multidimarray = 27
    RULE_block = 28
    RULE_blank_id = 29
    RULE_stmt = 30
    RULE_assignstmt = 31
    RULE_lval = 32
    RULE_ifstmt = 33
    RULE_forstmt = 34
    RULE_breakstmt = 35
    RULE_continuestmt = 36
    RULE_returnstmt = 37
    RULE_callstmt = 38
    RULE_term = 39
    RULE_expr = 40
    RULE_arglist = 41

    ruleNames =  [ "program", "decl", "vardecl", "vardecl_nor", "vardecl_array", 
                   "vardecl_obj", "constdecl", "typedef", "funcVar", "arrayVar", 
                   "structtype", "structdecl", "interfacedecl", "prototype", 
                   "funcdecl", "methoddecl", "paramlist", "paramdecl", "ids", 
                   "datatype", "inttype", "floattype", "booltype", "stringtype", 
                   "voidtype", "arraytype", "arraylit", "multidimarray", 
                   "block", "blank_id", "stmt", "assignstmt", "lval", "ifstmt", 
                   "forstmt", "breakstmt", "continuestmt", "returnstmt", 
                   "callstmt", "term", "expr", "arglist" ]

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
    ASSETS_OP=51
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
            self.state = 85 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 84
                self.decl()
                self.state = 87 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & 1050) != 0)):
                    break

            self.state = 89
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


        def typedef(self):
            return self.getTypedRuleContext(MiniGoParser.TypedefContext,0)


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
            self.state = 96
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,1,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 91
                self.vardecl()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 92
                self.constdecl()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 93
                self.typedef()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 94
                self.funcdecl()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 95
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
            self.state = 98
            self.match(MiniGoParser.T__0)
            self.state = 102
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,2,self._ctx)
            if la_ == 1:
                self.state = 99
                self.vardecl_nor()
                pass

            elif la_ == 2:
                self.state = 100
                self.vardecl_array()
                pass

            elif la_ == 3:
                self.state = 101
                self.vardecl_obj()
                pass


            self.state = 104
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

        def ids(self):
            return self.getTypedRuleContext(MiniGoParser.IdsContext,0)


        def datatype(self):
            return self.getTypedRuleContext(MiniGoParser.DatatypeContext,0)


        def INIT_OP(self):
            return self.getToken(MiniGoParser.INIT_OP, 0)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ExprContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ExprContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_vardecl_nor




    def vardecl_nor(self):

        localctx = MiniGoParser.Vardecl_norContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_vardecl_nor)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 106
            self.ids()
            self.state = 130
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [11, 12, 13, 14, 15, 26, 29]:
                self.state = 107
                self.datatype()
                self.state = 118
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==50:
                    self.state = 108
                    self.match(MiniGoParser.INIT_OP)
                    self.state = 114
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,3,self._ctx)
                    while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                        if _alt==1:
                            self.state = 109
                            self.expr(0)
                            self.state = 110
                            self.match(MiniGoParser.T__1) 
                        self.state = 116
                        self._errHandler.sync(self)
                        _alt = self._interp.adaptivePredict(self._input,3,self._ctx)

                    self.state = 117
                    self.expr(0)


                pass
            elif token in [50]:
                self.state = 120
                self.match(MiniGoParser.INIT_OP)
                self.state = 126
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,5,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 121
                        self.expr(0)
                        self.state = 122
                        self.match(MiniGoParser.T__1) 
                    self.state = 128
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,5,self._ctx)

                self.state = 129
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

        def ids(self):
            return self.getTypedRuleContext(MiniGoParser.IdsContext,0)


        def INIT_OP(self):
            return self.getToken(MiniGoParser.INIT_OP, 0)

        def arraylit(self):
            return self.getTypedRuleContext(MiniGoParser.ArraylitContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_vardecl_array




    def vardecl_array(self):

        localctx = MiniGoParser.Vardecl_arrayContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_vardecl_array)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 132
            self.ids()
            self.state = 133
            self.match(MiniGoParser.INIT_OP)
            self.state = 134
            self.arraylit()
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

        def ids(self):
            return self.getTypedRuleContext(MiniGoParser.IdsContext,0)


        def INIT_OP(self):
            return self.getToken(MiniGoParser.INIT_OP, 0)

        def structtype(self):
            return self.getTypedRuleContext(MiniGoParser.StructtypeContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_vardecl_obj




    def vardecl_obj(self):

        localctx = MiniGoParser.Vardecl_objContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_vardecl_obj)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 136
            self.ids()
            self.state = 137
            self.match(MiniGoParser.INIT_OP)
            self.state = 138
            self.structtype()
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

        def getRuleIndex(self):
            return MiniGoParser.RULE_constdecl




    def constdecl(self):

        localctx = MiniGoParser.ConstdeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_constdecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 140
            self.match(MiniGoParser.T__2)
            self.state = 141
            self.match(MiniGoParser.ID)
            self.state = 142
            self.match(MiniGoParser.INIT_OP)
            self.state = 143
            self.expr(0)
            self.state = 144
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


    class TypedefContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def structdecl(self):
            return self.getTypedRuleContext(MiniGoParser.StructdeclContext,0)


        def interfacedecl(self):
            return self.getTypedRuleContext(MiniGoParser.InterfacedeclContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_typedef




    def typedef(self):

        localctx = MiniGoParser.TypedefContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_typedef)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 146
            self.match(MiniGoParser.T__3)
            self.state = 147
            self.match(MiniGoParser.ID)
            self.state = 150
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [6]:
                self.state = 148
                self.structdecl()
                pass
            elif token in [7]:
                self.state = 149
                self.interfacedecl()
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

        def arraylit(self):
            return self.getTypedRuleContext(MiniGoParser.ArraylitContext,0)


        def arrayVar(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayVarContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_funcVar




    def funcVar(self):

        localctx = MiniGoParser.FuncVarContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_funcVar)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 152
            self.match(MiniGoParser.ID)
            self.state = 153
            self.match(MiniGoParser.T__4)
            self.state = 161
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [53]:
                self.state = 154
                self.match(MiniGoParser.INTLIT)
                pass
            elif token in [54]:
                self.state = 155
                self.match(MiniGoParser.FLOATLIT)
                pass
            elif token in [55]:
                self.state = 156
                self.match(MiniGoParser.STRINGLIT)
                pass
            elif token in [27]:
                self.state = 157
                self.match(MiniGoParser.BOOLLIT)
                pass
            elif token in [25]:
                self.state = 158
                self.match(MiniGoParser.NIL)
                pass
            elif token in [15]:
                self.state = 159
                self.arraylit()
                pass
            elif token in [58]:
                self.state = 160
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
        self.enterRule(localctx, 18, self.RULE_arrayVar)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 163
            self.match(MiniGoParser.LBRACE)
            self.state = 164
            self.expr(0)
            self.state = 169
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==2:
                self.state = 165
                self.match(MiniGoParser.T__1)
                self.state = 166
                self.expr(0)
                self.state = 171
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 172
            self.match(MiniGoParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StructtypeContext(ParserRuleContext):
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
            return MiniGoParser.RULE_structtype




    def structtype(self):

        localctx = MiniGoParser.StructtypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_structtype)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 174
            self.match(MiniGoParser.ID)
            self.state = 175
            self.match(MiniGoParser.LBRACE)
            self.state = 186
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [29]:
                self.state = 181
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,10,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 176
                        self.funcVar()
                        self.state = 177
                        self.match(MiniGoParser.T__1) 
                    self.state = 183
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,10,self._ctx)

                self.state = 184
                self.funcVar()
                pass
            elif token in [59]:
                pass
            else:
                raise NoViableAltException(self)

            self.state = 188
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

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

        def datatype(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.DatatypeContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.DatatypeContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_structdecl




    def structdecl(self):

        localctx = MiniGoParser.StructdeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_structdecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 190
            self.match(MiniGoParser.T__5)
            self.state = 191
            self.match(MiniGoParser.LBRACE)
            self.state = 198
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==29:
                self.state = 192
                self.match(MiniGoParser.ID)
                self.state = 193
                self.datatype()
                self.state = 194
                _la = self._input.LA(1)
                if not(_la==60 or _la==64):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 200
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 201
            self.match(MiniGoParser.RBRACE)
            self.state = 202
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


    class InterfacedeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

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
            return MiniGoParser.RULE_interfacedecl




    def interfacedecl(self):

        localctx = MiniGoParser.InterfacedeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_interfacedecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 204
            self.match(MiniGoParser.T__6)
            self.state = 205
            self.match(MiniGoParser.LBRACE)
            self.state = 209
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==29:
                self.state = 206
                self.prototype()
                self.state = 211
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 212
            self.match(MiniGoParser.RBRACE)
            self.state = 213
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
        self.enterRule(localctx, 26, self.RULE_prototype)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 215
            self.match(MiniGoParser.ID)
            self.state = 216
            self.match(MiniGoParser.T__7)
            self.state = 218
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==29:
                self.state = 217
                self.paramlist()


            self.state = 220
            self.match(MiniGoParser.T__8)
            self.state = 222
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 604043264) != 0):
                self.state = 221
                self.datatype()


            self.state = 224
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


    class FuncdeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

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
        self.enterRule(localctx, 28, self.RULE_funcdecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 226
            self.match(MiniGoParser.T__9)
            self.state = 227
            self.match(MiniGoParser.ID)
            self.state = 228
            self.match(MiniGoParser.T__7)
            self.state = 230
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==29:
                self.state = 229
                self.paramlist()


            self.state = 232
            self.match(MiniGoParser.T__8)
            self.state = 234
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 604043264) != 0):
                self.state = 233
                self.datatype()


            self.state = 236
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

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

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
        self.enterRule(localctx, 30, self.RULE_methoddecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 238
            self.match(MiniGoParser.T__9)
            self.state = 239
            self.match(MiniGoParser.T__7)
            self.state = 245
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,18,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 240
                    self.match(MiniGoParser.ID)
                    self.state = 241
                    self.match(MiniGoParser.ID)
                    self.state = 242
                    self.match(MiniGoParser.T__1) 
                self.state = 247
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,18,self._ctx)

            self.state = 248
            self.match(MiniGoParser.ID)
            self.state = 249
            self.match(MiniGoParser.ID)
            self.state = 250
            self.match(MiniGoParser.T__8)
            self.state = 251
            self.match(MiniGoParser.ID)
            self.state = 252
            self.match(MiniGoParser.T__7)
            self.state = 254
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==29:
                self.state = 253
                self.paramlist()


            self.state = 256
            self.match(MiniGoParser.T__8)
            self.state = 258
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 604043264) != 0):
                self.state = 257
                self.datatype()


            self.state = 260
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
        self.enterRule(localctx, 32, self.RULE_paramlist)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 262
            self.paramdecl()
            self.state = 267
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==2:
                self.state = 263
                self.match(MiniGoParser.T__1)
                self.state = 264
                self.paramdecl()
                self.state = 269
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
        self.enterRule(localctx, 34, self.RULE_paramdecl)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 270
            self.ids()
            self.state = 271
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
        self.enterRule(localctx, 36, self.RULE_ids)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 273
            self.match(MiniGoParser.ID)
            self.state = 278
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==2:
                self.state = 274
                self.match(MiniGoParser.T__1)
                self.state = 275
                self.match(MiniGoParser.ID)
                self.state = 280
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

        def inttype(self):
            return self.getTypedRuleContext(MiniGoParser.InttypeContext,0)


        def floattype(self):
            return self.getTypedRuleContext(MiniGoParser.FloattypeContext,0)


        def booltype(self):
            return self.getTypedRuleContext(MiniGoParser.BooltypeContext,0)


        def stringtype(self):
            return self.getTypedRuleContext(MiniGoParser.StringtypeContext,0)


        def voidtype(self):
            return self.getTypedRuleContext(MiniGoParser.VoidtypeContext,0)


        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def arraytype(self):
            return self.getTypedRuleContext(MiniGoParser.ArraytypeContext,0)


        def structtype(self):
            return self.getTypedRuleContext(MiniGoParser.StructtypeContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_datatype




    def datatype(self):

        localctx = MiniGoParser.DatatypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_datatype)
        try:
            self.state = 289
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,23,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 281
                self.inttype()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 282
                self.floattype()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 283
                self.booltype()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 284
                self.stringtype()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 285
                self.voidtype()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 286
                self.match(MiniGoParser.ID)
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 287
                self.arraytype()
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 288
                self.structtype()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InttypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return MiniGoParser.RULE_inttype




    def inttype(self):

        localctx = MiniGoParser.InttypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 40, self.RULE_inttype)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 291
            self.match(MiniGoParser.T__10)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FloattypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return MiniGoParser.RULE_floattype




    def floattype(self):

        localctx = MiniGoParser.FloattypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 42, self.RULE_floattype)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 293
            self.match(MiniGoParser.T__11)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BooltypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def BOOLEAN(self):
            return self.getToken(MiniGoParser.BOOLEAN, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_booltype




    def booltype(self):

        localctx = MiniGoParser.BooltypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 44, self.RULE_booltype)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 295
            self.match(MiniGoParser.BOOLEAN)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StringtypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return MiniGoParser.RULE_stringtype




    def stringtype(self):

        localctx = MiniGoParser.StringtypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 46, self.RULE_stringtype)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 297
            self.match(MiniGoParser.T__12)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class VoidtypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return MiniGoParser.RULE_voidtype




    def voidtype(self):

        localctx = MiniGoParser.VoidtypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 48, self.RULE_voidtype)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 299
            self.match(MiniGoParser.T__13)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArraytypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def datatype(self):
            return self.getTypedRuleContext(MiniGoParser.DatatypeContext,0)


        def INTLIT(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.INTLIT)
            else:
                return self.getToken(MiniGoParser.INTLIT, i)

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

        def getRuleIndex(self):
            return MiniGoParser.RULE_arraytype




    def arraytype(self):

        localctx = MiniGoParser.ArraytypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 50, self.RULE_arraytype)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 304 
            self._errHandler.sync(self)
            _alt = 1
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt == 1:
                    self.state = 301
                    self.match(MiniGoParser.T__14)
                    self.state = 302
                    _la = self._input.LA(1)
                    if not(_la==29 or _la==53):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 303
                    self.match(MiniGoParser.T__15)

                else:
                    raise NoViableAltException(self)
                self.state = 306 
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,24,self._ctx)

            self.state = 308
            self.datatype()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArraylitContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def datatype(self):
            return self.getTypedRuleContext(MiniGoParser.DatatypeContext,0)


        def multidimarray(self):
            return self.getTypedRuleContext(MiniGoParser.MultidimarrayContext,0)


        def INTLIT(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.INTLIT)
            else:
                return self.getToken(MiniGoParser.INTLIT, i)

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

        def getRuleIndex(self):
            return MiniGoParser.RULE_arraylit




    def arraylit(self):

        localctx = MiniGoParser.ArraylitContext(self, self._ctx, self.state)
        self.enterRule(localctx, 52, self.RULE_arraylit)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 313 
            self._errHandler.sync(self)
            _alt = 1
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt == 1:
                    self.state = 310
                    self.match(MiniGoParser.T__14)
                    self.state = 311
                    _la = self._input.LA(1)
                    if not(_la==29 or _la==53):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 312
                    self.match(MiniGoParser.T__15)

                else:
                    raise NoViableAltException(self)
                self.state = 315 
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,25,self._ctx)

            self.state = 318
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,26,self._ctx)
            if la_ == 1:
                self.state = 317
                self.datatype()


            self.state = 321
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,27,self._ctx)
            if la_ == 1:
                self.state = 320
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
        self.enterRule(localctx, 54, self.RULE_multidimarray)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 323
            self.match(MiniGoParser.LBRACE)
            self.state = 341
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [58]:
                self.state = 329
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,28,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 324
                        self.multidimarray()
                        self.state = 325
                        self.match(MiniGoParser.T__1) 
                    self.state = 331
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,28,self._ctx)

                self.state = 332
                self.multidimarray()
                pass
            elif token in [8, 15, 25, 27, 29, 31, 53, 54, 55]:
                self.state = 333
                self.expr(0)
                self.state = 338
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==2:
                    self.state = 334
                    self.match(MiniGoParser.T__1)
                    self.state = 335
                    self.expr(0)
                    self.state = 340
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass
            else:
                raise NoViableAltException(self)

            self.state = 343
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
        self.enterRule(localctx, 56, self.RULE_block)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 345
            self.match(MiniGoParser.LBRACE)
            self.state = 349
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 63050397666018586) != 0):
                self.state = 346
                self.stmt()
                self.state = 351
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 352
            self.match(MiniGoParser.RBRACE)
            self.state = 354
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==60:
                self.state = 353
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
        self.enterRule(localctx, 58, self.RULE_blank_id)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 356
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
        self.enterRule(localctx, 60, self.RULE_stmt)
        try:
            self.state = 366
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,33,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 358
                self.decl()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 359
                self.assignstmt()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 360
                self.ifstmt()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 361
                self.forstmt()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 362
                self.breakstmt()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 363
                self.continuestmt()
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 364
                self.returnstmt()
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 365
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
        self.enterRule(localctx, 62, self.RULE_assignstmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 368
            self.lval()
            self.state = 369
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 1108307720798208) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 370
            self.expr(0)
            self.state = 372
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,34,self._ctx)
            if la_ == 1:
                self.state = 371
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

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def ASSETS_OP(self):
            return self.getToken(MiniGoParser.ASSETS_OP, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_lval




    def lval(self):

        localctx = MiniGoParser.LvalContext(self, self._ctx, self.state)
        self.enterRule(localctx, 64, self.RULE_lval)
        try:
            self.state = 379
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,35,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 374
                self.match(MiniGoParser.ID)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 375
                self.expr(0)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 376
                self.match(MiniGoParser.ID)
                self.state = 377
                self.match(MiniGoParser.ASSETS_OP)
                self.state = 378
                self.match(MiniGoParser.ID)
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

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ExprContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ExprContext,i)


        def block(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.BlockContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.BlockContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_ifstmt




    def ifstmt(self):

        localctx = MiniGoParser.IfstmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 66, self.RULE_ifstmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 381
            self.match(MiniGoParser.T__17)
            self.state = 382
            self.expr(0)
            self.state = 383
            self.block()
            self.state = 391
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,36,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 384
                    self.match(MiniGoParser.T__18)
                    self.state = 385
                    self.match(MiniGoParser.T__17)
                    self.state = 386
                    self.expr(0)
                    self.state = 387
                    self.block() 
                self.state = 393
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,36,self._ctx)

            self.state = 396
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==19:
                self.state = 394
                self.match(MiniGoParser.T__18)
                self.state = 395
                self.block()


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
        self.enterRule(localctx, 68, self.RULE_forstmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 398
            self.match(MiniGoParser.T__19)
            self.state = 418
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,40,self._ctx)
            if la_ == 1:
                self.state = 399
                self.assignstmt()
                self.state = 400
                self.match(MiniGoParser.SEMI)
                self.state = 401
                self.expr(0)
                self.state = 402
                self.match(MiniGoParser.SEMI)
                self.state = 403
                self.assignstmt()
                pass

            elif la_ == 2:
                self.state = 405
                self.expr(0)
                pass

            elif la_ == 3:
                self.state = 408
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [29]:
                    self.state = 406
                    self.match(MiniGoParser.ID)
                    pass
                elif token in [17]:
                    self.state = 407
                    self.blank_id()
                    pass
                else:
                    raise NoViableAltException(self)

                self.state = 410
                self.match(MiniGoParser.T__1)
                self.state = 413
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [29]:
                    self.state = 411
                    self.match(MiniGoParser.ID)
                    pass
                elif token in [17]:
                    self.state = 412
                    self.blank_id()
                    pass
                else:
                    raise NoViableAltException(self)

                self.state = 415
                self.match(MiniGoParser.ASS_OP)
                self.state = 416
                self.match(MiniGoParser.T__20)
                self.state = 417
                self.match(MiniGoParser.ID)
                pass


            self.state = 420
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
        self.enterRule(localctx, 70, self.RULE_breakstmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 422
            self.match(MiniGoParser.BREAK)
            self.state = 424
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==60:
                self.state = 423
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
        self.enterRule(localctx, 72, self.RULE_continuestmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 426
            self.match(MiniGoParser.CONTINUE)
            self.state = 428
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==60:
                self.state = 427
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
        self.enterRule(localctx, 74, self.RULE_returnstmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 430
            self.match(MiniGoParser.RETURN)
            self.state = 432
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,43,self._ctx)
            if la_ == 1:
                self.state = 431
                self.expr(0)


            self.state = 435
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==60:
                self.state = 434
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

        def ASSETS_OP(self):
            return self.getToken(MiniGoParser.ASSETS_OP, 0)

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
        self.enterRule(localctx, 76, self.RULE_callstmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 437
            self.match(MiniGoParser.ID)
            self.state = 440
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==51:
                self.state = 438
                self.match(MiniGoParser.ASSETS_OP)
                self.state = 439
                self.match(MiniGoParser.ID)


            self.state = 442
            self.match(MiniGoParser.T__7)
            self.state = 444
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 63050397635346688) != 0):
                self.state = 443
                self.arglist()


            self.state = 446
            self.match(MiniGoParser.T__8)
            self.state = 448
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==60 or _la==64:
                self.state = 447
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

        def getRuleIndex(self):
            return MiniGoParser.RULE_term




    def term(self):

        localctx = MiniGoParser.TermContext(self, self._ctx, self.state)
        self.enterRule(localctx, 78, self.RULE_term)
        self._la = 0 # Token type
        try:
            self.state = 461
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,50,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 451
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==31:
                    self.state = 450
                    self.match(MiniGoParser.SUB_OP)


                self.state = 453
                self.match(MiniGoParser.INTLIT)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 455
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==31:
                    self.state = 454
                    self.match(MiniGoParser.SUB_OP)


                self.state = 457
                self.match(MiniGoParser.FLOATLIT)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 458
                self.match(MiniGoParser.BOOLLIT)
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 459
                self.match(MiniGoParser.STRINGLIT)
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 460
                self.match(MiniGoParser.NIL)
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


        def arraylit(self):
            return self.getTypedRuleContext(MiniGoParser.ArraylitContext,0)


        def ASSETS_OP(self):
            return self.getToken(MiniGoParser.ASSETS_OP, 0)

        def term(self):
            return self.getTypedRuleContext(MiniGoParser.TermContext,0)


        def structtype(self):
            return self.getTypedRuleContext(MiniGoParser.StructtypeContext,0)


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

        def NOT_OP(self):
            return self.getToken(MiniGoParser.NOT_OP, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_expr



    def expr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = MiniGoParser.ExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 80
        self.enterRecursionRule(localctx, 80, self.RULE_expr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 494
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,56,self._ctx)
            if la_ == 1:
                self.state = 464
                self.match(MiniGoParser.T__7)
                self.state = 465
                self.expr(0)
                self.state = 466
                self.match(MiniGoParser.T__8)
                pass

            elif la_ == 2:
                self.state = 468
                self.match(MiniGoParser.ID)
                pass

            elif la_ == 3:
                self.state = 469
                self.match(MiniGoParser.ID)
                self.state = 470
                self.match(MiniGoParser.T__7)
                self.state = 472
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 63050397635346688) != 0):
                    self.state = 471
                    self.arglist()


                self.state = 474
                self.match(MiniGoParser.T__8)
                pass

            elif la_ == 4:
                self.state = 476
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==29:
                    self.state = 475
                    self.match(MiniGoParser.ID)


                self.state = 478
                self.arraylit()
                pass

            elif la_ == 5:
                self.state = 479
                self.match(MiniGoParser.ID)
                self.state = 481
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==15:
                    self.state = 480
                    self.arraylit()


                self.state = 483
                self.match(MiniGoParser.ASSETS_OP)
                self.state = 484
                self.match(MiniGoParser.ID)
                self.state = 490
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,55,self._ctx)
                if la_ == 1:
                    self.state = 485
                    self.match(MiniGoParser.T__7)
                    self.state = 487
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if (((_la) & ~0x3f) == 0 and ((1 << _la) & 63050397635346688) != 0):
                        self.state = 486
                        self.arglist()


                    self.state = 489
                    self.match(MiniGoParser.T__8)


                pass

            elif la_ == 6:
                self.state = 492
                self.term()
                pass

            elif la_ == 7:
                self.state = 493
                self.structtype()
                pass


            self._ctx.stop = self._input.LT(-1)
            self.state = 510
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,58,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 508
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,57,self._ctx)
                    if la_ == 1:
                        localctx = MiniGoParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 496
                        if not self.precpred(self._ctx, 11):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 11)")
                        self.state = 497
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 30064771072) != 0)):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 498
                        self.expr(12)
                        pass

                    elif la_ == 2:
                        localctx = MiniGoParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 499
                        if not self.precpred(self._ctx, 10):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 10)")
                        self.state = 500
                        _la = self._input.LA(1)
                        if not(_la==30 or _la==31):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 501
                        self.expr(11)
                        pass

                    elif la_ == 3:
                        localctx = MiniGoParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 502
                        if not self.precpred(self._ctx, 9):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 9)")
                        self.state = 503
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 2164663517184) != 0)):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 504
                        self.expr(10)
                        pass

                    elif la_ == 4:
                        localctx = MiniGoParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 505
                        if not self.precpred(self._ctx, 8):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 8)")
                        self.state = 506
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 15393162788864) != 0)):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 507
                        self.expr(9)
                        pass

             
                self.state = 512
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,58,self._ctx)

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
        self.enterRule(localctx, 82, self.RULE_arglist)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 513
            self.expr(0)
            self.state = 518
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==2:
                self.state = 514
                self.match(MiniGoParser.T__1)
                self.state = 515
                self.expr(0)
                self.state = 520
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
        self._predicates[40] = self.expr_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def expr_sempred(self, localctx:ExprContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 11)
         

            if predIndex == 1:
                return self.precpred(self._ctx, 10)
         

            if predIndex == 2:
                return self.precpred(self._ctx, 9)
         

            if predIndex == 3:
                return self.precpred(self._ctx, 8)
         




