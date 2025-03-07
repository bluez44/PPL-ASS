# Generated from main/minigo/parser/MiniGo.g4 by ANTLR 4.9.2
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
    from typing import TextIO
else:
    from typing.io import TextIO


from lexererr import *



def serializedATN():
    with StringIO() as buf:
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\2B")
        buf.write("\u0231\b\1\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\4\6\t\6\4\7")
        buf.write("\t\7\4\b\t\b\4\t\t\t\4\n\t\n\4\13\t\13\4\f\t\f\4\r\t\r")
        buf.write("\4\16\t\16\4\17\t\17\4\20\t\20\4\21\t\21\4\22\t\22\4\23")
        buf.write("\t\23\4\24\t\24\4\25\t\25\4\26\t\26\4\27\t\27\4\30\t\30")
        buf.write("\4\31\t\31\4\32\t\32\4\33\t\33\4\34\t\34\4\35\t\35\4\36")
        buf.write("\t\36\4\37\t\37\4 \t \4!\t!\4\"\t\"\4#\t#\4$\t$\4%\t%")
        buf.write("\4&\t&\4\'\t\'\4(\t(\4)\t)\4*\t*\4+\t+\4,\t,\4-\t-\4.")
        buf.write("\t.\4/\t/\4\60\t\60\4\61\t\61\4\62\t\62\4\63\t\63\4\64")
        buf.write("\t\64\4\65\t\65\4\66\t\66\4\67\t\67\48\t8\49\t9\4:\t:")
        buf.write("\4;\t;\4<\t<\4=\t=\4>\t>\4?\t?\4@\t@\4A\tA\4B\tB\3\2\3")
        buf.write("\2\3\2\3\2\3\3\3\3\3\3\3\3\3\3\3\3\3\4\3\4\3\5\3\5\3\6")
        buf.write("\3\6\3\6\3\6\3\6\3\7\3\7\3\7\3\7\3\7\3\7\3\7\3\b\3\b\3")
        buf.write("\b\3\b\3\b\3\b\3\b\3\b\3\b\3\b\3\t\3\t\3\n\3\n\3\13\3")
        buf.write("\13\3\13\3\13\3\13\3\f\3\f\3\f\3\f\3\r\3\r\3\r\3\r\3\r")
        buf.write("\3\r\3\16\3\16\3\16\3\16\3\16\3\16\3\16\3\17\3\17\3\17")
        buf.write("\3\17\3\17\3\20\3\20\3\21\3\21\3\22\3\22\3\22\3\23\3\23")
        buf.write("\3\23\3\23\3\23\3\24\3\24\3\24\3\24\3\25\3\25\3\25\3\25")
        buf.write("\3\25\3\25\3\26\3\26\3\26\3\26\3\26\3\26\3\26\3\27\3\27")
        buf.write("\3\27\3\27\3\27\3\27\3\30\3\30\3\30\3\30\3\30\3\30\3\30")
        buf.write("\3\30\3\30\3\31\3\31\3\31\3\31\3\32\3\32\3\32\3\32\3\32")
        buf.write("\3\32\3\32\3\32\3\33\3\33\3\33\3\33\3\33\3\33\3\33\3\33")
        buf.write("\3\33\5\33\u010a\n\33\3\34\3\34\3\34\3\34\3\34\3\34\3")
        buf.write("\34\3\34\3\34\3\34\3\34\3\34\3\34\3\34\3\34\3\34\3\34")
        buf.write("\3\34\3\34\3\34\3\34\3\34\3\34\3\34\3\34\3\34\3\34\3\34")
        buf.write("\3\34\3\34\3\34\3\34\3\34\3\34\3\34\3\34\3\34\3\34\3\34")
        buf.write("\3\34\3\34\3\34\3\34\3\34\3\34\3\34\3\34\3\34\3\34\3\34")
        buf.write("\3\34\3\34\3\34\3\34\3\34\3\34\3\34\3\34\3\34\3\34\3\34")
        buf.write("\3\34\3\34\3\34\3\34\5\34\u014d\n\34\3\35\3\35\7\35\u0151")
        buf.write("\n\35\f\35\16\35\u0154\13\35\3\36\3\36\3\37\3\37\3 \3")
        buf.write(" \3!\3!\3\"\3\"\3#\3#\3#\3$\3$\3$\3%\3%\3&\3&\3&\3\'\3")
        buf.write("\'\3(\3(\3(\3)\3)\3)\3*\3*\3*\3+\3+\3,\3,\3,\3-\3-\3-")
        buf.write("\3.\3.\3.\3/\3/\3/\3\60\3\60\3\60\3\61\3\61\3\61\3\62")
        buf.write("\3\62\3\63\3\63\3\64\3\64\3\64\3\64\3\64\3\64\3\64\3\64")
        buf.write("\3\64\3\64\3\64\3\64\3\64\3\64\3\64\3\64\3\64\3\64\3\64")
        buf.write("\3\64\3\64\3\64\5\64\u01a4\n\64\3\65\3\65\3\65\7\65\u01a9")
        buf.write("\n\65\f\65\16\65\u01ac\13\65\3\65\3\65\3\65\6\65\u01b1")
        buf.write("\n\65\r\65\16\65\u01b2\3\65\3\65\3\65\6\65\u01b8\n\65")
        buf.write("\r\65\16\65\u01b9\3\65\3\65\3\65\6\65\u01bf\n\65\r\65")
        buf.write("\16\65\u01c0\5\65\u01c3\n\65\3\66\6\66\u01c6\n\66\r\66")
        buf.write("\16\66\u01c7\3\66\3\66\7\66\u01cc\n\66\f\66\16\66\u01cf")
        buf.write("\13\66\3\66\3\66\5\66\u01d3\n\66\3\66\6\66\u01d6\n\66")
        buf.write("\r\66\16\66\u01d7\5\66\u01da\n\66\3\67\3\67\3\67\38\3")
        buf.write("8\38\78\u01e2\n8\f8\168\u01e5\138\38\38\39\39\39\79\u01ec")
        buf.write("\n9\f9\169\u01ef\139\39\39\3:\3:\3:\7:\u01f6\n:\f:\16")
        buf.write(":\u01f9\13:\3:\3:\3:\3;\3;\3<\3<\3=\3=\3>\3>\3?\6?\u0207")
        buf.write("\n?\r?\16?\u0208\3?\3?\3@\3@\3@\3@\7@\u0211\n@\f@\16@")
        buf.write("\u0214\13@\3@\3@\6@\u0218\n@\r@\16@\u0219\3@\7@\u021d")
        buf.write("\n@\f@\16@\u0220\13@\3@\3@\3@\3@\6@\u0226\n@\r@\16@\u0227")
        buf.write("\5@\u022a\n@\3@\3@\3A\3A\3B\3B\3\u021e\2C\3\3\5\4\7\5")
        buf.write("\t\6\13\7\r\b\17\t\21\n\23\13\25\f\27\r\31\16\33\17\35")
        buf.write("\20\37\21!\22#\23%\24\'\25)\26+\27-\30/\31\61\32\63\33")
        buf.write("\65\34\67\359\36;\37= ?!A\"C#E$G%I&K\'M(O)Q*S+U,W-Y.[")
        buf.write("/]\60_\61a\62c\63e\64g\65i\66k\67m\2o8q9s:u;w<y={>}?\177")
        buf.write("@\u0081A\u0083B\3\2\24\5\2C\\aac|\6\2\62;C\\aac|\3\2\63")
        buf.write(";\3\2\62;\4\2DDdd\3\2\62\63\4\2QQqq\3\2\629\4\2ZZzz\5")
        buf.write("\2\62;CHch\4\2GGgg\4\2--//\7\2$$^^ppttvv\5\2\f\f$$^^\4")
        buf.write("\2$$^^\t\2*+..==]]__}}\177\177\5\2\13\13\16\17\"\"\3\2")
        buf.write("\f\f\2\u0272\2\3\3\2\2\2\2\5\3\2\2\2\2\7\3\2\2\2\2\t\3")
        buf.write("\2\2\2\2\13\3\2\2\2\2\r\3\2\2\2\2\17\3\2\2\2\2\21\3\2")
        buf.write("\2\2\2\23\3\2\2\2\2\25\3\2\2\2\2\27\3\2\2\2\2\31\3\2\2")
        buf.write("\2\2\33\3\2\2\2\2\35\3\2\2\2\2\37\3\2\2\2\2!\3\2\2\2\2")
        buf.write("#\3\2\2\2\2%\3\2\2\2\2\'\3\2\2\2\2)\3\2\2\2\2+\3\2\2\2")
        buf.write("\2-\3\2\2\2\2/\3\2\2\2\2\61\3\2\2\2\2\63\3\2\2\2\2\65")
        buf.write("\3\2\2\2\2\67\3\2\2\2\29\3\2\2\2\2;\3\2\2\2\2=\3\2\2\2")
        buf.write("\2?\3\2\2\2\2A\3\2\2\2\2C\3\2\2\2\2E\3\2\2\2\2G\3\2\2")
        buf.write("\2\2I\3\2\2\2\2K\3\2\2\2\2M\3\2\2\2\2O\3\2\2\2\2Q\3\2")
        buf.write("\2\2\2S\3\2\2\2\2U\3\2\2\2\2W\3\2\2\2\2Y\3\2\2\2\2[\3")
        buf.write("\2\2\2\2]\3\2\2\2\2_\3\2\2\2\2a\3\2\2\2\2c\3\2\2\2\2e")
        buf.write("\3\2\2\2\2g\3\2\2\2\2i\3\2\2\2\2k\3\2\2\2\2o\3\2\2\2\2")
        buf.write("q\3\2\2\2\2s\3\2\2\2\2u\3\2\2\2\2w\3\2\2\2\2y\3\2\2\2")
        buf.write("\2{\3\2\2\2\2}\3\2\2\2\2\177\3\2\2\2\2\u0081\3\2\2\2\2")
        buf.write("\u0083\3\2\2\2\3\u0085\3\2\2\2\5\u0089\3\2\2\2\7\u008f")
        buf.write("\3\2\2\2\t\u0091\3\2\2\2\13\u0093\3\2\2\2\r\u0098\3\2")
        buf.write("\2\2\17\u009f\3\2\2\2\21\u00a9\3\2\2\2\23\u00ab\3\2\2")
        buf.write("\2\25\u00ad\3\2\2\2\27\u00b2\3\2\2\2\31\u00b6\3\2\2\2")
        buf.write("\33\u00bc\3\2\2\2\35\u00c3\3\2\2\2\37\u00c8\3\2\2\2!\u00ca")
        buf.write("\3\2\2\2#\u00cc\3\2\2\2%\u00cf\3\2\2\2\'\u00d4\3\2\2\2")
        buf.write(")\u00d8\3\2\2\2+\u00de\3\2\2\2-\u00e5\3\2\2\2/\u00eb\3")
        buf.write("\2\2\2\61\u00f4\3\2\2\2\63\u00f8\3\2\2\2\65\u0109\3\2")
        buf.write("\2\2\67\u014c\3\2\2\29\u014e\3\2\2\2;\u0155\3\2\2\2=\u0157")
        buf.write("\3\2\2\2?\u0159\3\2\2\2A\u015b\3\2\2\2C\u015d\3\2\2\2")
        buf.write("E\u015f\3\2\2\2G\u0162\3\2\2\2I\u0165\3\2\2\2K\u0167\3")
        buf.write("\2\2\2M\u016a\3\2\2\2O\u016c\3\2\2\2Q\u016f\3\2\2\2S\u0172")
        buf.write("\3\2\2\2U\u0175\3\2\2\2W\u0177\3\2\2\2Y\u017a\3\2\2\2")
        buf.write("[\u017d\3\2\2\2]\u0180\3\2\2\2_\u0183\3\2\2\2a\u0186\3")
        buf.write("\2\2\2c\u0189\3\2\2\2e\u018b\3\2\2\2g\u01a3\3\2\2\2i\u01c2")
        buf.write("\3\2\2\2k\u01c5\3\2\2\2m\u01db\3\2\2\2o\u01de\3\2\2\2")
        buf.write("q\u01e8\3\2\2\2s\u01f2\3\2\2\2u\u01fd\3\2\2\2w\u01ff\3")
        buf.write("\2\2\2y\u0201\3\2\2\2{\u0203\3\2\2\2}\u0206\3\2\2\2\177")
        buf.write("\u0229\3\2\2\2\u0081\u022d\3\2\2\2\u0083\u022f\3\2\2\2")
        buf.write("\u0085\u0086\7x\2\2\u0086\u0087\7c\2\2\u0087\u0088\7t")
        buf.write("\2\2\u0088\4\3\2\2\2\u0089\u008a\7e\2\2\u008a\u008b\7")
        buf.write("q\2\2\u008b\u008c\7p\2\2\u008c\u008d\7u\2\2\u008d\u008e")
        buf.write("\7v\2\2\u008e\6\3\2\2\2\u008f\u0090\7<\2\2\u0090\b\3\2")
        buf.write("\2\2\u0091\u0092\7.\2\2\u0092\n\3\2\2\2\u0093\u0094\7")
        buf.write("v\2\2\u0094\u0095\7{\2\2\u0095\u0096\7r\2\2\u0096\u0097")
        buf.write("\7g\2\2\u0097\f\3\2\2\2\u0098\u0099\7u\2\2\u0099\u009a")
        buf.write("\7v\2\2\u009a\u009b\7t\2\2\u009b\u009c\7w\2\2\u009c\u009d")
        buf.write("\7e\2\2\u009d\u009e\7v\2\2\u009e\16\3\2\2\2\u009f\u00a0")
        buf.write("\7k\2\2\u00a0\u00a1\7p\2\2\u00a1\u00a2\7v\2\2\u00a2\u00a3")
        buf.write("\7g\2\2\u00a3\u00a4\7t\2\2\u00a4\u00a5\7h\2\2\u00a5\u00a6")
        buf.write("\7c\2\2\u00a6\u00a7\7e\2\2\u00a7\u00a8\7g\2\2\u00a8\20")
        buf.write("\3\2\2\2\u00a9\u00aa\7*\2\2\u00aa\22\3\2\2\2\u00ab\u00ac")
        buf.write("\7+\2\2\u00ac\24\3\2\2\2\u00ad\u00ae\7h\2\2\u00ae\u00af")
        buf.write("\7w\2\2\u00af\u00b0\7p\2\2\u00b0\u00b1\7e\2\2\u00b1\26")
        buf.write("\3\2\2\2\u00b2\u00b3\7k\2\2\u00b3\u00b4\7p\2\2\u00b4\u00b5")
        buf.write("\7v\2\2\u00b5\30\3\2\2\2\u00b6\u00b7\7h\2\2\u00b7\u00b8")
        buf.write("\7n\2\2\u00b8\u00b9\7q\2\2\u00b9\u00ba\7c\2\2\u00ba\u00bb")
        buf.write("\7v\2\2\u00bb\32\3\2\2\2\u00bc\u00bd\7u\2\2\u00bd\u00be")
        buf.write("\7v\2\2\u00be\u00bf\7t\2\2\u00bf\u00c0\7k\2\2\u00c0\u00c1")
        buf.write("\7p\2\2\u00c1\u00c2\7i\2\2\u00c2\34\3\2\2\2\u00c3\u00c4")
        buf.write("\7x\2\2\u00c4\u00c5\7q\2\2\u00c5\u00c6\7k\2\2\u00c6\u00c7")
        buf.write("\7f\2\2\u00c7\36\3\2\2\2\u00c8\u00c9\7]\2\2\u00c9 \3\2")
        buf.write("\2\2\u00ca\u00cb\7_\2\2\u00cb\"\3\2\2\2\u00cc\u00cd\7")
        buf.write("k\2\2\u00cd\u00ce\7h\2\2\u00ce$\3\2\2\2\u00cf\u00d0\7")
        buf.write("g\2\2\u00d0\u00d1\7n\2\2\u00d1\u00d2\7u\2\2\u00d2\u00d3")
        buf.write("\7g\2\2\u00d3&\3\2\2\2\u00d4\u00d5\7h\2\2\u00d5\u00d6")
        buf.write("\7q\2\2\u00d6\u00d7\7t\2\2\u00d7(\3\2\2\2\u00d8\u00d9")
        buf.write("\7t\2\2\u00d9\u00da\7c\2\2\u00da\u00db\7p\2\2\u00db\u00dc")
        buf.write("\7i\2\2\u00dc\u00dd\7g\2\2\u00dd*\3\2\2\2\u00de\u00df")
        buf.write("\7t\2\2\u00df\u00e0\7g\2\2\u00e0\u00e1\7v\2\2\u00e1\u00e2")
        buf.write("\7w\2\2\u00e2\u00e3\7t\2\2\u00e3\u00e4\7p\2\2\u00e4,\3")
        buf.write("\2\2\2\u00e5\u00e6\7d\2\2\u00e6\u00e7\7t\2\2\u00e7\u00e8")
        buf.write("\7g\2\2\u00e8\u00e9\7c\2\2\u00e9\u00ea\7m\2\2\u00ea.\3")
        buf.write("\2\2\2\u00eb\u00ec\7e\2\2\u00ec\u00ed\7q\2\2\u00ed\u00ee")
        buf.write("\7p\2\2\u00ee\u00ef\7v\2\2\u00ef\u00f0\7k\2\2\u00f0\u00f1")
        buf.write("\7p\2\2\u00f1\u00f2\7w\2\2\u00f2\u00f3\7g\2\2\u00f3\60")
        buf.write("\3\2\2\2\u00f4\u00f5\7p\2\2\u00f5\u00f6\7k\2\2\u00f6\u00f7")
        buf.write("\7n\2\2\u00f7\62\3\2\2\2\u00f8\u00f9\7d\2\2\u00f9\u00fa")
        buf.write("\7q\2\2\u00fa\u00fb\7q\2\2\u00fb\u00fc\7n\2\2\u00fc\u00fd")
        buf.write("\7g\2\2\u00fd\u00fe\7c\2\2\u00fe\u00ff\7p\2\2\u00ff\64")
        buf.write("\3\2\2\2\u0100\u0101\7v\2\2\u0101\u0102\7t\2\2\u0102\u0103")
        buf.write("\7w\2\2\u0103\u010a\7g\2\2\u0104\u0105\7h\2\2\u0105\u0106")
        buf.write("\7c\2\2\u0106\u0107\7n\2\2\u0107\u0108\7u\2\2\u0108\u010a")
        buf.write("\7g\2\2\u0109\u0100\3\2\2\2\u0109\u0104\3\2\2\2\u010a")
        buf.write("\66\3\2\2\2\u010b\u010c\7k\2\2\u010c\u014d\7h\2\2\u010d")
        buf.write("\u010e\7g\2\2\u010e\u010f\7n\2\2\u010f\u0110\7u\2\2\u0110")
        buf.write("\u014d\7g\2\2\u0111\u0112\7h\2\2\u0112\u0113\7q\2\2\u0113")
        buf.write("\u014d\7t\2\2\u0114\u0115\7h\2\2\u0115\u0116\7w\2\2\u0116")
        buf.write("\u0117\7p\2\2\u0117\u014d\7e\2\2\u0118\u0119\7v\2\2\u0119")
        buf.write("\u011a\7{\2\2\u011a\u011b\7r\2\2\u011b\u014d\7g\2\2\u011c")
        buf.write("\u011d\7u\2\2\u011d\u011e\7v\2\2\u011e\u011f\7t\2\2\u011f")
        buf.write("\u0120\7w\2\2\u0120\u0121\7e\2\2\u0121\u014d\7v\2\2\u0122")
        buf.write("\u0123\7k\2\2\u0123\u0124\7p\2\2\u0124\u0125\7v\2\2\u0125")
        buf.write("\u0126\7g\2\2\u0126\u0127\7t\2\2\u0127\u0128\7h\2\2\u0128")
        buf.write("\u0129\7c\2\2\u0129\u012a\7e\2\2\u012a\u014d\7g\2\2\u012b")
        buf.write("\u012c\7u\2\2\u012c\u012d\7v\2\2\u012d\u012e\7t\2\2\u012e")
        buf.write("\u012f\7k\2\2\u012f\u0130\7p\2\2\u0130\u014d\7i\2\2\u0131")
        buf.write("\u0132\7k\2\2\u0132\u0133\7p\2\2\u0133\u014d\7v\2\2\u0134")
        buf.write("\u0135\7h\2\2\u0135\u0136\7n\2\2\u0136\u0137\7q\2\2\u0137")
        buf.write("\u0138\7c\2\2\u0138\u014d\7v\2\2\u0139\u013a\7x\2\2\u013a")
        buf.write("\u013b\7c\2\2\u013b\u014d\7t\2\2\u013c\u013d\7e\2\2\u013d")
        buf.write("\u013e\7q\2\2\u013e\u013f\7p\2\2\u013f\u0140\7u\2\2\u0140")
        buf.write("\u014d\7v\2\2\u0141\u0142\7t\2\2\u0142\u0143\7c\2\2\u0143")
        buf.write("\u0144\7p\2\2\u0144\u0145\7i\2\2\u0145\u014d\7g\2\2\u0146")
        buf.write("\u014d\5+\26\2\u0147\u014d\5-\27\2\u0148\u014d\5/\30\2")
        buf.write("\u0149\u014d\5\61\31\2\u014a\u014d\5\65\33\2\u014b\u014d")
        buf.write("\5\63\32\2\u014c\u010b\3\2\2\2\u014c\u010d\3\2\2\2\u014c")
        buf.write("\u0111\3\2\2\2\u014c\u0114\3\2\2\2\u014c\u0118\3\2\2\2")
        buf.write("\u014c\u011c\3\2\2\2\u014c\u0122\3\2\2\2\u014c\u012b\3")
        buf.write("\2\2\2\u014c\u0131\3\2\2\2\u014c\u0134\3\2\2\2\u014c\u0139")
        buf.write("\3\2\2\2\u014c\u013c\3\2\2\2\u014c\u0141\3\2\2\2\u014c")
        buf.write("\u0146\3\2\2\2\u014c\u0147\3\2\2\2\u014c\u0148\3\2\2\2")
        buf.write("\u014c\u0149\3\2\2\2\u014c\u014a\3\2\2\2\u014c\u014b\3")
        buf.write("\2\2\2\u014d8\3\2\2\2\u014e\u0152\t\2\2\2\u014f\u0151")
        buf.write("\t\3\2\2\u0150\u014f\3\2\2\2\u0151\u0154\3\2\2\2\u0152")
        buf.write("\u0150\3\2\2\2\u0152\u0153\3\2\2\2\u0153:\3\2\2\2\u0154")
        buf.write("\u0152\3\2\2\2\u0155\u0156\7-\2\2\u0156<\3\2\2\2\u0157")
        buf.write("\u0158\7/\2\2\u0158>\3\2\2\2\u0159\u015a\7,\2\2\u015a")
        buf.write("@\3\2\2\2\u015b\u015c\7\61\2\2\u015cB\3\2\2\2\u015d\u015e")
        buf.write("\7\'\2\2\u015eD\3\2\2\2\u015f\u0160\7?\2\2\u0160\u0161")
        buf.write("\7?\2\2\u0161F\3\2\2\2\u0162\u0163\7#\2\2\u0163\u0164")
        buf.write("\7?\2\2\u0164H\3\2\2\2\u0165\u0166\7>\2\2\u0166J\3\2\2")
        buf.write("\2\u0167\u0168\7>\2\2\u0168\u0169\7?\2\2\u0169L\3\2\2")
        buf.write("\2\u016a\u016b\7@\2\2\u016bN\3\2\2\2\u016c\u016d\7@\2")
        buf.write("\2\u016d\u016e\7?\2\2\u016eP\3\2\2\2\u016f\u0170\7(\2")
        buf.write("\2\u0170\u0171\7(\2\2\u0171R\3\2\2\2\u0172\u0173\7~\2")
        buf.write("\2\u0173\u0174\7~\2\2\u0174T\3\2\2\2\u0175\u0176\7#\2")
        buf.write("\2\u0176V\3\2\2\2\u0177\u0178\7<\2\2\u0178\u0179\7?\2")
        buf.write("\2\u0179X\3\2\2\2\u017a\u017b\7-\2\2\u017b\u017c\7?\2")
        buf.write("\2\u017cZ\3\2\2\2\u017d\u017e\7/\2\2\u017e\u017f\7?\2")
        buf.write("\2\u017f\\\3\2\2\2\u0180\u0181\7,\2\2\u0181\u0182\7?\2")
        buf.write("\2\u0182^\3\2\2\2\u0183\u0184\7\61\2\2\u0184\u0185\7?")
        buf.write("\2\2\u0185`\3\2\2\2\u0186\u0187\7\'\2\2\u0187\u0188\7")
        buf.write("?\2\2\u0188b\3\2\2\2\u0189\u018a\7?\2\2\u018ad\3\2\2\2")
        buf.write("\u018b\u018c\7\60\2\2\u018cf\3\2\2\2\u018d\u01a4\5;\36")
        buf.write("\2\u018e\u01a4\5=\37\2\u018f\u01a4\5? \2\u0190\u01a4\5")
        buf.write("A!\2\u0191\u01a4\5C\"\2\u0192\u01a4\5E#\2\u0193\u01a4")
        buf.write("\5G$\2\u0194\u01a4\5I%\2\u0195\u01a4\5K&\2\u0196\u01a4")
        buf.write("\5M\'\2\u0197\u01a4\5O(\2\u0198\u01a4\5Q)\2\u0199\u01a4")
        buf.write("\5S*\2\u019a\u01a4\5U+\2\u019b\u01a4\5W,\2\u019c\u01a4")
        buf.write("\5Y-\2\u019d\u01a4\5[.\2\u019e\u01a4\5]/\2\u019f\u01a4")
        buf.write("\5_\60\2\u01a0\u01a4\5a\61\2\u01a1\u01a4\5c\62\2\u01a2")
        buf.write("\u01a4\5e\63\2\u01a3\u018d\3\2\2\2\u01a3\u018e\3\2\2\2")
        buf.write("\u01a3\u018f\3\2\2\2\u01a3\u0190\3\2\2\2\u01a3\u0191\3")
        buf.write("\2\2\2\u01a3\u0192\3\2\2\2\u01a3\u0193\3\2\2\2\u01a3\u0194")
        buf.write("\3\2\2\2\u01a3\u0195\3\2\2\2\u01a3\u0196\3\2\2\2\u01a3")
        buf.write("\u0197\3\2\2\2\u01a3\u0198\3\2\2\2\u01a3\u0199\3\2\2\2")
        buf.write("\u01a3\u019a\3\2\2\2\u01a3\u019b\3\2\2\2\u01a3\u019c\3")
        buf.write("\2\2\2\u01a3\u019d\3\2\2\2\u01a3\u019e\3\2\2\2\u01a3\u019f")
        buf.write("\3\2\2\2\u01a3\u01a0\3\2\2\2\u01a3\u01a1\3\2\2\2\u01a3")
        buf.write("\u01a2\3\2\2\2\u01a4h\3\2\2\2\u01a5\u01c3\7\62\2\2\u01a6")
        buf.write("\u01aa\t\4\2\2\u01a7\u01a9\t\5\2\2\u01a8\u01a7\3\2\2\2")
        buf.write("\u01a9\u01ac\3\2\2\2\u01aa\u01a8\3\2\2\2\u01aa\u01ab\3")
        buf.write("\2\2\2\u01ab\u01c3\3\2\2\2\u01ac\u01aa\3\2\2\2\u01ad\u01ae")
        buf.write("\7\62\2\2\u01ae\u01b0\t\6\2\2\u01af\u01b1\t\7\2\2\u01b0")
        buf.write("\u01af\3\2\2\2\u01b1\u01b2\3\2\2\2\u01b2\u01b0\3\2\2\2")
        buf.write("\u01b2\u01b3\3\2\2\2\u01b3\u01c3\3\2\2\2\u01b4\u01b5\7")
        buf.write("\62\2\2\u01b5\u01b7\t\b\2\2\u01b6\u01b8\t\t\2\2\u01b7")
        buf.write("\u01b6\3\2\2\2\u01b8\u01b9\3\2\2\2\u01b9\u01b7\3\2\2\2")
        buf.write("\u01b9\u01ba\3\2\2\2\u01ba\u01c3\3\2\2\2\u01bb\u01bc\7")
        buf.write("\62\2\2\u01bc\u01be\t\n\2\2\u01bd\u01bf\t\13\2\2\u01be")
        buf.write("\u01bd\3\2\2\2\u01bf\u01c0\3\2\2\2\u01c0\u01be\3\2\2\2")
        buf.write("\u01c0\u01c1\3\2\2\2\u01c1\u01c3\3\2\2\2\u01c2\u01a5\3")
        buf.write("\2\2\2\u01c2\u01a6\3\2\2\2\u01c2\u01ad\3\2\2\2\u01c2\u01b4")
        buf.write("\3\2\2\2\u01c2\u01bb\3\2\2\2\u01c3j\3\2\2\2\u01c4\u01c6")
        buf.write("\t\5\2\2\u01c5\u01c4\3\2\2\2\u01c6\u01c7\3\2\2\2\u01c7")
        buf.write("\u01c5\3\2\2\2\u01c7\u01c8\3\2\2\2\u01c8\u01c9\3\2\2\2")
        buf.write("\u01c9\u01cd\7\60\2\2\u01ca\u01cc\t\5\2\2\u01cb\u01ca")
        buf.write("\3\2\2\2\u01cc\u01cf\3\2\2\2\u01cd\u01cb\3\2\2\2\u01cd")
        buf.write("\u01ce\3\2\2\2\u01ce\u01d9\3\2\2\2\u01cf\u01cd\3\2\2\2")
        buf.write("\u01d0\u01d2\t\f\2\2\u01d1\u01d3\t\r\2\2\u01d2\u01d1\3")
        buf.write("\2\2\2\u01d2\u01d3\3\2\2\2\u01d3\u01d5\3\2\2\2\u01d4\u01d6")
        buf.write("\t\5\2\2\u01d5\u01d4\3\2\2\2\u01d6\u01d7\3\2\2\2\u01d7")
        buf.write("\u01d5\3\2\2\2\u01d7\u01d8\3\2\2\2\u01d8\u01da\3\2\2\2")
        buf.write("\u01d9\u01d0\3\2\2\2\u01d9\u01da\3\2\2\2\u01dal\3\2\2")
        buf.write("\2\u01db\u01dc\7^\2\2\u01dc\u01dd\t\16\2\2\u01ddn\3\2")
        buf.write("\2\2\u01de\u01e3\7$\2\2\u01df\u01e2\n\17\2\2\u01e0\u01e2")
        buf.write("\5m\67\2\u01e1\u01df\3\2\2\2\u01e1\u01e0\3\2\2\2\u01e2")
        buf.write("\u01e5\3\2\2\2\u01e3\u01e1\3\2\2\2\u01e3\u01e4\3\2\2\2")
        buf.write("\u01e4\u01e6\3\2\2\2\u01e5\u01e3\3\2\2\2\u01e6\u01e7\7")
        buf.write("$\2\2\u01e7p\3\2\2\2\u01e8\u01ed\7$\2\2\u01e9\u01ec\n")
        buf.write("\17\2\2\u01ea\u01ec\5m\67\2\u01eb\u01e9\3\2\2\2\u01eb")
        buf.write("\u01ea\3\2\2\2\u01ec\u01ef\3\2\2\2\u01ed\u01eb\3\2\2\2")
        buf.write("\u01ed\u01ee\3\2\2\2\u01ee\u01f0\3\2\2\2\u01ef\u01ed\3")
        buf.write("\2\2\2\u01f0\u01f1\b9\2\2\u01f1r\3\2\2\2\u01f2\u01f7\7")
        buf.write("$\2\2\u01f3\u01f6\n\20\2\2\u01f4\u01f6\5m\67\2\u01f5\u01f3")
        buf.write("\3\2\2\2\u01f5\u01f4\3\2\2\2\u01f6\u01f9\3\2\2\2\u01f7")
        buf.write("\u01f5\3\2\2\2\u01f7\u01f8\3\2\2\2\u01f8\u01fa\3\2\2\2")
        buf.write("\u01f9\u01f7\3\2\2\2\u01fa\u01fb\7^\2\2\u01fb\u01fc\13")
        buf.write("\2\2\2\u01fct\3\2\2\2\u01fd\u01fe\7}\2\2\u01fev\3\2\2")
        buf.write("\2\u01ff\u0200\7\177\2\2\u0200x\3\2\2\2\u0201\u0202\7")
        buf.write("=\2\2\u0202z\3\2\2\2\u0203\u0204\t\21\2\2\u0204|\3\2\2")
        buf.write("\2\u0205\u0207\t\22\2\2\u0206\u0205\3\2\2\2\u0207\u0208")
        buf.write("\3\2\2\2\u0208\u0206\3\2\2\2\u0208\u0209\3\2\2\2\u0209")
        buf.write("\u020a\3\2\2\2\u020a\u020b\b?\3\2\u020b~\3\2\2\2\u020c")
        buf.write("\u020d\7\61\2\2\u020d\u020e\7\61\2\2\u020e\u0212\3\2\2")
        buf.write("\2\u020f\u0211\n\23\2\2\u0210\u020f\3\2\2\2\u0211\u0214")
        buf.write("\3\2\2\2\u0212\u0210\3\2\2\2\u0212\u0213\3\2\2\2\u0213")
        buf.write("\u022a\3\2\2\2\u0214\u0212\3\2\2\2\u0215\u0216\7\61\2")
        buf.write("\2\u0216\u0218\7,\2\2\u0217\u0215\3\2\2\2\u0218\u0219")
        buf.write("\3\2\2\2\u0219\u0217\3\2\2\2\u0219\u021a\3\2\2\2\u021a")
        buf.write("\u021e\3\2\2\2\u021b\u021d\13\2\2\2\u021c\u021b\3\2\2")
        buf.write("\2\u021d\u0220\3\2\2\2\u021e\u021f\3\2\2\2\u021e\u021c")
        buf.write("\3\2\2\2\u021f\u0221\3\2\2\2\u0220\u021e\3\2\2\2\u0221")
        buf.write("\u0222\7,\2\2\u0222\u022a\7\61\2\2\u0223\u0224\7,\2\2")
        buf.write("\u0224\u0226\7\61\2\2\u0225\u0223\3\2\2\2\u0226\u0227")
        buf.write("\3\2\2\2\u0227\u0225\3\2\2\2\u0227\u0228\3\2\2\2\u0228")
        buf.write("\u022a\3\2\2\2\u0229\u020c\3\2\2\2\u0229\u0217\3\2\2\2")
        buf.write("\u0229\u0225\3\2\2\2\u022a\u022b\3\2\2\2\u022b\u022c\b")
        buf.write("@\3\2\u022c\u0080\3\2\2\2\u022d\u022e\7\f\2\2\u022e\u0082")
        buf.write("\3\2\2\2\u022f\u0230\13\2\2\2\u0230\u0084\3\2\2\2\35\2")
        buf.write("\u0109\u014c\u0152\u01a3\u01aa\u01b2\u01b9\u01c0\u01c2")
        buf.write("\u01c7\u01cd\u01d2\u01d7\u01d9\u01e1\u01e3\u01eb\u01ed")
        buf.write("\u01f5\u01f7\u0208\u0212\u0219\u021e\u0227\u0229\4\39")
        buf.write("\2\b\2\2")
        return buf.getvalue()


class MiniGoLexer(Lexer):

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    T__0 = 1
    T__1 = 2
    T__2 = 3
    T__3 = 4
    T__4 = 5
    T__5 = 6
    T__6 = 7
    T__7 = 8
    T__8 = 9
    T__9 = 10
    T__10 = 11
    T__11 = 12
    T__12 = 13
    T__13 = 14
    T__14 = 15
    T__15 = 16
    T__16 = 17
    T__17 = 18
    T__18 = 19
    T__19 = 20
    RETURN = 21
    BREAK = 22
    CONTINUE = 23
    NILIT = 24
    BOOLEAN = 25
    BOOLLIT = 26
    KEYWORD = 27
    ID = 28
    ADD_OP = 29
    SUB_OP = 30
    MUL_OP = 31
    DIV_OP = 32
    MOD_OP = 33
    EQ_OP = 34
    NEQ_OP = 35
    LT_OP = 36
    LTEQ_OP = 37
    GT_OP = 38
    GTEQ_OP = 39
    AND_OP = 40
    OR_OP = 41
    NOT_OP = 42
    ASS_OP = 43
    ADD_ASS_OP = 44
    SUB_ASS_OP = 45
    MUL_ASS_OP = 46
    DIV_ASS_OP = 47
    MOD_ASS_OP = 48
    INIT_OP = 49
    ACCESS_OP = 50
    OPERATOR = 51
    INTLIT = 52
    FLOATLIT = 53
    STRINGLIT = 54
    UNCLOSE_STRING = 55
    ILLEGAL_ESCAPE = 56
    LBRACE = 57
    RBRACE = 58
    SEMI = 59
    SEPARATOR = 60
    WS = 61
    COMMENT = 62
    NEWLINE = 63
    ERROR_CHAR = 64

    channelNames = [ u"DEFAULT_TOKEN_CHANNEL", u"HIDDEN" ]

    modeNames = [ "DEFAULT_MODE" ]

    literalNames = [ "<INVALID>",
            "'var'", "'const'", "':'", "','", "'type'", "'struct'", "'interface'", 
            "'('", "')'", "'func'", "'int'", "'float'", "'string'", "'void'", 
            "'['", "']'", "'if'", "'else'", "'for'", "'range'", "'return'", 
            "'break'", "'continue'", "'nil'", "'boolean'", "'+'", "'-'", 
            "'*'", "'/'", "'%'", "'=='", "'!='", "'<'", "'<='", "'>'", "'>='", 
            "'&&'", "'||'", "'!'", "':='", "'+='", "'-='", "'*='", "'/='", 
            "'%='", "'='", "'.'", "'{'", "'}'", "';'", "'\n'" ]

    symbolicNames = [ "<INVALID>",
            "RETURN", "BREAK", "CONTINUE", "NILIT", "BOOLEAN", "BOOLLIT", 
            "KEYWORD", "ID", "ADD_OP", "SUB_OP", "MUL_OP", "DIV_OP", "MOD_OP", 
            "EQ_OP", "NEQ_OP", "LT_OP", "LTEQ_OP", "GT_OP", "GTEQ_OP", "AND_OP", 
            "OR_OP", "NOT_OP", "ASS_OP", "ADD_ASS_OP", "SUB_ASS_OP", "MUL_ASS_OP", 
            "DIV_ASS_OP", "MOD_ASS_OP", "INIT_OP", "ACCESS_OP", "OPERATOR", 
            "INTLIT", "FLOATLIT", "STRINGLIT", "UNCLOSE_STRING", "ILLEGAL_ESCAPE", 
            "LBRACE", "RBRACE", "SEMI", "SEPARATOR", "WS", "COMMENT", "NEWLINE", 
            "ERROR_CHAR" ]

    ruleNames = [ "T__0", "T__1", "T__2", "T__3", "T__4", "T__5", "T__6", 
                  "T__7", "T__8", "T__9", "T__10", "T__11", "T__12", "T__13", 
                  "T__14", "T__15", "T__16", "T__17", "T__18", "T__19", 
                  "RETURN", "BREAK", "CONTINUE", "NILIT", "BOOLEAN", "BOOLLIT", 
                  "KEYWORD", "ID", "ADD_OP", "SUB_OP", "MUL_OP", "DIV_OP", 
                  "MOD_OP", "EQ_OP", "NEQ_OP", "LT_OP", "LTEQ_OP", "GT_OP", 
                  "GTEQ_OP", "AND_OP", "OR_OP", "NOT_OP", "ASS_OP", "ADD_ASS_OP", 
                  "SUB_ASS_OP", "MUL_ASS_OP", "DIV_ASS_OP", "MOD_ASS_OP", 
                  "INIT_OP", "ACCESS_OP", "OPERATOR", "INTLIT", "FLOATLIT", 
                  "ESCAPE_SEQUENCE", "STRINGLIT", "UNCLOSE_STRING", "ILLEGAL_ESCAPE", 
                  "LBRACE", "RBRACE", "SEMI", "SEPARATOR", "WS", "COMMENT", 
                  "NEWLINE", "ERROR_CHAR" ]

    grammarFileName = "MiniGo.g4"

    def __init__(self, input=None, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.2")
        self._interp = LexerATNSimulator(self, self.atn, self.decisionsToDFA, PredictionContextCache())
        self._actions = None
        self._predicates = None


    def emit(self):
        tk = self.type
        text = self.text

        if hasattr(self, 'lastTokenType'): 
            if self.type == self.NEWLINE:
                if (self.lastTokenType in {self.ID, self.INTLIT, self.FLOATLIT, self.STRINGLIT,  self.RBRACE, self.BOOLLIT, self.NILIT, self.BREAK, self.CONTINUE, self.RETURN}) or (self.lastTokenText in {'string', 'int', 'float', 'boolean'}) :
                    self.type = self.SEMI
                    self.text = ';'
                else:            
                    index = self._input.index
                    self._input.seek(index) 
                    return self.nextToken()  

        if self.type == self.NEWLINE: 
            index = self._input.index
            self._input.seek(index) 
            return self.nextToken()  

        self.lastTokenType = self.type  
        self.lastTokenText = self.text

        if tk == self.UNCLOSE_STRING:       
            result = super().emit();
            raise UncloseString(result.text);
        elif tk == self.ILLEGAL_ESCAPE:
            result = super().emit();
            raise IllegalEscape(result.text);
        elif tk == self.ERROR_CHAR:
            result = super().emit();
            raise ErrorToken(result.text); 
        else:
            return super().emit();


    def action(self, localctx:RuleContext, ruleIndex:int, actionIndex:int):
        if self._actions is None:
            actions = dict()
            actions[55] = self.UNCLOSE_STRING_action 
            self._actions = actions
        action = self._actions.get(ruleIndex, None)
        if action is not None:
            action(localctx, actionIndex)
        else:
            raise Exception("No registered action for:" + str(ruleIndex))


    def UNCLOSE_STRING_action(self, localctx:RuleContext , actionIndex:int):
        if actionIndex == 0:
            raise UncloseString(self.text[:-1])
     


