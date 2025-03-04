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
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\2@")
        buf.write("\u01d8\b\1\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\4\6\t\6\4\7")
        buf.write("\t\7\4\b\t\b\4\t\t\t\4\n\t\n\4\13\t\13\4\f\t\f\4\r\t\r")
        buf.write("\4\16\t\16\4\17\t\17\4\20\t\20\4\21\t\21\4\22\t\22\4\23")
        buf.write("\t\23\4\24\t\24\4\25\t\25\4\26\t\26\4\27\t\27\4\30\t\30")
        buf.write("\4\31\t\31\4\32\t\32\4\33\t\33\4\34\t\34\4\35\t\35\4\36")
        buf.write("\t\36\4\37\t\37\4 \t \4!\t!\4\"\t\"\4#\t#\4$\t$\4%\t%")
        buf.write("\4&\t&\4\'\t\'\4(\t(\4)\t)\4*\t*\4+\t+\4,\t,\4-\t-\4.")
        buf.write("\t.\4/\t/\4\60\t\60\4\61\t\61\4\62\t\62\4\63\t\63\4\64")
        buf.write("\t\64\4\65\t\65\4\66\t\66\4\67\t\67\48\t8\49\t9\4:\t:")
        buf.write("\4;\t;\4<\t<\4=\t=\4>\t>\4?\t?\4@\t@\3\2\3\2\3\2\3\2\3")
        buf.write("\3\3\3\3\4\3\4\3\5\3\5\3\5\3\5\3\5\3\5\3\6\3\6\3\6\3\6")
        buf.write("\3\6\3\7\3\7\3\b\3\b\3\t\3\t\3\t\3\t\3\t\3\n\3\n\3\n\3")
        buf.write("\n\3\n\3\n\3\n\3\13\3\13\3\13\3\13\3\13\3\13\3\13\3\13")
        buf.write("\3\13\3\13\3\f\3\f\3\f\3\f\3\r\3\r\3\r\3\r\3\r\3\r\3\16")
        buf.write("\3\16\3\16\3\16\3\16\3\16\3\16\3\17\3\17\3\20\3\20\3\21")
        buf.write("\3\21\3\22\3\22\3\22\3\23\3\23\3\23\3\23\3\23\3\24\3\24")
        buf.write("\3\24\3\24\3\25\3\25\3\25\3\25\3\25\3\25\3\26\3\26\3\27")
        buf.write("\3\27\3\30\3\30\3\31\3\31\3\32\3\32\3\33\3\33\3\33\3\34")
        buf.write("\3\34\3\34\3\35\3\35\3\36\3\36\3\36\3\37\3\37\3 \3 \3")
        buf.write(" \3!\3!\3!\3\"\3\"\3\"\3#\3#\3$\3$\3$\3$\3$\3%\3%\3%\3")
        buf.write("%\3%\3%\3&\3&\3\'\3\'\3\'\3(\3(\3)\3)\3)\3*\3*\3*\3+\3")
        buf.write("+\3+\3,\3,\3,\3-\3-\3-\3.\3.\3/\3/\3\60\3\60\3\60\3\60")
        buf.write("\3\60\3\60\3\60\3\60\3\61\3\61\3\61\3\61\3\61\3\61\3\62")
        buf.write("\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\63\3\63\3\63")
        buf.write("\3\63\3\63\3\63\3\63\3\64\3\64\3\64\3\64\3\65\3\65\7\65")
        buf.write("\u0143\n\65\f\65\16\65\u0146\13\65\3\66\3\66\3\66\7\66")
        buf.write("\u014b\n\66\f\66\16\66\u014e\13\66\3\66\3\66\3\66\3\66")
        buf.write("\5\66\u0154\n\66\3\66\6\66\u0157\n\66\r\66\16\66\u0158")
        buf.write("\3\66\3\66\3\66\3\66\5\66\u015f\n\66\3\66\6\66\u0162\n")
        buf.write("\66\r\66\16\66\u0163\3\66\3\66\3\66\3\66\5\66\u016a\n")
        buf.write("\66\3\66\6\66\u016d\n\66\r\66\16\66\u016e\5\66\u0171\n")
        buf.write("\66\3\67\6\67\u0174\n\67\r\67\16\67\u0175\3\67\3\67\7")
        buf.write("\67\u017a\n\67\f\67\16\67\u017d\13\67\3\67\3\67\5\67\u0181")
        buf.write("\n\67\3\67\6\67\u0184\n\67\r\67\16\67\u0185\5\67\u0188")
        buf.write("\n\67\38\38\38\78\u018d\n8\f8\168\u0190\138\38\38\39\3")
        buf.write("9\39\3:\6:\u0198\n:\r:\16:\u0199\3:\3:\3;\3;\3<\3<\3<")
        buf.write("\3<\7<\u01a4\n<\f<\16<\u01a7\13<\3<\3<\3=\3=\3=\3=\7=")
        buf.write("\u01af\n=\f=\16=\u01b2\13=\3=\3=\3=\3=\6=\u01b8\n=\r=")
        buf.write("\16=\u01b9\5=\u01bc\n=\3=\3=\3>\3>\3>\7>\u01c3\n>\f>\16")
        buf.write(">\u01c6\13>\3>\3>\3?\3?\3?\7?\u01cd\n?\f?\16?\u01d0\13")
        buf.write("?\3?\3?\3?\3?\3@\3@\3@\3\u01b0\2A\3\3\5\4\7\5\t\6\13\7")
        buf.write("\r\b\17\t\21\n\23\13\25\f\27\r\31\16\33\17\35\20\37\21")
        buf.write("!\22#\23%\24\'\25)\26+\27-\30/\31\61\32\63\33\65\34\67")
        buf.write("\359\36;\37= ?!A\"C#E$G%I&K\'M(O)Q*S+U,W-Y.[/]\60_\61")
        buf.write("a\62c\63e\64g\65i\66k\67m8o9q\2s:u;w<y={>}?\177@\3\2\20")
        buf.write("\5\2C\\aac|\6\2\62;C\\aac|\3\2\63;\3\2\62;\3\2\62\63\3")
        buf.write("\2\629\5\2\62;CHch\4\2GGgg\4\2--//\5\2\f\f$$^^\7\2$$^")
        buf.write("^ppttvv\5\2\13\13\16\17\"\"\3\2\f\f\4\2$$^^\2\u01f2\2")
        buf.write("\3\3\2\2\2\2\5\3\2\2\2\2\7\3\2\2\2\2\t\3\2\2\2\2\13\3")
        buf.write("\2\2\2\2\r\3\2\2\2\2\17\3\2\2\2\2\21\3\2\2\2\2\23\3\2")
        buf.write("\2\2\2\25\3\2\2\2\2\27\3\2\2\2\2\31\3\2\2\2\2\33\3\2\2")
        buf.write("\2\2\35\3\2\2\2\2\37\3\2\2\2\2!\3\2\2\2\2#\3\2\2\2\2%")
        buf.write("\3\2\2\2\2\'\3\2\2\2\2)\3\2\2\2\2+\3\2\2\2\2-\3\2\2\2")
        buf.write("\2/\3\2\2\2\2\61\3\2\2\2\2\63\3\2\2\2\2\65\3\2\2\2\2\67")
        buf.write("\3\2\2\2\29\3\2\2\2\2;\3\2\2\2\2=\3\2\2\2\2?\3\2\2\2\2")
        buf.write("A\3\2\2\2\2C\3\2\2\2\2E\3\2\2\2\2G\3\2\2\2\2I\3\2\2\2")
        buf.write("\2K\3\2\2\2\2M\3\2\2\2\2O\3\2\2\2\2Q\3\2\2\2\2S\3\2\2")
        buf.write("\2\2U\3\2\2\2\2W\3\2\2\2\2Y\3\2\2\2\2[\3\2\2\2\2]\3\2")
        buf.write("\2\2\2_\3\2\2\2\2a\3\2\2\2\2c\3\2\2\2\2e\3\2\2\2\2g\3")
        buf.write("\2\2\2\2i\3\2\2\2\2k\3\2\2\2\2m\3\2\2\2\2o\3\2\2\2\2s")
        buf.write("\3\2\2\2\2u\3\2\2\2\2w\3\2\2\2\2y\3\2\2\2\2{\3\2\2\2\2")
        buf.write("}\3\2\2\2\2\177\3\2\2\2\3\u0081\3\2\2\2\5\u0085\3\2\2")
        buf.write("\2\7\u0087\3\2\2\2\t\u0089\3\2\2\2\13\u008f\3\2\2\2\r")
        buf.write("\u0094\3\2\2\2\17\u0096\3\2\2\2\21\u0098\3\2\2\2\23\u009d")
        buf.write("\3\2\2\2\25\u00a4\3\2\2\2\27\u00ae\3\2\2\2\31\u00b2\3")
        buf.write("\2\2\2\33\u00b8\3\2\2\2\35\u00bf\3\2\2\2\37\u00c1\3\2")
        buf.write("\2\2!\u00c3\3\2\2\2#\u00c5\3\2\2\2%\u00c8\3\2\2\2\'\u00cd")
        buf.write("\3\2\2\2)\u00d1\3\2\2\2+\u00d7\3\2\2\2-\u00d9\3\2\2\2")
        buf.write("/\u00db\3\2\2\2\61\u00dd\3\2\2\2\63\u00df\3\2\2\2\65\u00e1")
        buf.write("\3\2\2\2\67\u00e4\3\2\2\29\u00e7\3\2\2\2;\u00e9\3\2\2")
        buf.write("\2=\u00ec\3\2\2\2?\u00ee\3\2\2\2A\u00f1\3\2\2\2C\u00f4")
        buf.write("\3\2\2\2E\u00f7\3\2\2\2G\u00f9\3\2\2\2I\u00fe\3\2\2\2")
        buf.write("K\u0104\3\2\2\2M\u0106\3\2\2\2O\u0109\3\2\2\2Q\u010b\3")
        buf.write("\2\2\2S\u010e\3\2\2\2U\u0111\3\2\2\2W\u0114\3\2\2\2Y\u0117")
        buf.write("\3\2\2\2[\u011a\3\2\2\2]\u011c\3\2\2\2_\u011e\3\2\2\2")
        buf.write("a\u0126\3\2\2\2c\u012c\3\2\2\2e\u0135\3\2\2\2g\u013c\3")
        buf.write("\2\2\2i\u0140\3\2\2\2k\u0170\3\2\2\2m\u0173\3\2\2\2o\u0189")
        buf.write("\3\2\2\2q\u0193\3\2\2\2s\u0197\3\2\2\2u\u019d\3\2\2\2")
        buf.write("w\u019f\3\2\2\2y\u01bb\3\2\2\2{\u01bf\3\2\2\2}\u01c9\3")
        buf.write("\2\2\2\177\u01d5\3\2\2\2\u0081\u0082\7x\2\2\u0082\u0083")
        buf.write("\7c\2\2\u0083\u0084\7t\2\2\u0084\4\3\2\2\2\u0085\u0086")
        buf.write("\7.\2\2\u0086\6\3\2\2\2\u0087\u0088\7<\2\2\u0088\b\3\2")
        buf.write("\2\2\u0089\u008a\7e\2\2\u008a\u008b\7q\2\2\u008b\u008c")
        buf.write("\7p\2\2\u008c\u008d\7u\2\2\u008d\u008e\7v\2\2\u008e\n")
        buf.write("\3\2\2\2\u008f\u0090\7h\2\2\u0090\u0091\7w\2\2\u0091\u0092")
        buf.write("\7p\2\2\u0092\u0093\7e\2\2\u0093\f\3\2\2\2\u0094\u0095")
        buf.write("\7*\2\2\u0095\16\3\2\2\2\u0096\u0097\7+\2\2\u0097\20\3")
        buf.write("\2\2\2\u0098\u0099\7v\2\2\u0099\u009a\7{\2\2\u009a\u009b")
        buf.write("\7r\2\2\u009b\u009c\7g\2\2\u009c\22\3\2\2\2\u009d\u009e")
        buf.write("\7u\2\2\u009e\u009f\7v\2\2\u009f\u00a0\7t\2\2\u00a0\u00a1")
        buf.write("\7w\2\2\u00a1\u00a2\7e\2\2\u00a2\u00a3\7v\2\2\u00a3\24")
        buf.write("\3\2\2\2\u00a4\u00a5\7k\2\2\u00a5\u00a6\7p\2\2\u00a6\u00a7")
        buf.write("\7v\2\2\u00a7\u00a8\7g\2\2\u00a8\u00a9\7t\2\2\u00a9\u00aa")
        buf.write("\7h\2\2\u00aa\u00ab\7c\2\2\u00ab\u00ac\7e\2\2\u00ac\u00ad")
        buf.write("\7g\2\2\u00ad\26\3\2\2\2\u00ae\u00af\7k\2\2\u00af\u00b0")
        buf.write("\7p\2\2\u00b0\u00b1\7v\2\2\u00b1\30\3\2\2\2\u00b2\u00b3")
        buf.write("\7h\2\2\u00b3\u00b4\7n\2\2\u00b4\u00b5\7q\2\2\u00b5\u00b6")
        buf.write("\7c\2\2\u00b6\u00b7\7v\2\2\u00b7\32\3\2\2\2\u00b8\u00b9")
        buf.write("\7u\2\2\u00b9\u00ba\7v\2\2\u00ba\u00bb\7t\2\2\u00bb\u00bc")
        buf.write("\7k\2\2\u00bc\u00bd\7p\2\2\u00bd\u00be\7i\2\2\u00be\34")
        buf.write("\3\2\2\2\u00bf\u00c0\7\60\2\2\u00c0\36\3\2\2\2\u00c1\u00c2")
        buf.write("\7]\2\2\u00c2 \3\2\2\2\u00c3\u00c4\7_\2\2\u00c4\"\3\2")
        buf.write("\2\2\u00c5\u00c6\7k\2\2\u00c6\u00c7\7h\2\2\u00c7$\3\2")
        buf.write("\2\2\u00c8\u00c9\7g\2\2\u00c9\u00ca\7n\2\2\u00ca\u00cb")
        buf.write("\7u\2\2\u00cb\u00cc\7g\2\2\u00cc&\3\2\2\2\u00cd\u00ce")
        buf.write("\7h\2\2\u00ce\u00cf\7q\2\2\u00cf\u00d0\7t\2\2\u00d0(\3")
        buf.write("\2\2\2\u00d1\u00d2\7t\2\2\u00d2\u00d3\7c\2\2\u00d3\u00d4")
        buf.write("\7p\2\2\u00d4\u00d5\7i\2\2\u00d5\u00d6\7g\2\2\u00d6*\3")
        buf.write("\2\2\2\u00d7\u00d8\7-\2\2\u00d8,\3\2\2\2\u00d9\u00da\7")
        buf.write("/\2\2\u00da.\3\2\2\2\u00db\u00dc\7,\2\2\u00dc\60\3\2\2")
        buf.write("\2\u00dd\u00de\7\61\2\2\u00de\62\3\2\2\2\u00df\u00e0\7")
        buf.write("\'\2\2\u00e0\64\3\2\2\2\u00e1\u00e2\7?\2\2\u00e2\u00e3")
        buf.write("\7?\2\2\u00e3\66\3\2\2\2\u00e4\u00e5\7#\2\2\u00e5\u00e6")
        buf.write("\7?\2\2\u00e68\3\2\2\2\u00e7\u00e8\7>\2\2\u00e8:\3\2\2")
        buf.write("\2\u00e9\u00ea\7>\2\2\u00ea\u00eb\7?\2\2\u00eb<\3\2\2")
        buf.write("\2\u00ec\u00ed\7@\2\2\u00ed>\3\2\2\2\u00ee\u00ef\7@\2")
        buf.write("\2\u00ef\u00f0\7?\2\2\u00f0@\3\2\2\2\u00f1\u00f2\7(\2")
        buf.write("\2\u00f2\u00f3\7(\2\2\u00f3B\3\2\2\2\u00f4\u00f5\7~\2")
        buf.write("\2\u00f5\u00f6\7~\2\2\u00f6D\3\2\2\2\u00f7\u00f8\7#\2")
        buf.write("\2\u00f8F\3\2\2\2\u00f9\u00fa\7v\2\2\u00fa\u00fb\7t\2")
        buf.write("\2\u00fb\u00fc\7w\2\2\u00fc\u00fd\7g\2\2\u00fdH\3\2\2")
        buf.write("\2\u00fe\u00ff\7h\2\2\u00ff\u0100\7c\2\2\u0100\u0101\7")
        buf.write("n\2\2\u0101\u0102\7u\2\2\u0102\u0103\7g\2\2\u0103J\3\2")
        buf.write("\2\2\u0104\u0105\7=\2\2\u0105L\3\2\2\2\u0106\u0107\7<")
        buf.write("\2\2\u0107\u0108\7?\2\2\u0108N\3\2\2\2\u0109\u010a\7?")
        buf.write("\2\2\u010aP\3\2\2\2\u010b\u010c\7-\2\2\u010c\u010d\7?")
        buf.write("\2\2\u010dR\3\2\2\2\u010e\u010f\7/\2\2\u010f\u0110\7?")
        buf.write("\2\2\u0110T\3\2\2\2\u0111\u0112\7,\2\2\u0112\u0113\7?")
        buf.write("\2\2\u0113V\3\2\2\2\u0114\u0115\7\61\2\2\u0115\u0116\7")
        buf.write("?\2\2\u0116X\3\2\2\2\u0117\u0118\7\'\2\2\u0118\u0119\7")
        buf.write("?\2\2\u0119Z\3\2\2\2\u011a\u011b\7}\2\2\u011b\\\3\2\2")
        buf.write("\2\u011c\u011d\7\177\2\2\u011d^\3\2\2\2\u011e\u011f\7")
        buf.write("d\2\2\u011f\u0120\7q\2\2\u0120\u0121\7q\2\2\u0121\u0122")
        buf.write("\7n\2\2\u0122\u0123\7g\2\2\u0123\u0124\7c\2\2\u0124\u0125")
        buf.write("\7p\2\2\u0125`\3\2\2\2\u0126\u0127\7d\2\2\u0127\u0128")
        buf.write("\7t\2\2\u0128\u0129\7g\2\2\u0129\u012a\7c\2\2\u012a\u012b")
        buf.write("\7m\2\2\u012bb\3\2\2\2\u012c\u012d\7e\2\2\u012d\u012e")
        buf.write("\7q\2\2\u012e\u012f\7p\2\2\u012f\u0130\7v\2\2\u0130\u0131")
        buf.write("\7k\2\2\u0131\u0132\7p\2\2\u0132\u0133\7w\2\2\u0133\u0134")
        buf.write("\7g\2\2\u0134d\3\2\2\2\u0135\u0136\7t\2\2\u0136\u0137")
        buf.write("\7g\2\2\u0137\u0138\7v\2\2\u0138\u0139\7w\2\2\u0139\u013a")
        buf.write("\7t\2\2\u013a\u013b\7p\2\2\u013bf\3\2\2\2\u013c\u013d")
        buf.write("\7p\2\2\u013d\u013e\7k\2\2\u013e\u013f\7n\2\2\u013fh\3")
        buf.write("\2\2\2\u0140\u0144\t\2\2\2\u0141\u0143\t\3\2\2\u0142\u0141")
        buf.write("\3\2\2\2\u0143\u0146\3\2\2\2\u0144\u0142\3\2\2\2\u0144")
        buf.write("\u0145\3\2\2\2\u0145j\3\2\2\2\u0146\u0144\3\2\2\2\u0147")
        buf.write("\u0171\7\62\2\2\u0148\u014c\t\4\2\2\u0149\u014b\t\5\2")
        buf.write("\2\u014a\u0149\3\2\2\2\u014b\u014e\3\2\2\2\u014c\u014a")
        buf.write("\3\2\2\2\u014c\u014d\3\2\2\2\u014d\u0171\3\2\2\2\u014e")
        buf.write("\u014c\3\2\2\2\u014f\u0150\7\62\2\2\u0150\u0154\7d\2\2")
        buf.write("\u0151\u0152\7\62\2\2\u0152\u0154\7D\2\2\u0153\u014f\3")
        buf.write("\2\2\2\u0153\u0151\3\2\2\2\u0154\u0156\3\2\2\2\u0155\u0157")
        buf.write("\t\6\2\2\u0156\u0155\3\2\2\2\u0157\u0158\3\2\2\2\u0158")
        buf.write("\u0156\3\2\2\2\u0158\u0159\3\2\2\2\u0159\u0171\3\2\2\2")
        buf.write("\u015a\u015b\7\62\2\2\u015b\u015f\7q\2\2\u015c\u015d\7")
        buf.write("\62\2\2\u015d\u015f\7Q\2\2\u015e\u015a\3\2\2\2\u015e\u015c")
        buf.write("\3\2\2\2\u015f\u0161\3\2\2\2\u0160\u0162\t\7\2\2\u0161")
        buf.write("\u0160\3\2\2\2\u0162\u0163\3\2\2\2\u0163\u0161\3\2\2\2")
        buf.write("\u0163\u0164\3\2\2\2\u0164\u0171\3\2\2\2\u0165\u0166\7")
        buf.write("\62\2\2\u0166\u016a\7z\2\2\u0167\u0168\7\62\2\2\u0168")
        buf.write("\u016a\7Z\2\2\u0169\u0165\3\2\2\2\u0169\u0167\3\2\2\2")
        buf.write("\u016a\u016c\3\2\2\2\u016b\u016d\t\b\2\2\u016c\u016b\3")
        buf.write("\2\2\2\u016d\u016e\3\2\2\2\u016e\u016c\3\2\2\2\u016e\u016f")
        buf.write("\3\2\2\2\u016f\u0171\3\2\2\2\u0170\u0147\3\2\2\2\u0170")
        buf.write("\u0148\3\2\2\2\u0170\u0153\3\2\2\2\u0170\u015e\3\2\2\2")
        buf.write("\u0170\u0169\3\2\2\2\u0171l\3\2\2\2\u0172\u0174\t\5\2")
        buf.write("\2\u0173\u0172\3\2\2\2\u0174\u0175\3\2\2\2\u0175\u0173")
        buf.write("\3\2\2\2\u0175\u0176\3\2\2\2\u0176\u0177\3\2\2\2\u0177")
        buf.write("\u017b\7\60\2\2\u0178\u017a\t\5\2\2\u0179\u0178\3\2\2")
        buf.write("\2\u017a\u017d\3\2\2\2\u017b\u0179\3\2\2\2\u017b\u017c")
        buf.write("\3\2\2\2\u017c\u0187\3\2\2\2\u017d\u017b\3\2\2\2\u017e")
        buf.write("\u0180\t\t\2\2\u017f\u0181\t\n\2\2\u0180\u017f\3\2\2\2")
        buf.write("\u0180\u0181\3\2\2\2\u0181\u0183\3\2\2\2\u0182\u0184\t")
        buf.write("\5\2\2\u0183\u0182\3\2\2\2\u0184\u0185\3\2\2\2\u0185\u0183")
        buf.write("\3\2\2\2\u0185\u0186\3\2\2\2\u0186\u0188\3\2\2\2\u0187")
        buf.write("\u017e\3\2\2\2\u0187\u0188\3\2\2\2\u0188n\3\2\2\2\u0189")
        buf.write("\u018e\7$\2\2\u018a\u018d\n\13\2\2\u018b\u018d\5q9\2\u018c")
        buf.write("\u018a\3\2\2\2\u018c\u018b\3\2\2\2\u018d\u0190\3\2\2\2")
        buf.write("\u018e\u018c\3\2\2\2\u018e\u018f\3\2\2\2\u018f\u0191\3")
        buf.write("\2\2\2\u0190\u018e\3\2\2\2\u0191\u0192\7$\2\2\u0192p\3")
        buf.write("\2\2\2\u0193\u0194\7^\2\2\u0194\u0195\t\f\2\2\u0195r\3")
        buf.write("\2\2\2\u0196\u0198\t\r\2\2\u0197\u0196\3\2\2\2\u0198\u0199")
        buf.write("\3\2\2\2\u0199\u0197\3\2\2\2\u0199\u019a\3\2\2\2\u019a")
        buf.write("\u019b\3\2\2\2\u019b\u019c\b:\2\2\u019ct\3\2\2\2\u019d")
        buf.write("\u019e\7\f\2\2\u019ev\3\2\2\2\u019f\u01a0\7\61\2\2\u01a0")
        buf.write("\u01a1\7\61\2\2\u01a1\u01a5\3\2\2\2\u01a2\u01a4\n\16\2")
        buf.write("\2\u01a3\u01a2\3\2\2\2\u01a4\u01a7\3\2\2\2\u01a5\u01a3")
        buf.write("\3\2\2\2\u01a5\u01a6\3\2\2\2\u01a6\u01a8\3\2\2\2\u01a7")
        buf.write("\u01a5\3\2\2\2\u01a8\u01a9\b<\2\2\u01a9x\3\2\2\2\u01aa")
        buf.write("\u01ab\7\61\2\2\u01ab\u01ac\7,\2\2\u01ac\u01b0\3\2\2\2")
        buf.write("\u01ad\u01af\13\2\2\2\u01ae\u01ad\3\2\2\2\u01af\u01b2")
        buf.write("\3\2\2\2\u01b0\u01b1\3\2\2\2\u01b0\u01ae\3\2\2\2\u01b1")
        buf.write("\u01b3\3\2\2\2\u01b2\u01b0\3\2\2\2\u01b3\u01b4\7,\2\2")
        buf.write("\u01b4\u01bc\7\61\2\2\u01b5\u01b6\7,\2\2\u01b6\u01b8\7")
        buf.write("\61\2\2\u01b7\u01b5\3\2\2\2\u01b8\u01b9\3\2\2\2\u01b9")
        buf.write("\u01b7\3\2\2\2\u01b9\u01ba\3\2\2\2\u01ba\u01bc\3\2\2\2")
        buf.write("\u01bb\u01aa\3\2\2\2\u01bb\u01b7\3\2\2\2\u01bc\u01bd\3")
        buf.write("\2\2\2\u01bd\u01be\b=\2\2\u01bez\3\2\2\2\u01bf\u01c4\7")
        buf.write("$\2\2\u01c0\u01c3\n\13\2\2\u01c1\u01c3\5q9\2\u01c2\u01c0")
        buf.write("\3\2\2\2\u01c2\u01c1\3\2\2\2\u01c3\u01c6\3\2\2\2\u01c4")
        buf.write("\u01c2\3\2\2\2\u01c4\u01c5\3\2\2\2\u01c5\u01c7\3\2\2\2")
        buf.write("\u01c6\u01c4\3\2\2\2\u01c7\u01c8\b>\3\2\u01c8|\3\2\2\2")
        buf.write("\u01c9\u01ce\7$\2\2\u01ca\u01cd\n\17\2\2\u01cb\u01cd\5")
        buf.write("q9\2\u01cc\u01ca\3\2\2\2\u01cc\u01cb\3\2\2\2\u01cd\u01d0")
        buf.write("\3\2\2\2\u01ce\u01cc\3\2\2\2\u01ce\u01cf\3\2\2\2\u01cf")
        buf.write("\u01d1\3\2\2\2\u01d0\u01ce\3\2\2\2\u01d1\u01d2\7^\2\2")
        buf.write("\u01d2\u01d3\13\2\2\2\u01d3\u01d4\b?\4\2\u01d4~\3\2\2")
        buf.write("\2\u01d5\u01d6\13\2\2\2\u01d6\u01d7\b@\5\2\u01d7\u0080")
        buf.write("\3\2\2\2\34\2\u0144\u014c\u0153\u0158\u015e\u0163\u0169")
        buf.write("\u016e\u0170\u0175\u017b\u0180\u0185\u0187\u018c\u018e")
        buf.write("\u0199\u01a5\u01b0\u01b9\u01bb\u01c2\u01c4\u01cc\u01ce")
        buf.write("\6\b\2\2\3>\2\3?\3\3@\4")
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
    SEMI = 37
    COLON_ASSIGN = 38
    ASSIGN = 39
    ADD_ASSIGN = 40
    SUB_ASSIGN = 41
    MUL_ASSIGN = 42
    DIV_ASSIGN = 43
    MOD_ASSIGN = 44
    LEFT_BRACE = 45
    RIGHT_BRACE = 46
    BOOL = 47
    BREAK = 48
    CONTINUE = 49
    RETURN = 50
    NIL = 51
    ID = 52
    INTLIT = 53
    FLOATLIT = 54
    STRINGLIT = 55
    WS = 56
    NL = 57
    COMMENT = 58
    BLOCK_COMMENT = 59
    UNCLOSE_STRING = 60
    ILLEGAL_ESCAPE = 61
    ERROR_CHAR = 62

    channelNames = [ u"DEFAULT_TOKEN_CHANNEL", u"HIDDEN" ]

    modeNames = [ "DEFAULT_MODE" ]

    literalNames = [ "<INVALID>",
            "'var'", "','", "':'", "'const'", "'func'", "'('", "')'", "'type'", 
            "'struct'", "'interface'", "'int'", "'float'", "'string'", "'.'", 
            "'['", "']'", "'if'", "'else'", "'for'", "'range'", "'+'", "'-'", 
            "'*'", "'/'", "'%'", "'=='", "'!='", "'<'", "'<='", "'>'", "'>='", 
            "'&&'", "'||'", "'!'", "'true'", "'false'", "';'", "':='", "'='", 
            "'+='", "'-='", "'*='", "'/='", "'%='", "'{'", "'}'", "'boolean'", 
            "'break'", "'continue'", "'return'", "'nil'", "'\n'" ]

    symbolicNames = [ "<INVALID>",
            "SEMI", "COLON_ASSIGN", "ASSIGN", "ADD_ASSIGN", "SUB_ASSIGN", 
            "MUL_ASSIGN", "DIV_ASSIGN", "MOD_ASSIGN", "LEFT_BRACE", "RIGHT_BRACE", 
            "BOOL", "BREAK", "CONTINUE", "RETURN", "NIL", "ID", "INTLIT", 
            "FLOATLIT", "STRINGLIT", "WS", "NL", "COMMENT", "BLOCK_COMMENT", 
            "UNCLOSE_STRING", "ILLEGAL_ESCAPE", "ERROR_CHAR" ]

    ruleNames = [ "T__0", "T__1", "T__2", "T__3", "T__4", "T__5", "T__6", 
                  "T__7", "T__8", "T__9", "T__10", "T__11", "T__12", "T__13", 
                  "T__14", "T__15", "T__16", "T__17", "T__18", "T__19", 
                  "T__20", "T__21", "T__22", "T__23", "T__24", "T__25", 
                  "T__26", "T__27", "T__28", "T__29", "T__30", "T__31", 
                  "T__32", "T__33", "T__34", "T__35", "SEMI", "COLON_ASSIGN", 
                  "ASSIGN", "ADD_ASSIGN", "SUB_ASSIGN", "MUL_ASSIGN", "DIV_ASSIGN", 
                  "MOD_ASSIGN", "LEFT_BRACE", "RIGHT_BRACE", "BOOL", "BREAK", 
                  "CONTINUE", "RETURN", "NIL", "ID", "INTLIT", "FLOATLIT", 
                  "STRINGLIT", "ESCAPE_SEQUENCE", "WS", "NL", "COMMENT", 
                  "BLOCK_COMMENT", "UNCLOSE_STRING", "ILLEGAL_ESCAPE", "ERROR_CHAR" ]

    grammarFileName = "MiniGo.g4"

    def __init__(self, input=None, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.2")
        self._interp = LexerATNSimulator(self, self.atn, self.decisionsToDFA, PredictionContextCache())
        self._actions = None
        self._predicates = None


    #def __init__(self, *args, **kwargs):
    #    super().__init__(*args, **kwargs)
     #   self.prev_token = None

    def emit(self):
        tk = self.type

        if hasattr(self, 'prev_token'):
            #print(f"Token: {self.type}, Text: {self.text}, prev_token: {self.prev_token}")
            if tk == self.NL:
                if self.prev_token in {self.ID, self.INTLIT, self.FLOATLIT, self.STRINGLIT, self.RIGHT_BRACE, self.BOOL, self.NIL, self.RETURN, self.CONTINUE, self.BREAK}:
                    self.type = self.SEMI
                    self.text = ';'
                else: 
                    self._input.seek(self._input.index) 
                    return self.nextToken()
                
        
        if self.type == self.NL: 
            index = self._input.index
            self._input.seek(index) 
            return self.nextToken() 

        self.prev_token = tk


        if tk == self.UNCLOSE_STRING:
            result = super().emit()
            raise UncloseString(result.text)
        elif tk == self.ILLEGAL_ESCAPE:
            result = super().emit()
            raise IllegalEscape(result.text)
        elif tk == self.ERROR_CHAR :
            result = super().emit()
            raise ErrorToken(result.text)
        else:
            return super().emit()


    def action(self, localctx:RuleContext, ruleIndex:int, actionIndex:int):
        if self._actions is None:
            actions = dict()
            actions[60] = self.UNCLOSE_STRING_action 
            actions[61] = self.ILLEGAL_ESCAPE_action 
            actions[62] = self.ERROR_CHAR_action 
            self._actions = actions
        action = self._actions.get(ruleIndex, None)
        if action is not None:
            action(localctx, actionIndex)
        else:
            raise Exception("No registered action for:" + str(ruleIndex))


    def UNCLOSE_STRING_action(self, localctx:RuleContext , actionIndex:int):
        if actionIndex == 0:
            raise UncloseString(self.text)
     

    def ILLEGAL_ESCAPE_action(self, localctx:RuleContext , actionIndex:int):
        if actionIndex == 1:
            raise IllegalEscape(self.text)
     

    def ERROR_CHAR_action(self, localctx:RuleContext , actionIndex:int):
        if actionIndex == 2:
            raise ErrorToken(self.text)
     


