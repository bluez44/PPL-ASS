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
        buf.write("\u0235\b\1\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\4\6\t\6\4\7")
        buf.write("\t\7\4\b\t\b\4\t\t\t\4\n\t\n\4\13\t\13\4\f\t\f\4\r\t\r")
        buf.write("\4\16\t\16\4\17\t\17\4\20\t\20\4\21\t\21\4\22\t\22\4\23")
        buf.write("\t\23\4\24\t\24\4\25\t\25\4\26\t\26\4\27\t\27\4\30\t\30")
        buf.write("\4\31\t\31\4\32\t\32\4\33\t\33\4\34\t\34\4\35\t\35\4\36")
        buf.write("\t\36\4\37\t\37\4 \t \4!\t!\4\"\t\"\4#\t#\4$\t$\4%\t%")
        buf.write("\4&\t&\4\'\t\'\4(\t(\4)\t)\4*\t*\4+\t+\4,\t,\4-\t-\4.")
        buf.write("\t.\4/\t/\4\60\t\60\4\61\t\61\4\62\t\62\4\63\t\63\4\64")
        buf.write("\t\64\4\65\t\65\4\66\t\66\4\67\t\67\48\t8\49\t9\4:\t:")
        buf.write("\4;\t;\4<\t<\4=\t=\4>\t>\4?\t?\4@\t@\4A\tA\4B\tB\3\2\3")
        buf.write("\2\3\2\3\2\3\3\3\3\3\4\3\4\3\5\3\5\3\5\3\5\3\5\3\5\3\6")
        buf.write("\3\6\3\6\3\6\3\6\3\7\3\7\3\b\3\b\3\b\3\b\3\b\3\b\3\b\3")
        buf.write("\t\3\t\3\t\3\t\3\t\3\t\3\t\3\t\3\t\3\t\3\n\3\n\3\13\3")
        buf.write("\13\3\f\3\f\3\f\3\f\3\f\3\r\3\r\3\r\3\r\3\16\3\16\3\16")
        buf.write("\3\16\3\16\3\16\3\17\3\17\3\17\3\17\3\17\3\17\3\17\3\20")
        buf.write("\3\20\3\21\3\21\3\22\3\22\3\23\3\23\3\23\3\24\3\24\3\24")
        buf.write("\3\25\3\25\3\25\3\26\3\26\3\26\3\27\3\27\3\27\3\30\3\30")
        buf.write("\3\30\3\31\3\31\3\32\3\32\3\32\3\33\3\33\3\33\3\33\3\33")
        buf.write("\3\34\3\34\3\34\3\34\3\35\3\35\3\35\3\35\3\35\3\35\3\36")
        buf.write("\3\36\3\37\3\37\3 \3 \3!\3!\3\"\3\"\3#\3#\3#\3$\3$\3$")
        buf.write("\3%\3%\3&\3&\3&\3\'\3\'\3(\3(\3(\3)\3)\3)\3*\3*\3*\3+")
        buf.write("\3+\3,\3,\3,\3,\3,\3,\3,\3-\3-\3-\3-\3-\3-\3.\3.\3.\3")
        buf.write(".\3.\3.\3.\3.\3.\3/\3/\3/\3/\3\60\3\60\3\60\3\60\3\60")
        buf.write("\3\60\3\60\3\60\3\61\3\61\3\61\3\61\3\61\3\61\3\61\3\61")
        buf.write("\3\61\5\61\u013f\n\61\3\62\3\62\3\62\3\62\3\62\3\62\3")
        buf.write("\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62")
        buf.write("\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62")
        buf.write("\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62")
        buf.write("\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62")
        buf.write("\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62")
        buf.write("\3\62\3\62\3\62\3\62\5\62\u0182\n\62\3\63\3\63\7\63\u0186")
        buf.write("\n\63\f\63\16\63\u0189\13\63\3\64\3\64\3\64\3\64\3\64")
        buf.write("\3\64\3\64\3\64\3\64\3\64\3\64\3\64\3\64\3\64\3\64\3\64")
        buf.write("\3\64\3\64\3\64\3\64\3\64\3\64\3\64\3\64\3\64\3\64\3\64")
        buf.write("\3\64\3\64\5\64\u01a8\n\64\3\65\3\65\3\65\7\65\u01ad\n")
        buf.write("\65\f\65\16\65\u01b0\13\65\3\65\3\65\3\65\6\65\u01b5\n")
        buf.write("\65\r\65\16\65\u01b6\3\65\3\65\3\65\6\65\u01bc\n\65\r")
        buf.write("\65\16\65\u01bd\3\65\3\65\3\65\6\65\u01c3\n\65\r\65\16")
        buf.write("\65\u01c4\5\65\u01c7\n\65\3\66\6\66\u01ca\n\66\r\66\16")
        buf.write("\66\u01cb\3\66\3\66\7\66\u01d0\n\66\f\66\16\66\u01d3\13")
        buf.write("\66\3\66\3\66\5\66\u01d7\n\66\3\66\6\66\u01da\n\66\r\66")
        buf.write("\16\66\u01db\5\66\u01de\n\66\3\67\3\67\3\67\38\38\38\7")
        buf.write("8\u01e6\n8\f8\168\u01e9\138\38\38\39\39\39\79\u01f0\n")
        buf.write("9\f9\169\u01f3\139\39\39\3:\3:\3:\7:\u01fa\n:\f:\16:\u01fd")
        buf.write("\13:\3:\3:\3:\3;\3;\3<\3<\3=\3=\3>\3>\3?\6?\u020b\n?\r")
        buf.write("?\16?\u020c\3?\3?\3@\3@\3@\3@\7@\u0215\n@\f@\16@\u0218")
        buf.write("\13@\3@\3@\6@\u021c\n@\r@\16@\u021d\3@\7@\u0221\n@\f@")
        buf.write("\16@\u0224\13@\3@\3@\3@\3@\6@\u022a\n@\r@\16@\u022b\5")
        buf.write("@\u022e\n@\3@\3@\3A\3A\3B\3B\3\u0222\2C\3\3\5\4\7\5\t")
        buf.write("\6\13\7\r\b\17\t\21\n\23\13\25\f\27\r\31\16\33\17\35\20")
        buf.write("\37\21!\22#\23%\24\'\25)\26+\27-\30/\31\61\32\63\33\65")
        buf.write("\34\67\359\36;\37= ?!A\"C#E$G%I&K\'M(O)Q*S+U,W-Y.[/]\60")
        buf.write("_\61a\62c\63e\64g\65i\66k\67m\2o8q9s:u;w<y={>}?\177@\u0081")
        buf.write("A\u0083B\3\2\26\5\2C\\aac|\6\2\62;C\\aac|\6\2\'\',-//")
        buf.write("\61\61\4\2\60\60??\3\2\63;\3\2\62;\4\2DDdd\3\2\62\63\4")
        buf.write("\2QQqq\3\2\629\4\2ZZzz\5\2\62;CHch\4\2GGgg\4\2--//\7\2")
        buf.write("$$^^ppttvv\5\2\f\f$$^^\4\2$$^^\t\2*+..==]]__}}\177\177")
        buf.write("\5\2\13\13\16\17\"\"\3\2\f\f\2\u0271\2\3\3\2\2\2\2\5\3")
        buf.write("\2\2\2\2\7\3\2\2\2\2\t\3\2\2\2\2\13\3\2\2\2\2\r\3\2\2")
        buf.write("\2\2\17\3\2\2\2\2\21\3\2\2\2\2\23\3\2\2\2\2\25\3\2\2\2")
        buf.write("\2\27\3\2\2\2\2\31\3\2\2\2\2\33\3\2\2\2\2\35\3\2\2\2\2")
        buf.write("\37\3\2\2\2\2!\3\2\2\2\2#\3\2\2\2\2%\3\2\2\2\2\'\3\2\2")
        buf.write("\2\2)\3\2\2\2\2+\3\2\2\2\2-\3\2\2\2\2/\3\2\2\2\2\61\3")
        buf.write("\2\2\2\2\63\3\2\2\2\2\65\3\2\2\2\2\67\3\2\2\2\29\3\2\2")
        buf.write("\2\2;\3\2\2\2\2=\3\2\2\2\2?\3\2\2\2\2A\3\2\2\2\2C\3\2")
        buf.write("\2\2\2E\3\2\2\2\2G\3\2\2\2\2I\3\2\2\2\2K\3\2\2\2\2M\3")
        buf.write("\2\2\2\2O\3\2\2\2\2Q\3\2\2\2\2S\3\2\2\2\2U\3\2\2\2\2W")
        buf.write("\3\2\2\2\2Y\3\2\2\2\2[\3\2\2\2\2]\3\2\2\2\2_\3\2\2\2\2")
        buf.write("a\3\2\2\2\2c\3\2\2\2\2e\3\2\2\2\2g\3\2\2\2\2i\3\2\2\2")
        buf.write("\2k\3\2\2\2\2o\3\2\2\2\2q\3\2\2\2\2s\3\2\2\2\2u\3\2\2")
        buf.write("\2\2w\3\2\2\2\2y\3\2\2\2\2{\3\2\2\2\2}\3\2\2\2\2\177\3")
        buf.write("\2\2\2\2\u0081\3\2\2\2\2\u0083\3\2\2\2\3\u0085\3\2\2\2")
        buf.write("\5\u0089\3\2\2\2\7\u008b\3\2\2\2\t\u008d\3\2\2\2\13\u0093")
        buf.write("\3\2\2\2\r\u0098\3\2\2\2\17\u009a\3\2\2\2\21\u00a1\3\2")
        buf.write("\2\2\23\u00ab\3\2\2\2\25\u00ad\3\2\2\2\27\u00af\3\2\2")
        buf.write("\2\31\u00b4\3\2\2\2\33\u00b8\3\2\2\2\35\u00be\3\2\2\2")
        buf.write("\37\u00c5\3\2\2\2!\u00c7\3\2\2\2#\u00c9\3\2\2\2%\u00cb")
        buf.write("\3\2\2\2\'\u00ce\3\2\2\2)\u00d1\3\2\2\2+\u00d4\3\2\2\2")
        buf.write("-\u00d7\3\2\2\2/\u00da\3\2\2\2\61\u00dd\3\2\2\2\63\u00df")
        buf.write("\3\2\2\2\65\u00e2\3\2\2\2\67\u00e7\3\2\2\29\u00eb\3\2")
        buf.write("\2\2;\u00f1\3\2\2\2=\u00f3\3\2\2\2?\u00f5\3\2\2\2A\u00f7")
        buf.write("\3\2\2\2C\u00f9\3\2\2\2E\u00fb\3\2\2\2G\u00fe\3\2\2\2")
        buf.write("I\u0101\3\2\2\2K\u0103\3\2\2\2M\u0106\3\2\2\2O\u0108\3")
        buf.write("\2\2\2Q\u010b\3\2\2\2S\u010e\3\2\2\2U\u0111\3\2\2\2W\u0113")
        buf.write("\3\2\2\2Y\u011a\3\2\2\2[\u0120\3\2\2\2]\u0129\3\2\2\2")
        buf.write("_\u012d\3\2\2\2a\u013e\3\2\2\2c\u0181\3\2\2\2e\u0183\3")
        buf.write("\2\2\2g\u01a7\3\2\2\2i\u01c6\3\2\2\2k\u01c9\3\2\2\2m\u01df")
        buf.write("\3\2\2\2o\u01e2\3\2\2\2q\u01ec\3\2\2\2s\u01f6\3\2\2\2")
        buf.write("u\u0201\3\2\2\2w\u0203\3\2\2\2y\u0205\3\2\2\2{\u0207\3")
        buf.write("\2\2\2}\u020a\3\2\2\2\177\u022d\3\2\2\2\u0081\u0231\3")
        buf.write("\2\2\2\u0083\u0233\3\2\2\2\u0085\u0086\7x\2\2\u0086\u0087")
        buf.write("\7c\2\2\u0087\u0088\7t\2\2\u0088\4\3\2\2\2\u0089\u008a")
        buf.write("\7.\2\2\u008a\6\3\2\2\2\u008b\u008c\7?\2\2\u008c\b\3\2")
        buf.write("\2\2\u008d\u008e\7e\2\2\u008e\u008f\7q\2\2\u008f\u0090")
        buf.write("\7p\2\2\u0090\u0091\7u\2\2\u0091\u0092\7v\2\2\u0092\n")
        buf.write("\3\2\2\2\u0093\u0094\7v\2\2\u0094\u0095\7{\2\2\u0095\u0096")
        buf.write("\7r\2\2\u0096\u0097\7g\2\2\u0097\f\3\2\2\2\u0098\u0099")
        buf.write("\7<\2\2\u0099\16\3\2\2\2\u009a\u009b\7u\2\2\u009b\u009c")
        buf.write("\7v\2\2\u009c\u009d\7t\2\2\u009d\u009e\7w\2\2\u009e\u009f")
        buf.write("\7e\2\2\u009f\u00a0\7v\2\2\u00a0\20\3\2\2\2\u00a1\u00a2")
        buf.write("\7k\2\2\u00a2\u00a3\7p\2\2\u00a3\u00a4\7v\2\2\u00a4\u00a5")
        buf.write("\7g\2\2\u00a5\u00a6\7t\2\2\u00a6\u00a7\7h\2\2\u00a7\u00a8")
        buf.write("\7c\2\2\u00a8\u00a9\7e\2\2\u00a9\u00aa\7g\2\2\u00aa\22")
        buf.write("\3\2\2\2\u00ab\u00ac\7*\2\2\u00ac\24\3\2\2\2\u00ad\u00ae")
        buf.write("\7+\2\2\u00ae\26\3\2\2\2\u00af\u00b0\7h\2\2\u00b0\u00b1")
        buf.write("\7w\2\2\u00b1\u00b2\7p\2\2\u00b2\u00b3\7e\2\2\u00b3\30")
        buf.write("\3\2\2\2\u00b4\u00b5\7k\2\2\u00b5\u00b6\7p\2\2\u00b6\u00b7")
        buf.write("\7v\2\2\u00b7\32\3\2\2\2\u00b8\u00b9\7h\2\2\u00b9\u00ba")
        buf.write("\7n\2\2\u00ba\u00bb\7q\2\2\u00bb\u00bc\7c\2\2\u00bc\u00bd")
        buf.write("\7v\2\2\u00bd\34\3\2\2\2\u00be\u00bf\7u\2\2\u00bf\u00c0")
        buf.write("\7v\2\2\u00c0\u00c1\7t\2\2\u00c1\u00c2\7k\2\2\u00c2\u00c3")
        buf.write("\7p\2\2\u00c3\u00c4\7i\2\2\u00c4\36\3\2\2\2\u00c5\u00c6")
        buf.write("\7]\2\2\u00c6 \3\2\2\2\u00c7\u00c8\7_\2\2\u00c8\"\3\2")
        buf.write("\2\2\u00c9\u00ca\7a\2\2\u00ca$\3\2\2\2\u00cb\u00cc\7<")
        buf.write("\2\2\u00cc\u00cd\7?\2\2\u00cd&\3\2\2\2\u00ce\u00cf\7-")
        buf.write("\2\2\u00cf\u00d0\7?\2\2\u00d0(\3\2\2\2\u00d1\u00d2\7/")
        buf.write("\2\2\u00d2\u00d3\7?\2\2\u00d3*\3\2\2\2\u00d4\u00d5\7,")
        buf.write("\2\2\u00d5\u00d6\7?\2\2\u00d6,\3\2\2\2\u00d7\u00d8\7\61")
        buf.write("\2\2\u00d8\u00d9\7?\2\2\u00d9.\3\2\2\2\u00da\u00db\7\'")
        buf.write("\2\2\u00db\u00dc\7?\2\2\u00dc\60\3\2\2\2\u00dd\u00de\7")
        buf.write("\60\2\2\u00de\62\3\2\2\2\u00df\u00e0\7k\2\2\u00e0\u00e1")
        buf.write("\7h\2\2\u00e1\64\3\2\2\2\u00e2\u00e3\7g\2\2\u00e3\u00e4")
        buf.write("\7n\2\2\u00e4\u00e5\7u\2\2\u00e5\u00e6\7g\2\2\u00e6\66")
        buf.write("\3\2\2\2\u00e7\u00e8\7h\2\2\u00e8\u00e9\7q\2\2\u00e9\u00ea")
        buf.write("\7t\2\2\u00ea8\3\2\2\2\u00eb\u00ec\7t\2\2\u00ec\u00ed")
        buf.write("\7c\2\2\u00ed\u00ee\7p\2\2\u00ee\u00ef\7i\2\2\u00ef\u00f0")
        buf.write("\7g\2\2\u00f0:\3\2\2\2\u00f1\u00f2\7,\2\2\u00f2<\3\2\2")
        buf.write("\2\u00f3\u00f4\7\61\2\2\u00f4>\3\2\2\2\u00f5\u00f6\7\'")
        buf.write("\2\2\u00f6@\3\2\2\2\u00f7\u00f8\7-\2\2\u00f8B\3\2\2\2")
        buf.write("\u00f9\u00fa\7/\2\2\u00faD\3\2\2\2\u00fb\u00fc\7?\2\2")
        buf.write("\u00fc\u00fd\7?\2\2\u00fdF\3\2\2\2\u00fe\u00ff\7#\2\2")
        buf.write("\u00ff\u0100\7?\2\2\u0100H\3\2\2\2\u0101\u0102\7>\2\2")
        buf.write("\u0102J\3\2\2\2\u0103\u0104\7>\2\2\u0104\u0105\7?\2\2")
        buf.write("\u0105L\3\2\2\2\u0106\u0107\7@\2\2\u0107N\3\2\2\2\u0108")
        buf.write("\u0109\7@\2\2\u0109\u010a\7?\2\2\u010aP\3\2\2\2\u010b")
        buf.write("\u010c\7(\2\2\u010c\u010d\7(\2\2\u010dR\3\2\2\2\u010e")
        buf.write("\u010f\7~\2\2\u010f\u0110\7~\2\2\u0110T\3\2\2\2\u0111")
        buf.write("\u0112\7#\2\2\u0112V\3\2\2\2\u0113\u0114\7t\2\2\u0114")
        buf.write("\u0115\7g\2\2\u0115\u0116\7v\2\2\u0116\u0117\7w\2\2\u0117")
        buf.write("\u0118\7t\2\2\u0118\u0119\7p\2\2\u0119X\3\2\2\2\u011a")
        buf.write("\u011b\7d\2\2\u011b\u011c\7t\2\2\u011c\u011d\7g\2\2\u011d")
        buf.write("\u011e\7c\2\2\u011e\u011f\7m\2\2\u011fZ\3\2\2\2\u0120")
        buf.write("\u0121\7e\2\2\u0121\u0122\7q\2\2\u0122\u0123\7p\2\2\u0123")
        buf.write("\u0124\7v\2\2\u0124\u0125\7k\2\2\u0125\u0126\7p\2\2\u0126")
        buf.write("\u0127\7w\2\2\u0127\u0128\7g\2\2\u0128\\\3\2\2\2\u0129")
        buf.write("\u012a\7p\2\2\u012a\u012b\7k\2\2\u012b\u012c\7n\2\2\u012c")
        buf.write("^\3\2\2\2\u012d\u012e\7d\2\2\u012e\u012f\7q\2\2\u012f")
        buf.write("\u0130\7q\2\2\u0130\u0131\7n\2\2\u0131\u0132\7g\2\2\u0132")
        buf.write("\u0133\7c\2\2\u0133\u0134\7p\2\2\u0134`\3\2\2\2\u0135")
        buf.write("\u0136\7v\2\2\u0136\u0137\7t\2\2\u0137\u0138\7w\2\2\u0138")
        buf.write("\u013f\7g\2\2\u0139\u013a\7h\2\2\u013a\u013b\7c\2\2\u013b")
        buf.write("\u013c\7n\2\2\u013c\u013d\7u\2\2\u013d\u013f\7g\2\2\u013e")
        buf.write("\u0135\3\2\2\2\u013e\u0139\3\2\2\2\u013fb\3\2\2\2\u0140")
        buf.write("\u0141\7k\2\2\u0141\u0182\7h\2\2\u0142\u0143\7g\2\2\u0143")
        buf.write("\u0144\7n\2\2\u0144\u0145\7u\2\2\u0145\u0182\7g\2\2\u0146")
        buf.write("\u0147\7h\2\2\u0147\u0148\7q\2\2\u0148\u0182\7t\2\2\u0149")
        buf.write("\u014a\7h\2\2\u014a\u014b\7w\2\2\u014b\u014c\7p\2\2\u014c")
        buf.write("\u0182\7e\2\2\u014d\u014e\7v\2\2\u014e\u014f\7{\2\2\u014f")
        buf.write("\u0150\7r\2\2\u0150\u0182\7g\2\2\u0151\u0152\7u\2\2\u0152")
        buf.write("\u0153\7v\2\2\u0153\u0154\7t\2\2\u0154\u0155\7w\2\2\u0155")
        buf.write("\u0156\7e\2\2\u0156\u0182\7v\2\2\u0157\u0158\7k\2\2\u0158")
        buf.write("\u0159\7p\2\2\u0159\u015a\7v\2\2\u015a\u015b\7g\2\2\u015b")
        buf.write("\u015c\7t\2\2\u015c\u015d\7h\2\2\u015d\u015e\7c\2\2\u015e")
        buf.write("\u015f\7e\2\2\u015f\u0182\7g\2\2\u0160\u0161\7u\2\2\u0161")
        buf.write("\u0162\7v\2\2\u0162\u0163\7t\2\2\u0163\u0164\7k\2\2\u0164")
        buf.write("\u0165\7p\2\2\u0165\u0182\7i\2\2\u0166\u0167\7k\2\2\u0167")
        buf.write("\u0168\7p\2\2\u0168\u0182\7v\2\2\u0169\u016a\7h\2\2\u016a")
        buf.write("\u016b\7n\2\2\u016b\u016c\7q\2\2\u016c\u016d\7c\2\2\u016d")
        buf.write("\u0182\7v\2\2\u016e\u016f\7x\2\2\u016f\u0170\7c\2\2\u0170")
        buf.write("\u0182\7t\2\2\u0171\u0172\7e\2\2\u0172\u0173\7q\2\2\u0173")
        buf.write("\u0174\7p\2\2\u0174\u0175\7u\2\2\u0175\u0182\7v\2\2\u0176")
        buf.write("\u0177\7t\2\2\u0177\u0178\7c\2\2\u0178\u0179\7p\2\2\u0179")
        buf.write("\u017a\7i\2\2\u017a\u0182\7g\2\2\u017b\u0182\5W,\2\u017c")
        buf.write("\u0182\5Y-\2\u017d\u0182\5[.\2\u017e\u0182\5]/\2\u017f")
        buf.write("\u0182\5a\61\2\u0180\u0182\5_\60\2\u0181\u0140\3\2\2\2")
        buf.write("\u0181\u0142\3\2\2\2\u0181\u0146\3\2\2\2\u0181\u0149\3")
        buf.write("\2\2\2\u0181\u014d\3\2\2\2\u0181\u0151\3\2\2\2\u0181\u0157")
        buf.write("\3\2\2\2\u0181\u0160\3\2\2\2\u0181\u0166\3\2\2\2\u0181")
        buf.write("\u0169\3\2\2\2\u0181\u016e\3\2\2\2\u0181\u0171\3\2\2\2")
        buf.write("\u0181\u0176\3\2\2\2\u0181\u017b\3\2\2\2\u0181\u017c\3")
        buf.write("\2\2\2\u0181\u017d\3\2\2\2\u0181\u017e\3\2\2\2\u0181\u017f")
        buf.write("\3\2\2\2\u0181\u0180\3\2\2\2\u0182d\3\2\2\2\u0183\u0187")
        buf.write("\t\2\2\2\u0184\u0186\t\3\2\2\u0185\u0184\3\2\2\2\u0186")
        buf.write("\u0189\3\2\2\2\u0187\u0185\3\2\2\2\u0187\u0188\3\2\2\2")
        buf.write("\u0188f\3\2\2\2\u0189\u0187\3\2\2\2\u018a\u01a8\t\4\2")
        buf.write("\2\u018b\u018c\7?\2\2\u018c\u01a8\7?\2\2\u018d\u018e\7")
        buf.write("#\2\2\u018e\u01a8\7?\2\2\u018f\u01a8\7>\2\2\u0190\u0191")
        buf.write("\7>\2\2\u0191\u01a8\7?\2\2\u0192\u01a8\7@\2\2\u0193\u0194")
        buf.write("\7@\2\2\u0194\u01a8\7?\2\2\u0195\u0196\7(\2\2\u0196\u01a8")
        buf.write("\7(\2\2\u0197\u0198\7~\2\2\u0198\u01a8\7~\2\2\u0199\u01a8")
        buf.write("\7#\2\2\u019a\u019b\7<\2\2\u019b\u01a8\7?\2\2\u019c\u019d")
        buf.write("\7-\2\2\u019d\u01a8\7?\2\2\u019e\u019f\7/\2\2\u019f\u01a8")
        buf.write("\7?\2\2\u01a0\u01a1\7,\2\2\u01a1\u01a8\7?\2\2\u01a2\u01a3")
        buf.write("\7\61\2\2\u01a3\u01a8\7?\2\2\u01a4\u01a5\7\'\2\2\u01a5")
        buf.write("\u01a8\7?\2\2\u01a6\u01a8\t\5\2\2\u01a7\u018a\3\2\2\2")
        buf.write("\u01a7\u018b\3\2\2\2\u01a7\u018d\3\2\2\2\u01a7\u018f\3")
        buf.write("\2\2\2\u01a7\u0190\3\2\2\2\u01a7\u0192\3\2\2\2\u01a7\u0193")
        buf.write("\3\2\2\2\u01a7\u0195\3\2\2\2\u01a7\u0197\3\2\2\2\u01a7")
        buf.write("\u0199\3\2\2\2\u01a7\u019a\3\2\2\2\u01a7\u019c\3\2\2\2")
        buf.write("\u01a7\u019e\3\2\2\2\u01a7\u01a0\3\2\2\2\u01a7\u01a2\3")
        buf.write("\2\2\2\u01a7\u01a4\3\2\2\2\u01a7\u01a6\3\2\2\2\u01a8h")
        buf.write("\3\2\2\2\u01a9\u01c7\7\62\2\2\u01aa\u01ae\t\6\2\2\u01ab")
        buf.write("\u01ad\t\7\2\2\u01ac\u01ab\3\2\2\2\u01ad\u01b0\3\2\2\2")
        buf.write("\u01ae\u01ac\3\2\2\2\u01ae\u01af\3\2\2\2\u01af\u01c7\3")
        buf.write("\2\2\2\u01b0\u01ae\3\2\2\2\u01b1\u01b2\7\62\2\2\u01b2")
        buf.write("\u01b4\t\b\2\2\u01b3\u01b5\t\t\2\2\u01b4\u01b3\3\2\2\2")
        buf.write("\u01b5\u01b6\3\2\2\2\u01b6\u01b4\3\2\2\2\u01b6\u01b7\3")
        buf.write("\2\2\2\u01b7\u01c7\3\2\2\2\u01b8\u01b9\7\62\2\2\u01b9")
        buf.write("\u01bb\t\n\2\2\u01ba\u01bc\t\13\2\2\u01bb\u01ba\3\2\2")
        buf.write("\2\u01bc\u01bd\3\2\2\2\u01bd\u01bb\3\2\2\2\u01bd\u01be")
        buf.write("\3\2\2\2\u01be\u01c7\3\2\2\2\u01bf\u01c0\7\62\2\2\u01c0")
        buf.write("\u01c2\t\f\2\2\u01c1\u01c3\t\r\2\2\u01c2\u01c1\3\2\2\2")
        buf.write("\u01c3\u01c4\3\2\2\2\u01c4\u01c2\3\2\2\2\u01c4\u01c5\3")
        buf.write("\2\2\2\u01c5\u01c7\3\2\2\2\u01c6\u01a9\3\2\2\2\u01c6\u01aa")
        buf.write("\3\2\2\2\u01c6\u01b1\3\2\2\2\u01c6\u01b8\3\2\2\2\u01c6")
        buf.write("\u01bf\3\2\2\2\u01c7j\3\2\2\2\u01c8\u01ca\t\7\2\2\u01c9")
        buf.write("\u01c8\3\2\2\2\u01ca\u01cb\3\2\2\2\u01cb\u01c9\3\2\2\2")
        buf.write("\u01cb\u01cc\3\2\2\2\u01cc\u01cd\3\2\2\2\u01cd\u01d1\7")
        buf.write("\60\2\2\u01ce\u01d0\t\7\2\2\u01cf\u01ce\3\2\2\2\u01d0")
        buf.write("\u01d3\3\2\2\2\u01d1\u01cf\3\2\2\2\u01d1\u01d2\3\2\2\2")
        buf.write("\u01d2\u01dd\3\2\2\2\u01d3\u01d1\3\2\2\2\u01d4\u01d6\t")
        buf.write("\16\2\2\u01d5\u01d7\t\17\2\2\u01d6\u01d5\3\2\2\2\u01d6")
        buf.write("\u01d7\3\2\2\2\u01d7\u01d9\3\2\2\2\u01d8\u01da\t\7\2\2")
        buf.write("\u01d9\u01d8\3\2\2\2\u01da\u01db\3\2\2\2\u01db\u01d9\3")
        buf.write("\2\2\2\u01db\u01dc\3\2\2\2\u01dc\u01de\3\2\2\2\u01dd\u01d4")
        buf.write("\3\2\2\2\u01dd\u01de\3\2\2\2\u01del\3\2\2\2\u01df\u01e0")
        buf.write("\7^\2\2\u01e0\u01e1\t\20\2\2\u01e1n\3\2\2\2\u01e2\u01e7")
        buf.write("\7$\2\2\u01e3\u01e6\n\21\2\2\u01e4\u01e6\5m\67\2\u01e5")
        buf.write("\u01e3\3\2\2\2\u01e5\u01e4\3\2\2\2\u01e6\u01e9\3\2\2\2")
        buf.write("\u01e7\u01e5\3\2\2\2\u01e7\u01e8\3\2\2\2\u01e8\u01ea\3")
        buf.write("\2\2\2\u01e9\u01e7\3\2\2\2\u01ea\u01eb\7$\2\2\u01ebp\3")
        buf.write("\2\2\2\u01ec\u01f1\7$\2\2\u01ed\u01f0\n\21\2\2\u01ee\u01f0")
        buf.write("\5m\67\2\u01ef\u01ed\3\2\2\2\u01ef\u01ee\3\2\2\2\u01f0")
        buf.write("\u01f3\3\2\2\2\u01f1\u01ef\3\2\2\2\u01f1\u01f2\3\2\2\2")
        buf.write("\u01f2\u01f4\3\2\2\2\u01f3\u01f1\3\2\2\2\u01f4\u01f5\b")
        buf.write("9\2\2\u01f5r\3\2\2\2\u01f6\u01fb\7$\2\2\u01f7\u01fa\n")
        buf.write("\22\2\2\u01f8\u01fa\5m\67\2\u01f9\u01f7\3\2\2\2\u01f9")
        buf.write("\u01f8\3\2\2\2\u01fa\u01fd\3\2\2\2\u01fb\u01f9\3\2\2\2")
        buf.write("\u01fb\u01fc\3\2\2\2\u01fc\u01fe\3\2\2\2\u01fd\u01fb\3")
        buf.write("\2\2\2\u01fe\u01ff\7^\2\2\u01ff\u0200\13\2\2\2\u0200t")
        buf.write("\3\2\2\2\u0201\u0202\7}\2\2\u0202v\3\2\2\2\u0203\u0204")
        buf.write("\7\177\2\2\u0204x\3\2\2\2\u0205\u0206\7=\2\2\u0206z\3")
        buf.write("\2\2\2\u0207\u0208\t\23\2\2\u0208|\3\2\2\2\u0209\u020b")
        buf.write("\t\24\2\2\u020a\u0209\3\2\2\2\u020b\u020c\3\2\2\2\u020c")
        buf.write("\u020a\3\2\2\2\u020c\u020d\3\2\2\2\u020d\u020e\3\2\2\2")
        buf.write("\u020e\u020f\b?\3\2\u020f~\3\2\2\2\u0210\u0211\7\61\2")
        buf.write("\2\u0211\u0212\7\61\2\2\u0212\u0216\3\2\2\2\u0213\u0215")
        buf.write("\n\25\2\2\u0214\u0213\3\2\2\2\u0215\u0218\3\2\2\2\u0216")
        buf.write("\u0214\3\2\2\2\u0216\u0217\3\2\2\2\u0217\u022e\3\2\2\2")
        buf.write("\u0218\u0216\3\2\2\2\u0219\u021a\7\61\2\2\u021a\u021c")
        buf.write("\7,\2\2\u021b\u0219\3\2\2\2\u021c\u021d\3\2\2\2\u021d")
        buf.write("\u021b\3\2\2\2\u021d\u021e\3\2\2\2\u021e\u0222\3\2\2\2")
        buf.write("\u021f\u0221\13\2\2\2\u0220\u021f\3\2\2\2\u0221\u0224")
        buf.write("\3\2\2\2\u0222\u0223\3\2\2\2\u0222\u0220\3\2\2\2\u0223")
        buf.write("\u0225\3\2\2\2\u0224\u0222\3\2\2\2\u0225\u0226\7,\2\2")
        buf.write("\u0226\u022e\7\61\2\2\u0227\u0228\7,\2\2\u0228\u022a\7")
        buf.write("\61\2\2\u0229\u0227\3\2\2\2\u022a\u022b\3\2\2\2\u022b")
        buf.write("\u0229\3\2\2\2\u022b\u022c\3\2\2\2\u022c\u022e\3\2\2\2")
        buf.write("\u022d\u0210\3\2\2\2\u022d\u021b\3\2\2\2\u022d\u0229\3")
        buf.write("\2\2\2\u022e\u022f\3\2\2\2\u022f\u0230\b@\3\2\u0230\u0080")
        buf.write("\3\2\2\2\u0231\u0232\7\f\2\2\u0232\u0082\3\2\2\2\u0233")
        buf.write("\u0234\13\2\2\2\u0234\u0084\3\2\2\2\35\2\u013e\u0181\u0187")
        buf.write("\u01a7\u01ae\u01b6\u01bd\u01c4\u01c6\u01cb\u01d1\u01d6")
        buf.write("\u01db\u01dd\u01e5\u01e7\u01ef\u01f1\u01f9\u01fb\u020c")
        buf.write("\u0216\u021d\u0222\u022b\u022d\4\39\2\b\2\2")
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
    T__20 = 21
    T__21 = 22
    T__22 = 23
    T__23 = 24
    T__24 = 25
    T__25 = 26
    T__26 = 27
    T__27 = 28
    T__28 = 29
    T__29 = 30
    T__30 = 31
    T__31 = 32
    T__32 = 33
    T__33 = 34
    T__34 = 35
    T__35 = 36
    T__36 = 37
    T__37 = 38
    T__38 = 39
    T__39 = 40
    T__40 = 41
    T__41 = 42
    RETURN = 43
    BREAK = 44
    CONTINUE = 45
    NIL = 46
    BOOLEAN = 47
    BOOLLIT = 48
    KEYWORD = 49
    ID = 50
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
            "'var'", "','", "'='", "'const'", "'type'", "':'", "'struct'", 
            "'interface'", "'('", "')'", "'func'", "'int'", "'float'", "'string'", 
            "'['", "']'", "'_'", "':='", "'+='", "'-='", "'*='", "'/='", 
            "'%='", "'.'", "'if'", "'else'", "'for'", "'range'", "'*'", 
            "'/'", "'%'", "'+'", "'-'", "'=='", "'!='", "'<'", "'<='", "'>'", 
            "'>='", "'&&'", "'||'", "'!'", "'return'", "'break'", "'continue'", 
            "'nil'", "'boolean'", "'{'", "'}'", "';'", "'\n'" ]

    symbolicNames = [ "<INVALID>",
            "RETURN", "BREAK", "CONTINUE", "NIL", "BOOLEAN", "BOOLLIT", 
            "KEYWORD", "ID", "OPERATOR", "INTLIT", "FLOATLIT", "STRINGLIT", 
            "UNCLOSE_STRING", "ILLEGAL_ESCAPE", "LBRACE", "RBRACE", "SEMI", 
            "SEPARATOR", "WS", "COMMENT", "NEWLINE", "ERROR_CHAR" ]

    ruleNames = [ "T__0", "T__1", "T__2", "T__3", "T__4", "T__5", "T__6", 
                  "T__7", "T__8", "T__9", "T__10", "T__11", "T__12", "T__13", 
                  "T__14", "T__15", "T__16", "T__17", "T__18", "T__19", 
                  "T__20", "T__21", "T__22", "T__23", "T__24", "T__25", 
                  "T__26", "T__27", "T__28", "T__29", "T__30", "T__31", 
                  "T__32", "T__33", "T__34", "T__35", "T__36", "T__37", 
                  "T__38", "T__39", "T__40", "T__41", "RETURN", "BREAK", 
                  "CONTINUE", "NIL", "BOOLEAN", "BOOLLIT", "KEYWORD", "ID", 
                  "OPERATOR", "INTLIT", "FLOATLIT", "ESCAPE_SEQUENCE", "STRINGLIT", 
                  "UNCLOSE_STRING", "ILLEGAL_ESCAPE", "LBRACE", "RBRACE", 
                  "SEMI", "SEPARATOR", "WS", "COMMENT", "NEWLINE", "ERROR_CHAR" ]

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
                if (self.lastTokenType in {self.ID, self.INTLIT, self.FLOATLIT, self.STRINGLIT,  self.RBRACE, self.BOOLLIT, self.NIL, self.BREAK, self.CONTINUE, self.RETURN}) or (self.lastTokenText in {'string', 'int', 'float', 'boolean'}) :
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
     


