# Generated from main/minigo/parser/MiniGo.g4 by ANTLR 4.9.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO


def serializedATN():
    with StringIO() as buf:
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\3B")
        buf.write("\u0249\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\4\6\t\6\4\7\t\7")
        buf.write("\4\b\t\b\4\t\t\t\4\n\t\n\4\13\t\13\4\f\t\f\4\r\t\r\4\16")
        buf.write("\t\16\4\17\t\17\4\20\t\20\4\21\t\21\4\22\t\22\4\23\t\23")
        buf.write("\4\24\t\24\4\25\t\25\4\26\t\26\4\27\t\27\4\30\t\30\4\31")
        buf.write("\t\31\4\32\t\32\4\33\t\33\4\34\t\34\4\35\t\35\4\36\t\36")
        buf.write("\4\37\t\37\4 \t \4!\t!\4\"\t\"\4#\t#\4$\t$\4%\t%\4&\t")
        buf.write("&\4\'\t\'\4(\t(\4)\t)\4*\t*\4+\t+\4,\t,\4-\t-\4.\t.\4")
        buf.write("/\t/\4\60\t\60\4\61\t\61\4\62\t\62\4\63\t\63\4\64\t\64")
        buf.write("\4\65\t\65\4\66\t\66\4\67\t\67\48\t8\49\t9\4:\t:\3\2\6")
        buf.write("\2v\n\2\r\2\16\2w\3\2\3\2\3\3\3\3\3\3\3\3\3\3\3\3\5\3")
        buf.write("\u0082\n\3\3\4\3\4\5\4\u0086\n\4\3\4\5\4\u0089\n\4\3\5")
        buf.write("\3\5\3\5\3\5\3\5\5\5\u0090\n\5\3\6\3\6\3\6\3\6\3\6\3\7")
        buf.write("\3\7\3\7\5\7\u009a\n\7\3\7\3\7\3\7\5\7\u009f\n\7\3\b\3")
        buf.write("\b\3\b\3\b\3\t\3\t\3\t\3\t\7\t\u00a9\n\t\f\t\16\t\u00ac")
        buf.write("\13\t\3\t\3\t\3\n\3\n\3\n\3\n\3\n\7\n\u00b5\n\n\f\n\16")
        buf.write("\n\u00b8\13\n\3\n\3\n\5\n\u00bc\n\n\3\n\3\n\3\13\3\13")
        buf.write("\3\13\3\13\3\13\7\13\u00c5\n\13\f\13\16\13\u00c8\13\13")
        buf.write("\3\13\7\13\u00cb\n\13\f\13\16\13\u00ce\13\13\3\13\3\13")
        buf.write("\5\13\u00d2\n\13\3\f\3\f\3\f\5\f\u00d7\n\f\3\r\3\r\5\r")
        buf.write("\u00db\n\r\3\16\3\16\3\16\3\16\3\16\7\16\u00e2\n\16\f")
        buf.write("\16\16\16\u00e5\13\16\3\16\3\16\5\16\u00e9\n\16\3\17\3")
        buf.write("\17\3\17\5\17\u00ee\n\17\3\17\3\17\5\17\u00f2\n\17\3\17")
        buf.write("\5\17\u00f5\n\17\3\20\3\20\3\21\3\21\3\22\3\22\3\23\3")
        buf.write("\23\3\23\3\23\5\23\u0101\n\23\3\23\3\23\5\23\u0105\n\23")
        buf.write("\3\23\3\23\3\24\3\24\3\24\3\24\3\24\3\24\3\24\3\24\5\24")
        buf.write("\u0111\n\24\3\24\3\24\5\24\u0115\n\24\3\24\3\24\3\25\3")
        buf.write("\25\3\25\7\25\u011c\n\25\f\25\16\25\u011f\13\25\3\26\3")
        buf.write("\26\3\26\3\27\3\27\3\27\7\27\u0127\n\27\f\27\16\27\u012a")
        buf.write("\13\27\3\30\3\30\3\30\3\30\3\30\3\30\3\30\5\30\u0133\n")
        buf.write("\30\3\31\3\31\3\32\3\32\3\33\3\33\3\34\3\34\3\35\3\35")
        buf.write("\3\36\3\36\3\37\3\37\3\37\3\37\6\37\u0145\n\37\r\37\16")
        buf.write("\37\u0146\3\37\3\37\3 \3 \3 \6 \u014e\n \r \16 \u014f")
        buf.write("\3!\3!\3!\3\"\3\"\3\"\3\"\3\"\3\"\3\"\3\"\3\"\3\"\3\"")
        buf.write("\3\"\3\"\3\"\5\"\u0163\n\"\3#\3#\3#\3#\6#\u0169\n#\r#")
        buf.write("\16#\u016a\3#\3#\3#\3$\3$\3$\3$\7$\u0174\n$\f$\16$\u0177")
        buf.write("\13$\3$\3$\3$\3$\7$\u017d\n$\f$\16$\u0180\13$\5$\u0182")
        buf.write("\n$\3$\3$\3%\3%\7%\u0188\n%\f%\16%\u018b\13%\3%\3%\5%")
        buf.write("\u018f\n%\3&\3&\3&\3&\3&\3&\3&\3&\3&\3&\5&\u019b\n&\3")
        buf.write("\'\3\'\3\'\3\'\5\'\u01a1\n\'\3(\3(\3(\5(\u01a6\n(\3)\3")
        buf.write(")\3)\3)\3)\3)\3)\5)\u01af\n)\3*\3*\3+\3+\3+\3+\5+\u01b7")
        buf.write("\n+\3+\5+\u01ba\n+\3,\3,\3,\3-\3-\3-\3-\3-\3-\3-\3.\3")
        buf.write(".\5.\u01c8\n.\3/\3/\3/\3/\3/\3/\3/\3/\3\60\3\60\5\60\u01d4")
        buf.write("\n\60\3\61\3\61\5\61\u01d8\n\61\3\62\3\62\5\62\u01dc\n")
        buf.write("\62\3\62\5\62\u01df\n\62\3\63\3\63\3\63\5\63\u01e4\n\63")
        buf.write("\3\63\3\63\5\63\u01e8\n\63\3\64\3\64\3\64\3\64\5\64\u01ee")
        buf.write("\n\64\3\65\3\65\3\65\3\65\3\65\3\65\3\65\3\65\3\65\3\65")
        buf.write("\3\65\5\65\u01fb\n\65\3\66\5\66\u01fe\n\66\3\66\3\66\5")
        buf.write("\66\u0202\n\66\3\66\3\66\3\66\3\66\3\66\5\66\u0209\n\66")
        buf.write("\3\67\3\67\3\67\3\67\3\67\5\67\u0210\n\67\3\67\3\67\5")
        buf.write("\67\u0214\n\67\38\38\38\38\38\38\38\38\58\u021e\n8\39")
        buf.write("\39\39\39\39\39\39\39\39\39\39\39\39\39\59\u022e\n9\3")
        buf.write("9\39\39\39\39\39\39\39\39\39\39\39\79\u023c\n9\f9\169")
        buf.write("\u023f\139\3:\3:\3:\7:\u0244\n:\f:\16:\u0247\13:\3:\2")
        buf.write("\3p;\2\4\6\b\n\f\16\20\22\24\26\30\32\34\36 \"$&(*,.\60")
        buf.write("\62\64\668:<>@BDFHJLNPRTVXZ\\^`bdfhjlnpr\2\b\4\2\36\36")
        buf.write("\66\66\3\2-\62\3\2!#\3\2\37 \3\2$)\3\2*+\2\u0275\2u\3")
        buf.write("\2\2\2\4\u0081\3\2\2\2\6\u0085\3\2\2\2\b\u008a\3\2\2\2")
        buf.write("\n\u0091\3\2\2\2\f\u0096\3\2\2\2\16\u00a0\3\2\2\2\20\u00a4")
        buf.write("\3\2\2\2\22\u00af\3\2\2\2\24\u00bf\3\2\2\2\26\u00d3\3")
        buf.write("\2\2\2\30\u00d8\3\2\2\2\32\u00dc\3\2\2\2\34\u00ea\3\2")
        buf.write("\2\2\36\u00f6\3\2\2\2 \u00f8\3\2\2\2\"\u00fa\3\2\2\2$")
        buf.write("\u00fc\3\2\2\2&\u0108\3\2\2\2(\u0118\3\2\2\2*\u0120\3")
        buf.write("\2\2\2,\u0123\3\2\2\2.\u0132\3\2\2\2\60\u0134\3\2\2\2")
        buf.write("\62\u0136\3\2\2\2\64\u0138\3\2\2\2\66\u013a\3\2\2\28\u013c")
        buf.write("\3\2\2\2:\u013e\3\2\2\2<\u0144\3\2\2\2>\u014d\3\2\2\2")
        buf.write("@\u0151\3\2\2\2B\u0162\3\2\2\2D\u0168\3\2\2\2F\u016f\3")
        buf.write("\2\2\2H\u0185\3\2\2\2J\u019a\3\2\2\2L\u019c\3\2\2\2N\u01a5")
        buf.write("\3\2\2\2P\u01a7\3\2\2\2R\u01b0\3\2\2\2T\u01b2\3\2\2\2")
        buf.write("V\u01bb\3\2\2\2X\u01be\3\2\2\2Z\u01c7\3\2\2\2\\\u01c9")
        buf.write("\3\2\2\2^\u01d1\3\2\2\2`\u01d5\3\2\2\2b\u01d9\3\2\2\2")
        buf.write("d\u01e0\3\2\2\2f\u01e9\3\2\2\2h\u01fa\3\2\2\2j\u0208\3")
        buf.write("\2\2\2l\u020a\3\2\2\2n\u021d\3\2\2\2p\u022d\3\2\2\2r\u0240")
        buf.write("\3\2\2\2tv\5\4\3\2ut\3\2\2\2vw\3\2\2\2wu\3\2\2\2wx\3\2")
        buf.write("\2\2xy\3\2\2\2yz\7\2\2\3z\3\3\2\2\2{\u0082\5\6\4\2|\u0082")
        buf.write("\5\f\7\2}\u0082\5\24\13\2~\u0082\5\32\16\2\177\u0082\5")
        buf.write("$\23\2\u0080\u0082\5&\24\2\u0081{\3\2\2\2\u0081|\3\2\2")
        buf.write("\2\u0081}\3\2\2\2\u0081~\3\2\2\2\u0081\177\3\2\2\2\u0081")
        buf.write("\u0080\3\2\2\2\u0082\5\3\2\2\2\u0083\u0086\5\b\5\2\u0084")
        buf.write("\u0086\5\n\6\2\u0085\u0083\3\2\2\2\u0085\u0084\3\2\2\2")
        buf.write("\u0086\u0088\3\2\2\2\u0087\u0089\7=\2\2\u0088\u0087\3")
        buf.write("\2\2\2\u0088\u0089\3\2\2\2\u0089\7\3\2\2\2\u008a\u008b")
        buf.write("\7\3\2\2\u008b\u008c\7\36\2\2\u008c\u008f\5.\30\2\u008d")
        buf.write("\u008e\7\63\2\2\u008e\u0090\5p9\2\u008f\u008d\3\2\2\2")
        buf.write("\u008f\u0090\3\2\2\2\u0090\t\3\2\2\2\u0091\u0092\7\3\2")
        buf.write("\2\u0092\u0093\7\36\2\2\u0093\u0094\7\63\2\2\u0094\u0095")
        buf.write("\5p9\2\u0095\13\3\2\2\2\u0096\u0097\7\4\2\2\u0097\u0099")
        buf.write("\7\36\2\2\u0098\u009a\5.\30\2\u0099\u0098\3\2\2\2\u0099")
        buf.write("\u009a\3\2\2\2\u009a\u009b\3\2\2\2\u009b\u009c\7\63\2")
        buf.write("\2\u009c\u009e\5p9\2\u009d\u009f\7=\2\2\u009e\u009d\3")
        buf.write("\2\2\2\u009e\u009f\3\2\2\2\u009f\r\3\2\2\2\u00a0\u00a1")
        buf.write("\7\36\2\2\u00a1\u00a2\7\5\2\2\u00a2\u00a3\5p9\2\u00a3")
        buf.write("\17\3\2\2\2\u00a4\u00a5\7;\2\2\u00a5\u00aa\5p9\2\u00a6")
        buf.write("\u00a7\7\6\2\2\u00a7\u00a9\5p9\2\u00a8\u00a6\3\2\2\2\u00a9")
        buf.write("\u00ac\3\2\2\2\u00aa\u00a8\3\2\2\2\u00aa\u00ab\3\2\2\2")
        buf.write("\u00ab\u00ad\3\2\2\2\u00ac\u00aa\3\2\2\2\u00ad\u00ae\7")
        buf.write("<\2\2\u00ae\21\3\2\2\2\u00af\u00b0\7\36\2\2\u00b0\u00bb")
        buf.write("\7;\2\2\u00b1\u00b2\5\16\b\2\u00b2\u00b3\7\6\2\2\u00b3")
        buf.write("\u00b5\3\2\2\2\u00b4\u00b1\3\2\2\2\u00b5\u00b8\3\2\2\2")
        buf.write("\u00b6\u00b4\3\2\2\2\u00b6\u00b7\3\2\2\2\u00b7\u00b9\3")
        buf.write("\2\2\2\u00b8\u00b6\3\2\2\2\u00b9\u00bc\5\16\b\2\u00ba")
        buf.write("\u00bc\3\2\2\2\u00bb\u00b6\3\2\2\2\u00bb\u00ba\3\2\2\2")
        buf.write("\u00bc\u00bd\3\2\2\2\u00bd\u00be\7<\2\2\u00be\23\3\2\2")
        buf.write("\2\u00bf\u00c0\7\7\2\2\u00c0\u00c1\7\36\2\2\u00c1\u00c2")
        buf.write("\7\b\2\2\u00c2\u00c6\7;\2\2\u00c3\u00c5\5\26\f\2\u00c4")
        buf.write("\u00c3\3\2\2\2\u00c5\u00c8\3\2\2\2\u00c6\u00c4\3\2\2\2")
        buf.write("\u00c6\u00c7\3\2\2\2\u00c7\u00cc\3\2\2\2\u00c8\u00c6\3")
        buf.write("\2\2\2\u00c9\u00cb\5\30\r\2\u00ca\u00c9\3\2\2\2\u00cb")
        buf.write("\u00ce\3\2\2\2\u00cc\u00ca\3\2\2\2\u00cc\u00cd\3\2\2\2")
        buf.write("\u00cd\u00cf\3\2\2\2\u00ce\u00cc\3\2\2\2\u00cf\u00d1\7")
        buf.write("<\2\2\u00d0\u00d2\7=\2\2\u00d1\u00d0\3\2\2\2\u00d1\u00d2")
        buf.write("\3\2\2\2\u00d2\25\3\2\2\2\u00d3\u00d4\7\36\2\2\u00d4\u00d6")
        buf.write("\5.\30\2\u00d5\u00d7\7=\2\2\u00d6\u00d5\3\2\2\2\u00d6")
        buf.write("\u00d7\3\2\2\2\u00d7\27\3\2\2\2\u00d8\u00da\5&\24\2\u00d9")
        buf.write("\u00db\7=\2\2\u00da\u00d9\3\2\2\2\u00da\u00db\3\2\2\2")
        buf.write("\u00db\31\3\2\2\2\u00dc\u00dd\7\7\2\2\u00dd\u00de\7\36")
        buf.write("\2\2\u00de\u00df\7\t\2\2\u00df\u00e3\7;\2\2\u00e0\u00e2")
        buf.write("\5\34\17\2\u00e1\u00e0\3\2\2\2\u00e2\u00e5\3\2\2\2\u00e3")
        buf.write("\u00e1\3\2\2\2\u00e3\u00e4\3\2\2\2\u00e4\u00e6\3\2\2\2")
        buf.write("\u00e5\u00e3\3\2\2\2\u00e6\u00e8\7<\2\2\u00e7\u00e9\7")
        buf.write("=\2\2\u00e8\u00e7\3\2\2\2\u00e8\u00e9\3\2\2\2\u00e9\33")
        buf.write("\3\2\2\2\u00ea\u00eb\7\36\2\2\u00eb\u00ed\7\n\2\2\u00ec")
        buf.write("\u00ee\5(\25\2\u00ed\u00ec\3\2\2\2\u00ed\u00ee\3\2\2\2")
        buf.write("\u00ee\u00ef\3\2\2\2\u00ef\u00f1\7\13\2\2\u00f0\u00f2")
        buf.write("\5.\30\2\u00f1\u00f0\3\2\2\2\u00f1\u00f2\3\2\2\2\u00f2")
        buf.write("\u00f4\3\2\2\2\u00f3\u00f5\7=\2\2\u00f4\u00f3\3\2\2\2")
        buf.write("\u00f4\u00f5\3\2\2\2\u00f5\35\3\2\2\2\u00f6\u00f7\7\36")
        buf.write("\2\2\u00f7\37\3\2\2\2\u00f8\u00f9\7\36\2\2\u00f9!\3\2")
        buf.write("\2\2\u00fa\u00fb\7\36\2\2\u00fb#\3\2\2\2\u00fc\u00fd\7")
        buf.write("\f\2\2\u00fd\u00fe\5\36\20\2\u00fe\u0100\7\n\2\2\u00ff")
        buf.write("\u0101\5(\25\2\u0100\u00ff\3\2\2\2\u0100\u0101\3\2\2\2")
        buf.write("\u0101\u0102\3\2\2\2\u0102\u0104\7\13\2\2\u0103\u0105")
        buf.write("\5.\30\2\u0104\u0103\3\2\2\2\u0104\u0105\3\2\2\2\u0105")
        buf.write("\u0106\3\2\2\2\u0106\u0107\5H%\2\u0107%\3\2\2\2\u0108")
        buf.write("\u0109\7\f\2\2\u0109\u010a\7\n\2\2\u010a\u010b\5 \21\2")
        buf.write("\u010b\u010c\5\"\22\2\u010c\u010d\7\13\2\2\u010d\u010e")
        buf.write("\5\36\20\2\u010e\u0110\7\n\2\2\u010f\u0111\5(\25\2\u0110")
        buf.write("\u010f\3\2\2\2\u0110\u0111\3\2\2\2\u0111\u0112\3\2\2\2")
        buf.write("\u0112\u0114\7\13\2\2\u0113\u0115\5.\30\2\u0114\u0113")
        buf.write("\3\2\2\2\u0114\u0115\3\2\2\2\u0115\u0116\3\2\2\2\u0116")
        buf.write("\u0117\5H%\2\u0117\'\3\2\2\2\u0118\u011d\5*\26\2\u0119")
        buf.write("\u011a\7\6\2\2\u011a\u011c\5*\26\2\u011b\u0119\3\2\2\2")
        buf.write("\u011c\u011f\3\2\2\2\u011d\u011b\3\2\2\2\u011d\u011e\3")
        buf.write("\2\2\2\u011e)\3\2\2\2\u011f\u011d\3\2\2\2\u0120\u0121")
        buf.write("\5,\27\2\u0121\u0122\5.\30\2\u0122+\3\2\2\2\u0123\u0128")
        buf.write("\7\36\2\2\u0124\u0125\7\6\2\2\u0125\u0127\7\36\2\2\u0126")
        buf.write("\u0124\3\2\2\2\u0127\u012a\3\2\2\2\u0128\u0126\3\2\2\2")
        buf.write("\u0128\u0129\3\2\2\2\u0129-\3\2\2\2\u012a\u0128\3\2\2")
        buf.write("\2\u012b\u0133\5\60\31\2\u012c\u0133\5\62\32\2\u012d\u0133")
        buf.write("\5\64\33\2\u012e\u0133\5\66\34\2\u012f\u0133\58\35\2\u0130")
        buf.write("\u0133\5<\37\2\u0131\u0133\7\36\2\2\u0132\u012b\3\2\2")
        buf.write("\2\u0132\u012c\3\2\2\2\u0132\u012d\3\2\2\2\u0132\u012e")
        buf.write("\3\2\2\2\u0132\u012f\3\2\2\2\u0132\u0130\3\2\2\2\u0132")
        buf.write("\u0131\3\2\2\2\u0133/\3\2\2\2\u0134\u0135\7\r\2\2\u0135")
        buf.write("\61\3\2\2\2\u0136\u0137\7\16\2\2\u0137\63\3\2\2\2\u0138")
        buf.write("\u0139\7\33\2\2\u0139\65\3\2\2\2\u013a\u013b\7\17\2\2")
        buf.write("\u013b\67\3\2\2\2\u013c\u013d\7\20\2\2\u013d9\3\2\2\2")
        buf.write("\u013e\u013f\t\2\2\2\u013f;\3\2\2\2\u0140\u0141\7\21\2")
        buf.write("\2\u0141\u0142\5:\36\2\u0142\u0143\7\22\2\2\u0143\u0145")
        buf.write("\3\2\2\2\u0144\u0140\3\2\2\2\u0145\u0146\3\2\2\2\u0146")
        buf.write("\u0144\3\2\2\2\u0146\u0147\3\2\2\2\u0147\u0148\3\2\2\2")
        buf.write("\u0148\u0149\5.\30\2\u0149=\3\2\2\2\u014a\u014b\7\21\2")
        buf.write("\2\u014b\u014c\7\66\2\2\u014c\u014e\7\22\2\2\u014d\u014a")
        buf.write("\3\2\2\2\u014e\u014f\3\2\2\2\u014f\u014d\3\2\2\2\u014f")
        buf.write("\u0150\3\2\2\2\u0150?\3\2\2\2\u0151\u0152\5B\"\2\u0152")
        buf.write("\u0153\5> \2\u0153A\3\2\2\2\u0154\u0155\7\n\2\2\u0155")
        buf.write("\u0156\5p9\2\u0156\u0157\7\13\2\2\u0157\u0163\3\2\2\2")
        buf.write("\u0158\u0163\7\36\2\2\u0159\u0163\5d\63\2\u015a\u015b")
        buf.write("\7\n\2\2\u015b\u015c\5f\64\2\u015c\u015d\7\13\2\2\u015d")
        buf.write("\u0163\3\2\2\2\u015e\u015f\7\n\2\2\u015f\u0160\5l\67\2")
        buf.write("\u0160\u0161\7\13\2\2\u0161\u0163\3\2\2\2\u0162\u0154")
        buf.write("\3\2\2\2\u0162\u0158\3\2\2\2\u0162\u0159\3\2\2\2\u0162")
        buf.write("\u015a\3\2\2\2\u0162\u015e\3\2\2\2\u0163C\3\2\2\2\u0164")
        buf.write("\u0165\7\21\2\2\u0165\u0166\5:\36\2\u0166\u0167\7\22\2")
        buf.write("\2\u0167\u0169\3\2\2\2\u0168\u0164\3\2\2\2\u0169\u016a")
        buf.write("\3\2\2\2\u016a\u0168\3\2\2\2\u016a\u016b\3\2\2\2\u016b")
        buf.write("\u016c\3\2\2\2\u016c\u016d\5.\30\2\u016d\u016e\5F$\2\u016e")
        buf.write("E\3\2\2\2\u016f\u0181\7;\2\2\u0170\u0171\5F$\2\u0171\u0172")
        buf.write("\7\6\2\2\u0172\u0174\3\2\2\2\u0173\u0170\3\2\2\2\u0174")
        buf.write("\u0177\3\2\2\2\u0175\u0173\3\2\2\2\u0175\u0176\3\2\2\2")
        buf.write("\u0176\u0178\3\2\2\2\u0177\u0175\3\2\2\2\u0178\u0182\5")
        buf.write("F$\2\u0179\u017e\5p9\2\u017a\u017b\7\6\2\2\u017b\u017d")
        buf.write("\5p9\2\u017c\u017a\3\2\2\2\u017d\u0180\3\2\2\2\u017e\u017c")
        buf.write("\3\2\2\2\u017e\u017f\3\2\2\2\u017f\u0182\3\2\2\2\u0180")
        buf.write("\u017e\3\2\2\2\u0181\u0175\3\2\2\2\u0181\u0179\3\2\2\2")
        buf.write("\u0182\u0183\3\2\2\2\u0183\u0184\7<\2\2\u0184G\3\2\2\2")
        buf.write("\u0185\u0189\7;\2\2\u0186\u0188\5J&\2\u0187\u0186\3\2")
        buf.write("\2\2\u0188\u018b\3\2\2\2\u0189\u0187\3\2\2\2\u0189\u018a")
        buf.write("\3\2\2\2\u018a\u018c\3\2\2\2\u018b\u0189\3\2\2\2\u018c")
        buf.write("\u018e\7<\2\2\u018d\u018f\7=\2\2\u018e\u018d\3\2\2\2\u018e")
        buf.write("\u018f\3\2\2\2\u018fI\3\2\2\2\u0190\u019b\5H%\2\u0191")
        buf.write("\u019b\5\4\3\2\u0192\u019b\5L\'\2\u0193\u019b\5P)\2\u0194")
        buf.write("\u019b\5T+\2\u0195\u019b\5^\60\2\u0196\u019b\5`\61\2\u0197")
        buf.write("\u019b\5b\62\2\u0198\u019b\5l\67\2\u0199\u019b\5d\63\2")
        buf.write("\u019a\u0190\3\2\2\2\u019a\u0191\3\2\2\2\u019a\u0192\3")
        buf.write("\2\2\2\u019a\u0193\3\2\2\2\u019a\u0194\3\2\2\2\u019a\u0195")
        buf.write("\3\2\2\2\u019a\u0196\3\2\2\2\u019a\u0197\3\2\2\2\u019a")
        buf.write("\u0198\3\2\2\2\u019a\u0199\3\2\2\2\u019bK\3\2\2\2\u019c")
        buf.write("\u019d\5N(\2\u019d\u019e\t\3\2\2\u019e\u01a0\5p9\2\u019f")
        buf.write("\u01a1\7=\2\2\u01a0\u019f\3\2\2\2\u01a0\u01a1\3\2\2\2")
        buf.write("\u01a1M\3\2\2\2\u01a2\u01a6\7\36\2\2\u01a3\u01a6\5@!\2")
        buf.write("\u01a4\u01a6\5f\64\2\u01a5\u01a2\3\2\2\2\u01a5\u01a3\3")
        buf.write("\2\2\2\u01a5\u01a4\3\2\2\2\u01a6O\3\2\2\2\u01a7\u01a8")
        buf.write("\7\23\2\2\u01a8\u01a9\7\n\2\2\u01a9\u01aa\5p9\2\u01aa")
        buf.write("\u01ab\7\13\2\2\u01ab\u01ae\5R*\2\u01ac\u01ad\7\24\2\2")
        buf.write("\u01ad\u01af\5J&\2\u01ae\u01ac\3\2\2\2\u01ae\u01af\3\2")
        buf.write("\2\2\u01afQ\3\2\2\2\u01b0\u01b1\5J&\2\u01b1S\3\2\2\2\u01b2")
        buf.write("\u01b6\7\25\2\2\u01b3\u01b7\5V,\2\u01b4\u01b7\5X-\2\u01b5")
        buf.write("\u01b7\5\\/\2\u01b6\u01b3\3\2\2\2\u01b6\u01b4\3\2\2\2")
        buf.write("\u01b6\u01b5\3\2\2\2\u01b7\u01b9\3\2\2\2\u01b8\u01ba\7")
        buf.write("=\2\2\u01b9\u01b8\3\2\2\2\u01b9\u01ba\3\2\2\2\u01baU\3")
        buf.write("\2\2\2\u01bb\u01bc\5p9\2\u01bc\u01bd\5H%\2\u01bdW\3\2")
        buf.write("\2\2\u01be\u01bf\5Z.\2\u01bf\u01c0\7=\2\2\u01c0\u01c1")
        buf.write("\5p9\2\u01c1\u01c2\7=\2\2\u01c2\u01c3\5L\'\2\u01c3\u01c4")
        buf.write("\5H%\2\u01c4Y\3\2\2\2\u01c5\u01c8\5L\'\2\u01c6\u01c8\5")
        buf.write("\6\4\2\u01c7\u01c5\3\2\2\2\u01c7\u01c6\3\2\2\2\u01c8[")
        buf.write("\3\2\2\2\u01c9\u01ca\7\36\2\2\u01ca\u01cb\7\6\2\2\u01cb")
        buf.write("\u01cc\7\36\2\2\u01cc\u01cd\7-\2\2\u01cd\u01ce\7\26\2")
        buf.write("\2\u01ce\u01cf\5p9\2\u01cf\u01d0\5H%\2\u01d0]\3\2\2\2")
        buf.write("\u01d1\u01d3\7\30\2\2\u01d2\u01d4\7=\2\2\u01d3\u01d2\3")
        buf.write("\2\2\2\u01d3\u01d4\3\2\2\2\u01d4_\3\2\2\2\u01d5\u01d7")
        buf.write("\7\31\2\2\u01d6\u01d8\7=\2\2\u01d7\u01d6\3\2\2\2\u01d7")
        buf.write("\u01d8\3\2\2\2\u01d8a\3\2\2\2\u01d9\u01db\7\27\2\2\u01da")
        buf.write("\u01dc\5p9\2\u01db\u01da\3\2\2\2\u01db\u01dc\3\2\2\2\u01dc")
        buf.write("\u01de\3\2\2\2\u01dd\u01df\7=\2\2\u01de\u01dd\3\2\2\2")
        buf.write("\u01de\u01df\3\2\2\2\u01dfc\3\2\2\2\u01e0\u01e1\7\36\2")
        buf.write("\2\u01e1\u01e3\7\n\2\2\u01e2\u01e4\5r:\2\u01e3\u01e2\3")
        buf.write("\2\2\2\u01e3\u01e4\3\2\2\2\u01e4\u01e5\3\2\2\2\u01e5\u01e7")
        buf.write("\7\13\2\2\u01e6\u01e8\7=\2\2\u01e7\u01e6\3\2\2\2\u01e7")
        buf.write("\u01e8\3\2\2\2\u01e8e\3\2\2\2\u01e9\u01ea\5h\65\2\u01ea")
        buf.write("\u01eb\7\64\2\2\u01eb\u01ed\7\36\2\2\u01ec\u01ee\7=\2")
        buf.write("\2\u01ed\u01ec\3\2\2\2\u01ed\u01ee\3\2\2\2\u01eeg\3\2")
        buf.write("\2\2\u01ef\u01f0\7\n\2\2\u01f0\u01f1\5p9\2\u01f1\u01f2")
        buf.write("\7\13\2\2\u01f2\u01fb\3\2\2\2\u01f3\u01fb\5d\63\2\u01f4")
        buf.write("\u01fb\5@!\2\u01f5\u01fb\7\36\2\2\u01f6\u01f7\7\n\2\2")
        buf.write("\u01f7\u01f8\5l\67\2\u01f8\u01f9\7\13\2\2\u01f9\u01fb")
        buf.write("\3\2\2\2\u01fa\u01ef\3\2\2\2\u01fa\u01f3\3\2\2\2\u01fa")
        buf.write("\u01f4\3\2\2\2\u01fa\u01f5\3\2\2\2\u01fa\u01f6\3\2\2\2")
        buf.write("\u01fbi\3\2\2\2\u01fc\u01fe\7 \2\2\u01fd\u01fc\3\2\2\2")
        buf.write("\u01fd\u01fe\3\2\2\2\u01fe\u01ff\3\2\2\2\u01ff\u0209\7")
        buf.write("\66\2\2\u0200\u0202\7 \2\2\u0201\u0200\3\2\2\2\u0201\u0202")
        buf.write("\3\2\2\2\u0202\u0203\3\2\2\2\u0203\u0209\7\67\2\2\u0204")
        buf.write("\u0209\7\34\2\2\u0205\u0209\78\2\2\u0206\u0209\7\32\2")
        buf.write("\2\u0207\u0209\7\36\2\2\u0208\u01fd\3\2\2\2\u0208\u0201")
        buf.write("\3\2\2\2\u0208\u0204\3\2\2\2\u0208\u0205\3\2\2\2\u0208")
        buf.write("\u0206\3\2\2\2\u0208\u0207\3\2\2\2\u0209k\3\2\2\2\u020a")
        buf.write("\u020b\5n8\2\u020b\u020c\7\64\2\2\u020c\u020d\7\36\2\2")
        buf.write("\u020d\u020f\7\n\2\2\u020e\u0210\5r:\2\u020f\u020e\3\2")
        buf.write("\2\2\u020f\u0210\3\2\2\2\u0210\u0211\3\2\2\2\u0211\u0213")
        buf.write("\7\13\2\2\u0212\u0214\7=\2\2\u0213\u0212\3\2\2\2\u0213")
        buf.write("\u0214\3\2\2\2\u0214m\3\2\2\2\u0215\u0216\7\n\2\2\u0216")
        buf.write("\u0217\5p9\2\u0217\u0218\7\13\2\2\u0218\u021e\3\2\2\2")
        buf.write("\u0219\u021e\5d\63\2\u021a\u021e\5@!\2\u021b\u021e\7\36")
        buf.write("\2\2\u021c\u021e\5f\64\2\u021d\u0215\3\2\2\2\u021d\u0219")
        buf.write("\3\2\2\2\u021d\u021a\3\2\2\2\u021d\u021b\3\2\2\2\u021d")
        buf.write("\u021c\3\2\2\2\u021eo\3\2\2\2\u021f\u0220\b9\1\2\u0220")
        buf.write("\u0221\7,\2\2\u0221\u022e\5p9\13\u0222\u0223\7\n\2\2\u0223")
        buf.write("\u0224\5p9\2\u0224\u0225\7\13\2\2\u0225\u022e\3\2\2\2")
        buf.write("\u0226\u022e\5j\66\2\u0227\u022e\5D#\2\u0228\u022e\5\22")
        buf.write("\n\2\u0229\u022e\5l\67\2\u022a\u022e\5n8\2\u022b\u022e")
        buf.write("\5h\65\2\u022c\u022e\5B\"\2\u022d\u021f\3\2\2\2\u022d")
        buf.write("\u0222\3\2\2\2\u022d\u0226\3\2\2\2\u022d\u0227\3\2\2\2")
        buf.write("\u022d\u0228\3\2\2\2\u022d\u0229\3\2\2\2\u022d\u022a\3")
        buf.write("\2\2\2\u022d\u022b\3\2\2\2\u022d\u022c\3\2\2\2\u022e\u023d")
        buf.write("\3\2\2\2\u022f\u0230\f\17\2\2\u0230\u0231\t\4\2\2\u0231")
        buf.write("\u023c\5p9\20\u0232\u0233\f\16\2\2\u0233\u0234\t\5\2\2")
        buf.write("\u0234\u023c\5p9\17\u0235\u0236\f\r\2\2\u0236\u0237\t")
        buf.write("\6\2\2\u0237\u023c\5p9\16\u0238\u0239\f\f\2\2\u0239\u023a")
        buf.write("\t\7\2\2\u023a\u023c\5p9\r\u023b\u022f\3\2\2\2\u023b\u0232")
        buf.write("\3\2\2\2\u023b\u0235\3\2\2\2\u023b\u0238\3\2\2\2\u023c")
        buf.write("\u023f\3\2\2\2\u023d\u023b\3\2\2\2\u023d\u023e\3\2\2\2")
        buf.write("\u023eq\3\2\2\2\u023f\u023d\3\2\2\2\u0240\u0245\5p9\2")
        buf.write("\u0241\u0242\7\6\2\2\u0242\u0244\5p9\2\u0243\u0241\3\2")
        buf.write("\2\2\u0244\u0247\3\2\2\2\u0245\u0243\3\2\2\2\u0245\u0246")
        buf.write("\3\2\2\2\u0246s\3\2\2\2\u0247\u0245\3\2\2\2?w\u0081\u0085")
        buf.write("\u0088\u008f\u0099\u009e\u00aa\u00b6\u00bb\u00c6\u00cc")
        buf.write("\u00d1\u00d6\u00da\u00e3\u00e8\u00ed\u00f1\u00f4\u0100")
        buf.write("\u0104\u0110\u0114\u011d\u0128\u0132\u0146\u014f\u0162")
        buf.write("\u016a\u0175\u017e\u0181\u0189\u018e\u019a\u01a0\u01a5")
        buf.write("\u01ae\u01b6\u01b9\u01c7\u01d3\u01d7\u01db\u01de\u01e3")
        buf.write("\u01e7\u01ed\u01fa\u01fd\u0201\u0208\u020f\u0213\u021d")
        buf.write("\u022d\u023b\u023d\u0245")
        return buf.getvalue()


class MiniGoParser ( Parser ):

    grammarFileName = "MiniGo.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'var'", "'const'", "':'", "','", "'type'", 
                     "'struct'", "'interface'", "'('", "')'", "'func'", 
                     "'int'", "'float'", "'string'", "'void'", "'['", "']'", 
                     "'if'", "'else'", "'for'", "'range'", "'return'", "'break'", 
                     "'continue'", "'nil'", "'boolean'", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "'+'", "'-'", "'*'", "'/'", "'%'", "'=='", 
                     "'!='", "'<'", "'<='", "'>'", "'>='", "'&&'", "'||'", 
                     "'!'", "':='", "'+='", "'-='", "'*='", "'/='", "'%='", 
                     "'='", "'.'", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "'{'", "'}'", 
                     "';'", "<INVALID>", "<INVALID>", "<INVALID>", "'\n'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "RETURN", "BREAK", "CONTINUE", "NIL", 
                      "BOOLEAN", "BOOLLIT", "KEYWORD", "ID", "ADD_OP", "SUB_OP", 
                      "MUL_OP", "DIV_OP", "MOD_OP", "EQ_OP", "NEQ_OP", "LT_OP", 
                      "LTEQ_OP", "GT_OP", "GTEQ_OP", "AND_OP", "OR_OP", 
                      "NOT_OP", "ASS_OP", "ADD_ASS_OP", "SUB_ASS_OP", "MUL_ASS_OP", 
                      "DIV_ASS_OP", "MOD_ASS_OP", "INIT_OP", "ACCESS_OP", 
                      "OPERATOR", "INTLIT", "FLOATLIT", "STRINGLIT", "UNCLOSE_STRING", 
                      "ILLEGAL_ESCAPE", "LBRACE", "RBRACE", "SEMI", "SEPARATOR", 
                      "WS", "COMMENT", "NEWLINE", "ERROR_CHAR" ]

    RULE_program = 0
    RULE_decl = 1
    RULE_vardecl = 2
    RULE_vardecl_nor = 3
    RULE_vardecl_init = 4
    RULE_constdecl = 5
    RULE_funcVar = 6
    RULE_arrayVar = 7
    RULE_structLiteral = 8
    RULE_structType = 9
    RULE_element = 10
    RULE_method = 11
    RULE_interfaceType = 12
    RULE_prototype = 13
    RULE_funcname = 14
    RULE_reciver = 15
    RULE_recType = 16
    RULE_funcdecl = 17
    RULE_methoddecl = 18
    RULE_paramlist = 19
    RULE_paramdecl = 20
    RULE_ids = 21
    RULE_datatype = 22
    RULE_intType = 23
    RULE_floatType = 24
    RULE_boolType = 25
    RULE_stringType = 26
    RULE_voidType = 27
    RULE_dimenstype = 28
    RULE_arrayType = 29
    RULE_arrayAccess = 30
    RULE_arrayCell = 31
    RULE_arrayCellArr = 32
    RULE_arrayLiteral = 33
    RULE_multidimarray = 34
    RULE_block = 35
    RULE_stmt = 36
    RULE_assignStmt = 37
    RULE_lval = 38
    RULE_ifStmt = 39
    RULE_then = 40
    RULE_forStmt = 41
    RULE_forBasic = 42
    RULE_forStep = 43
    RULE_forStepInitialization = 44
    RULE_forEach = 45
    RULE_breakStmt = 46
    RULE_continueStmt = 47
    RULE_returnStmt = 48
    RULE_funcCall = 49
    RULE_fieldAccess = 50
    RULE_fieldAccessRecv = 51
    RULE_term = 52
    RULE_methCall = 53
    RULE_methCallRecv = 54
    RULE_expr = 55
    RULE_arglist = 56

    ruleNames =  [ "program", "decl", "vardecl", "vardecl_nor", "vardecl_init", 
                   "constdecl", "funcVar", "arrayVar", "structLiteral", 
                   "structType", "element", "method", "interfaceType", "prototype", 
                   "funcname", "reciver", "recType", "funcdecl", "methoddecl", 
                   "paramlist", "paramdecl", "ids", "datatype", "intType", 
                   "floatType", "boolType", "stringType", "voidType", "dimenstype", 
                   "arrayType", "arrayAccess", "arrayCell", "arrayCellArr", 
                   "arrayLiteral", "multidimarray", "block", "stmt", "assignStmt", 
                   "lval", "ifStmt", "then", "forStmt", "forBasic", "forStep", 
                   "forStepInitialization", "forEach", "breakStmt", "continueStmt", 
                   "returnStmt", "funcCall", "fieldAccess", "fieldAccessRecv", 
                   "term", "methCall", "methCallRecv", "expr", "arglist" ]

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
    RETURN=21
    BREAK=22
    CONTINUE=23
    NIL=24
    BOOLEAN=25
    BOOLLIT=26
    KEYWORD=27
    ID=28
    ADD_OP=29
    SUB_OP=30
    MUL_OP=31
    DIV_OP=32
    MOD_OP=33
    EQ_OP=34
    NEQ_OP=35
    LT_OP=36
    LTEQ_OP=37
    GT_OP=38
    GTEQ_OP=39
    AND_OP=40
    OR_OP=41
    NOT_OP=42
    ASS_OP=43
    ADD_ASS_OP=44
    SUB_ASS_OP=45
    MUL_ASS_OP=46
    DIV_ASS_OP=47
    MOD_ASS_OP=48
    INIT_OP=49
    ACCESS_OP=50
    OPERATOR=51
    INTLIT=52
    FLOATLIT=53
    STRINGLIT=54
    UNCLOSE_STRING=55
    ILLEGAL_ESCAPE=56
    LBRACE=57
    RBRACE=58
    SEMI=59
    SEPARATOR=60
    WS=61
    COMMENT=62
    NEWLINE=63
    ERROR_CHAR=64

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.2")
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProgram" ):
                return visitor.visitProgram(self)
            else:
                return visitor.visitChildren(self)




    def program(self):

        localctx = MiniGoParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 115 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 114
                self.decl()
                self.state = 117 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__0) | (1 << MiniGoParser.T__1) | (1 << MiniGoParser.T__4) | (1 << MiniGoParser.T__9))) != 0)):
                    break

            self.state = 119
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


        def structType(self):
            return self.getTypedRuleContext(MiniGoParser.StructTypeContext,0)


        def interfaceType(self):
            return self.getTypedRuleContext(MiniGoParser.InterfaceTypeContext,0)


        def funcdecl(self):
            return self.getTypedRuleContext(MiniGoParser.FuncdeclContext,0)


        def methoddecl(self):
            return self.getTypedRuleContext(MiniGoParser.MethoddeclContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_decl

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDecl" ):
                return visitor.visitDecl(self)
            else:
                return visitor.visitChildren(self)




    def decl(self):

        localctx = MiniGoParser.DeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_decl)
        try:
            self.state = 127
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,1,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 121
                self.vardecl()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 122
                self.constdecl()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 123
                self.structType()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 124
                self.interfaceType()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 125
                self.funcdecl()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 126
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

        def vardecl_nor(self):
            return self.getTypedRuleContext(MiniGoParser.Vardecl_norContext,0)


        def vardecl_init(self):
            return self.getTypedRuleContext(MiniGoParser.Vardecl_initContext,0)


        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_vardecl

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVardecl" ):
                return visitor.visitVardecl(self)
            else:
                return visitor.visitChildren(self)




    def vardecl(self):

        localctx = MiniGoParser.VardeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_vardecl)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 131
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,2,self._ctx)
            if la_ == 1:
                self.state = 129
                self.vardecl_nor()
                pass

            elif la_ == 2:
                self.state = 130
                self.vardecl_init()
                pass


            self.state = 134
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,3,self._ctx)
            if la_ == 1:
                self.state = 133
                self.match(MiniGoParser.SEMI)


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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVardecl_nor" ):
                return visitor.visitVardecl_nor(self)
            else:
                return visitor.visitChildren(self)




    def vardecl_nor(self):

        localctx = MiniGoParser.Vardecl_norContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_vardecl_nor)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 136
            self.match(MiniGoParser.T__0)
            self.state = 137
            self.match(MiniGoParser.ID)
            self.state = 138
            self.datatype()
            self.state = 141
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.INIT_OP:
                self.state = 139
                self.match(MiniGoParser.INIT_OP)
                self.state = 140
                self.expr(0)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Vardecl_initContext(ParserRuleContext):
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


        def getRuleIndex(self):
            return MiniGoParser.RULE_vardecl_init

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVardecl_init" ):
                return visitor.visitVardecl_init(self)
            else:
                return visitor.visitChildren(self)




    def vardecl_init(self):

        localctx = MiniGoParser.Vardecl_initContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_vardecl_init)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 143
            self.match(MiniGoParser.T__0)
            self.state = 144
            self.match(MiniGoParser.ID)
            self.state = 145
            self.match(MiniGoParser.INIT_OP)
            self.state = 146
            self.expr(0)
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


        def datatype(self):
            return self.getTypedRuleContext(MiniGoParser.DatatypeContext,0)


        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_constdecl

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConstdecl" ):
                return visitor.visitConstdecl(self)
            else:
                return visitor.visitChildren(self)




    def constdecl(self):

        localctx = MiniGoParser.ConstdeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_constdecl)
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
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__10) | (1 << MiniGoParser.T__11) | (1 << MiniGoParser.T__12) | (1 << MiniGoParser.T__13) | (1 << MiniGoParser.T__14) | (1 << MiniGoParser.BOOLEAN) | (1 << MiniGoParser.ID))) != 0):
                self.state = 150
                self.datatype()


            self.state = 153
            self.match(MiniGoParser.INIT_OP)
            self.state = 154
            self.expr(0)
            self.state = 156
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 155
                self.match(MiniGoParser.SEMI)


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

        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_funcVar

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFuncVar" ):
                return visitor.visitFuncVar(self)
            else:
                return visitor.visitChildren(self)




    def funcVar(self):

        localctx = MiniGoParser.FuncVarContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_funcVar)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 158
            self.match(MiniGoParser.ID)
            self.state = 159
            self.match(MiniGoParser.T__2)
            self.state = 160
            self.expr(0)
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArrayVar" ):
                return visitor.visitArrayVar(self)
            else:
                return visitor.visitChildren(self)




    def arrayVar(self):

        localctx = MiniGoParser.ArrayVarContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_arrayVar)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 162
            self.match(MiniGoParser.LBRACE)
            self.state = 163
            self.expr(0)
            self.state = 168
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==MiniGoParser.T__3:
                self.state = 164
                self.match(MiniGoParser.T__3)
                self.state = 165
                self.expr(0)
                self.state = 170
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 171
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStructLiteral" ):
                return visitor.visitStructLiteral(self)
            else:
                return visitor.visitChildren(self)




    def structLiteral(self):

        localctx = MiniGoParser.StructLiteralContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_structLiteral)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 173
            self.match(MiniGoParser.ID)
            self.state = 174
            self.match(MiniGoParser.LBRACE)
            self.state = 185
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [MiniGoParser.ID]:
                self.state = 180
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,8,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 175
                        self.funcVar()
                        self.state = 176
                        self.match(MiniGoParser.T__3) 
                    self.state = 182
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,8,self._ctx)

                self.state = 183
                self.funcVar()
                pass
            elif token in [MiniGoParser.RBRACE]:
                pass
            else:
                raise NoViableAltException(self)

            self.state = 187
            self.match(MiniGoParser.RBRACE)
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

        def LBRACE(self):
            return self.getToken(MiniGoParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(MiniGoParser.RBRACE, 0)

        def element(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ElementContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ElementContext,i)


        def method(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.MethodContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.MethodContext,i)


        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_structType

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStructType" ):
                return visitor.visitStructType(self)
            else:
                return visitor.visitChildren(self)




    def structType(self):

        localctx = MiniGoParser.StructTypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_structType)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 189
            self.match(MiniGoParser.T__4)
            self.state = 190
            self.match(MiniGoParser.ID)
            self.state = 191
            self.match(MiniGoParser.T__5)
            self.state = 192
            self.match(MiniGoParser.LBRACE)
            self.state = 196
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==MiniGoParser.ID:
                self.state = 193
                self.element()
                self.state = 198
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 202
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==MiniGoParser.T__9:
                self.state = 199
                self.method()
                self.state = 204
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 205
            self.match(MiniGoParser.RBRACE)
            self.state = 207
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 206
                self.match(MiniGoParser.SEMI)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ElementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def datatype(self):
            return self.getTypedRuleContext(MiniGoParser.DatatypeContext,0)


        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_element

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitElement" ):
                return visitor.visitElement(self)
            else:
                return visitor.visitChildren(self)




    def element(self):

        localctx = MiniGoParser.ElementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_element)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 209
            self.match(MiniGoParser.ID)
            self.state = 210
            self.datatype()
            self.state = 212
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 211
                self.match(MiniGoParser.SEMI)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MethodContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def methoddecl(self):
            return self.getTypedRuleContext(MiniGoParser.MethoddeclContext,0)


        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_method

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMethod" ):
                return visitor.visitMethod(self)
            else:
                return visitor.visitChildren(self)




    def method(self):

        localctx = MiniGoParser.MethodContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_method)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 214
            self.methoddecl()
            self.state = 216
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 215
                self.match(MiniGoParser.SEMI)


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

        def prototype(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.PrototypeContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.PrototypeContext,i)


        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_interfaceType

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInterfaceType" ):
                return visitor.visitInterfaceType(self)
            else:
                return visitor.visitChildren(self)




    def interfaceType(self):

        localctx = MiniGoParser.InterfaceTypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_interfaceType)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 218
            self.match(MiniGoParser.T__4)
            self.state = 219
            self.match(MiniGoParser.ID)
            self.state = 220
            self.match(MiniGoParser.T__6)
            self.state = 221
            self.match(MiniGoParser.LBRACE)
            self.state = 225
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==MiniGoParser.ID:
                self.state = 222
                self.prototype()
                self.state = 227
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 228
            self.match(MiniGoParser.RBRACE)
            self.state = 230
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 229
                self.match(MiniGoParser.SEMI)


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

        def paramlist(self):
            return self.getTypedRuleContext(MiniGoParser.ParamlistContext,0)


        def datatype(self):
            return self.getTypedRuleContext(MiniGoParser.DatatypeContext,0)


        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_prototype

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrototype" ):
                return visitor.visitPrototype(self)
            else:
                return visitor.visitChildren(self)




    def prototype(self):

        localctx = MiniGoParser.PrototypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_prototype)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 232
            self.match(MiniGoParser.ID)
            self.state = 233
            self.match(MiniGoParser.T__7)
            self.state = 235
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.ID:
                self.state = 234
                self.paramlist()


            self.state = 237
            self.match(MiniGoParser.T__8)
            self.state = 239
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,18,self._ctx)
            if la_ == 1:
                self.state = 238
                self.datatype()


            self.state = 242
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 241
                self.match(MiniGoParser.SEMI)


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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFuncname" ):
                return visitor.visitFuncname(self)
            else:
                return visitor.visitChildren(self)




    def funcname(self):

        localctx = MiniGoParser.FuncnameContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_funcname)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 244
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

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_reciver

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitReciver" ):
                return visitor.visitReciver(self)
            else:
                return visitor.visitChildren(self)




    def reciver(self):

        localctx = MiniGoParser.ReciverContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_reciver)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 246
            self.match(MiniGoParser.ID)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class RecTypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_recType

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRecType" ):
                return visitor.visitRecType(self)
            else:
                return visitor.visitChildren(self)




    def recType(self):

        localctx = MiniGoParser.RecTypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_recType)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 248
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFuncdecl" ):
                return visitor.visitFuncdecl(self)
            else:
                return visitor.visitChildren(self)




    def funcdecl(self):

        localctx = MiniGoParser.FuncdeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_funcdecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 250
            self.match(MiniGoParser.T__9)
            self.state = 251
            self.funcname()
            self.state = 252
            self.match(MiniGoParser.T__7)
            self.state = 254
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.ID:
                self.state = 253
                self.paramlist()


            self.state = 256
            self.match(MiniGoParser.T__8)
            self.state = 258
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__10) | (1 << MiniGoParser.T__11) | (1 << MiniGoParser.T__12) | (1 << MiniGoParser.T__13) | (1 << MiniGoParser.T__14) | (1 << MiniGoParser.BOOLEAN) | (1 << MiniGoParser.ID))) != 0):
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


    class MethoddeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def reciver(self):
            return self.getTypedRuleContext(MiniGoParser.ReciverContext,0)


        def recType(self):
            return self.getTypedRuleContext(MiniGoParser.RecTypeContext,0)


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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMethoddecl" ):
                return visitor.visitMethoddecl(self)
            else:
                return visitor.visitChildren(self)




    def methoddecl(self):

        localctx = MiniGoParser.MethoddeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_methoddecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 262
            self.match(MiniGoParser.T__9)
            self.state = 263
            self.match(MiniGoParser.T__7)
            self.state = 264
            self.reciver()
            self.state = 265
            self.recType()
            self.state = 266
            self.match(MiniGoParser.T__8)
            self.state = 267
            self.funcname()
            self.state = 268
            self.match(MiniGoParser.T__7)
            self.state = 270
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.ID:
                self.state = 269
                self.paramlist()


            self.state = 272
            self.match(MiniGoParser.T__8)
            self.state = 274
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__10) | (1 << MiniGoParser.T__11) | (1 << MiniGoParser.T__12) | (1 << MiniGoParser.T__13) | (1 << MiniGoParser.T__14) | (1 << MiniGoParser.BOOLEAN) | (1 << MiniGoParser.ID))) != 0):
                self.state = 273
                self.datatype()


            self.state = 276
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParamlist" ):
                return visitor.visitParamlist(self)
            else:
                return visitor.visitChildren(self)




    def paramlist(self):

        localctx = MiniGoParser.ParamlistContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_paramlist)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 278
            self.paramdecl()
            self.state = 283
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==MiniGoParser.T__3:
                self.state = 279
                self.match(MiniGoParser.T__3)
                self.state = 280
                self.paramdecl()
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParamdecl" ):
                return visitor.visitParamdecl(self)
            else:
                return visitor.visitChildren(self)




    def paramdecl(self):

        localctx = MiniGoParser.ParamdeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 40, self.RULE_paramdecl)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 286
            self.ids()
            self.state = 287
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIds" ):
                return visitor.visitIds(self)
            else:
                return visitor.visitChildren(self)




    def ids(self):

        localctx = MiniGoParser.IdsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 42, self.RULE_ids)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 289
            self.match(MiniGoParser.ID)
            self.state = 294
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==MiniGoParser.T__3:
                self.state = 290
                self.match(MiniGoParser.T__3)
                self.state = 291
                self.match(MiniGoParser.ID)
                self.state = 296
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


        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_datatype

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDatatype" ):
                return visitor.visitDatatype(self)
            else:
                return visitor.visitChildren(self)




    def datatype(self):

        localctx = MiniGoParser.DatatypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 44, self.RULE_datatype)
        try:
            self.state = 304
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [MiniGoParser.T__10]:
                self.enterOuterAlt(localctx, 1)
                self.state = 297
                self.intType()
                pass
            elif token in [MiniGoParser.T__11]:
                self.enterOuterAlt(localctx, 2)
                self.state = 298
                self.floatType()
                pass
            elif token in [MiniGoParser.BOOLEAN]:
                self.enterOuterAlt(localctx, 3)
                self.state = 299
                self.boolType()
                pass
            elif token in [MiniGoParser.T__12]:
                self.enterOuterAlt(localctx, 4)
                self.state = 300
                self.stringType()
                pass
            elif token in [MiniGoParser.T__13]:
                self.enterOuterAlt(localctx, 5)
                self.state = 301
                self.voidType()
                pass
            elif token in [MiniGoParser.T__14]:
                self.enterOuterAlt(localctx, 6)
                self.state = 302
                self.arrayType()
                pass
            elif token in [MiniGoParser.ID]:
                self.enterOuterAlt(localctx, 7)
                self.state = 303
                self.match(MiniGoParser.ID)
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIntType" ):
                return visitor.visitIntType(self)
            else:
                return visitor.visitChildren(self)




    def intType(self):

        localctx = MiniGoParser.IntTypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 46, self.RULE_intType)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 306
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFloatType" ):
                return visitor.visitFloatType(self)
            else:
                return visitor.visitChildren(self)




    def floatType(self):

        localctx = MiniGoParser.FloatTypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 48, self.RULE_floatType)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 308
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBoolType" ):
                return visitor.visitBoolType(self)
            else:
                return visitor.visitChildren(self)




    def boolType(self):

        localctx = MiniGoParser.BoolTypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 50, self.RULE_boolType)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 310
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStringType" ):
                return visitor.visitStringType(self)
            else:
                return visitor.visitChildren(self)




    def stringType(self):

        localctx = MiniGoParser.StringTypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 52, self.RULE_stringType)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 312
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVoidType" ):
                return visitor.visitVoidType(self)
            else:
                return visitor.visitChildren(self)




    def voidType(self):

        localctx = MiniGoParser.VoidTypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 54, self.RULE_voidType)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 314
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDimenstype" ):
                return visitor.visitDimenstype(self)
            else:
                return visitor.visitChildren(self)




    def dimenstype(self):

        localctx = MiniGoParser.DimenstypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 56, self.RULE_dimenstype)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 316
            _la = self._input.LA(1)
            if not(_la==MiniGoParser.ID or _la==MiniGoParser.INTLIT):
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArrayType" ):
                return visitor.visitArrayType(self)
            else:
                return visitor.visitChildren(self)




    def arrayType(self):

        localctx = MiniGoParser.ArrayTypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 58, self.RULE_arrayType)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 322 
            self._errHandler.sync(self)
            _alt = 1
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt == 1:
                    self.state = 318
                    self.match(MiniGoParser.T__14)
                    self.state = 319
                    self.dimenstype()
                    self.state = 320
                    self.match(MiniGoParser.T__15)

                else:
                    raise NoViableAltException(self)
                self.state = 324 
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,27,self._ctx)

            self.state = 326
            self.datatype()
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArrayAccess" ):
                return visitor.visitArrayAccess(self)
            else:
                return visitor.visitChildren(self)




    def arrayAccess(self):

        localctx = MiniGoParser.ArrayAccessContext(self, self._ctx, self.state)
        self.enterRule(localctx, 60, self.RULE_arrayAccess)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 331 
            self._errHandler.sync(self)
            _alt = 1
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt == 1:
                    self.state = 328
                    self.match(MiniGoParser.T__14)
                    self.state = 329
                    self.match(MiniGoParser.INTLIT)
                    self.state = 330
                    self.match(MiniGoParser.T__15)

                else:
                    raise NoViableAltException(self)
                self.state = 333 
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,28,self._ctx)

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

        def arrayCellArr(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayCellArrContext,0)


        def arrayAccess(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayAccessContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_arrayCell

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArrayCell" ):
                return visitor.visitArrayCell(self)
            else:
                return visitor.visitChildren(self)




    def arrayCell(self):

        localctx = MiniGoParser.ArrayCellContext(self, self._ctx, self.state)
        self.enterRule(localctx, 62, self.RULE_arrayCell)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 335
            self.arrayCellArr()
            self.state = 336
            self.arrayAccess()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArrayCellArrContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def funcCall(self):
            return self.getTypedRuleContext(MiniGoParser.FuncCallContext,0)


        def fieldAccess(self):
            return self.getTypedRuleContext(MiniGoParser.FieldAccessContext,0)


        def methCall(self):
            return self.getTypedRuleContext(MiniGoParser.MethCallContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_arrayCellArr

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArrayCellArr" ):
                return visitor.visitArrayCellArr(self)
            else:
                return visitor.visitChildren(self)




    def arrayCellArr(self):

        localctx = MiniGoParser.ArrayCellArrContext(self, self._ctx, self.state)
        self.enterRule(localctx, 64, self.RULE_arrayCellArr)
        try:
            self.state = 352
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,29,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 338
                self.match(MiniGoParser.T__7)
                self.state = 339
                self.expr(0)
                self.state = 340
                self.match(MiniGoParser.T__8)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 342
                self.match(MiniGoParser.ID)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 343
                self.funcCall()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 344
                self.match(MiniGoParser.T__7)
                self.state = 345
                self.fieldAccess()
                self.state = 346
                self.match(MiniGoParser.T__8)
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 348
                self.match(MiniGoParser.T__7)
                self.state = 349
                self.methCall()
                self.state = 350
                self.match(MiniGoParser.T__8)
                pass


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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArrayLiteral" ):
                return visitor.visitArrayLiteral(self)
            else:
                return visitor.visitChildren(self)




    def arrayLiteral(self):

        localctx = MiniGoParser.ArrayLiteralContext(self, self._ctx, self.state)
        self.enterRule(localctx, 66, self.RULE_arrayLiteral)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 358 
            self._errHandler.sync(self)
            _alt = 1
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt == 1:
                    self.state = 354
                    self.match(MiniGoParser.T__14)
                    self.state = 355
                    self.dimenstype()
                    self.state = 356
                    self.match(MiniGoParser.T__15)

                else:
                    raise NoViableAltException(self)
                self.state = 360 
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,30,self._ctx)

            self.state = 362
            self.datatype()
            self.state = 363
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMultidimarray" ):
                return visitor.visitMultidimarray(self)
            else:
                return visitor.visitChildren(self)




    def multidimarray(self):

        localctx = MiniGoParser.MultidimarrayContext(self, self._ctx, self.state)
        self.enterRule(localctx, 68, self.RULE_multidimarray)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 365
            self.match(MiniGoParser.LBRACE)
            self.state = 383
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [MiniGoParser.LBRACE]:
                self.state = 371
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,31,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 366
                        self.multidimarray()
                        self.state = 367
                        self.match(MiniGoParser.T__3) 
                    self.state = 373
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,31,self._ctx)

                self.state = 374
                self.multidimarray()
                pass
            elif token in [MiniGoParser.T__7, MiniGoParser.T__14, MiniGoParser.NIL, MiniGoParser.BOOLLIT, MiniGoParser.ID, MiniGoParser.SUB_OP, MiniGoParser.NOT_OP, MiniGoParser.INTLIT, MiniGoParser.FLOATLIT, MiniGoParser.STRINGLIT]:
                self.state = 375
                self.expr(0)
                self.state = 380
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==MiniGoParser.T__3:
                    self.state = 376
                    self.match(MiniGoParser.T__3)
                    self.state = 377
                    self.expr(0)
                    self.state = 382
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass
            else:
                raise NoViableAltException(self)

            self.state = 385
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBlock" ):
                return visitor.visitBlock(self)
            else:
                return visitor.visitChildren(self)




    def block(self):

        localctx = MiniGoParser.BlockContext(self, self._ctx, self.state)
        self.enterRule(localctx, 70, self.RULE_block)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 387
            self.match(MiniGoParser.LBRACE)
            self.state = 391
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__0) | (1 << MiniGoParser.T__1) | (1 << MiniGoParser.T__4) | (1 << MiniGoParser.T__7) | (1 << MiniGoParser.T__9) | (1 << MiniGoParser.T__16) | (1 << MiniGoParser.T__18) | (1 << MiniGoParser.RETURN) | (1 << MiniGoParser.BREAK) | (1 << MiniGoParser.CONTINUE) | (1 << MiniGoParser.ID) | (1 << MiniGoParser.LBRACE))) != 0):
                self.state = 388
                self.stmt()
                self.state = 393
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 394
            self.match(MiniGoParser.RBRACE)
            self.state = 396
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,35,self._ctx)
            if la_ == 1:
                self.state = 395
                self.match(MiniGoParser.SEMI)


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

        def block(self):
            return self.getTypedRuleContext(MiniGoParser.BlockContext,0)


        def decl(self):
            return self.getTypedRuleContext(MiniGoParser.DeclContext,0)


        def assignStmt(self):
            return self.getTypedRuleContext(MiniGoParser.AssignStmtContext,0)


        def ifStmt(self):
            return self.getTypedRuleContext(MiniGoParser.IfStmtContext,0)


        def forStmt(self):
            return self.getTypedRuleContext(MiniGoParser.ForStmtContext,0)


        def breakStmt(self):
            return self.getTypedRuleContext(MiniGoParser.BreakStmtContext,0)


        def continueStmt(self):
            return self.getTypedRuleContext(MiniGoParser.ContinueStmtContext,0)


        def returnStmt(self):
            return self.getTypedRuleContext(MiniGoParser.ReturnStmtContext,0)


        def methCall(self):
            return self.getTypedRuleContext(MiniGoParser.MethCallContext,0)


        def funcCall(self):
            return self.getTypedRuleContext(MiniGoParser.FuncCallContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_stmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStmt" ):
                return visitor.visitStmt(self)
            else:
                return visitor.visitChildren(self)




    def stmt(self):

        localctx = MiniGoParser.StmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 72, self.RULE_stmt)
        try:
            self.state = 408
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,36,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 398
                self.block()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 399
                self.decl()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 400
                self.assignStmt()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 401
                self.ifStmt()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 402
                self.forStmt()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 403
                self.breakStmt()
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 404
                self.continueStmt()
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 405
                self.returnStmt()
                pass

            elif la_ == 9:
                self.enterOuterAlt(localctx, 9)
                self.state = 406
                self.methCall()
                pass

            elif la_ == 10:
                self.enterOuterAlt(localctx, 10)
                self.state = 407
                self.funcCall()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AssignStmtContext(ParserRuleContext):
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
            return MiniGoParser.RULE_assignStmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAssignStmt" ):
                return visitor.visitAssignStmt(self)
            else:
                return visitor.visitChildren(self)




    def assignStmt(self):

        localctx = MiniGoParser.AssignStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 74, self.RULE_assignStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 410
            self.lval()
            self.state = 411
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.ASS_OP) | (1 << MiniGoParser.ADD_ASS_OP) | (1 << MiniGoParser.SUB_ASS_OP) | (1 << MiniGoParser.MUL_ASS_OP) | (1 << MiniGoParser.DIV_ASS_OP) | (1 << MiniGoParser.MOD_ASS_OP))) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 412
            self.expr(0)
            self.state = 414
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,37,self._ctx)
            if la_ == 1:
                self.state = 413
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLval" ):
                return visitor.visitLval(self)
            else:
                return visitor.visitChildren(self)




    def lval(self):

        localctx = MiniGoParser.LvalContext(self, self._ctx, self.state)
        self.enterRule(localctx, 76, self.RULE_lval)
        try:
            self.state = 419
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,38,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 416
                self.match(MiniGoParser.ID)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 417
                self.arrayCell()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 418
                self.fieldAccess()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IfStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def then(self):
            return self.getTypedRuleContext(MiniGoParser.ThenContext,0)


        def stmt(self):
            return self.getTypedRuleContext(MiniGoParser.StmtContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_ifStmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIfStmt" ):
                return visitor.visitIfStmt(self)
            else:
                return visitor.visitChildren(self)




    def ifStmt(self):

        localctx = MiniGoParser.IfStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 78, self.RULE_ifStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 421
            self.match(MiniGoParser.T__16)
            self.state = 422
            self.match(MiniGoParser.T__7)
            self.state = 423
            self.expr(0)
            self.state = 424
            self.match(MiniGoParser.T__8)
            self.state = 425
            self.then()
            self.state = 428
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,39,self._ctx)
            if la_ == 1:
                self.state = 426
                self.match(MiniGoParser.T__17)
                self.state = 427
                self.stmt()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ThenContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def stmt(self):
            return self.getTypedRuleContext(MiniGoParser.StmtContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_then

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitThen" ):
                return visitor.visitThen(self)
            else:
                return visitor.visitChildren(self)




    def then(self):

        localctx = MiniGoParser.ThenContext(self, self._ctx, self.state)
        self.enterRule(localctx, 80, self.RULE_then)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 430
            self.stmt()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ForStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def forBasic(self):
            return self.getTypedRuleContext(MiniGoParser.ForBasicContext,0)


        def forStep(self):
            return self.getTypedRuleContext(MiniGoParser.ForStepContext,0)


        def forEach(self):
            return self.getTypedRuleContext(MiniGoParser.ForEachContext,0)


        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_forStmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitForStmt" ):
                return visitor.visitForStmt(self)
            else:
                return visitor.visitChildren(self)




    def forStmt(self):

        localctx = MiniGoParser.ForStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 82, self.RULE_forStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 432
            self.match(MiniGoParser.T__18)
            self.state = 436
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,40,self._ctx)
            if la_ == 1:
                self.state = 433
                self.forBasic()
                pass

            elif la_ == 2:
                self.state = 434
                self.forStep()
                pass

            elif la_ == 3:
                self.state = 435
                self.forEach()
                pass


            self.state = 439
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 438
                self.match(MiniGoParser.SEMI)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ForBasicContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def block(self):
            return self.getTypedRuleContext(MiniGoParser.BlockContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_forBasic

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitForBasic" ):
                return visitor.visitForBasic(self)
            else:
                return visitor.visitChildren(self)




    def forBasic(self):

        localctx = MiniGoParser.ForBasicContext(self, self._ctx, self.state)
        self.enterRule(localctx, 84, self.RULE_forBasic)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 441
            self.expr(0)
            self.state = 442
            self.block()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ForStepContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def forStepInitialization(self):
            return self.getTypedRuleContext(MiniGoParser.ForStepInitializationContext,0)


        def SEMI(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.SEMI)
            else:
                return self.getToken(MiniGoParser.SEMI, i)

        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def assignStmt(self):
            return self.getTypedRuleContext(MiniGoParser.AssignStmtContext,0)


        def block(self):
            return self.getTypedRuleContext(MiniGoParser.BlockContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_forStep

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitForStep" ):
                return visitor.visitForStep(self)
            else:
                return visitor.visitChildren(self)




    def forStep(self):

        localctx = MiniGoParser.ForStepContext(self, self._ctx, self.state)
        self.enterRule(localctx, 86, self.RULE_forStep)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 444
            self.forStepInitialization()
            self.state = 445
            self.match(MiniGoParser.SEMI)
            self.state = 446
            self.expr(0)
            self.state = 447
            self.match(MiniGoParser.SEMI)
            self.state = 448
            self.assignStmt()
            self.state = 449
            self.block()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ForStepInitializationContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def assignStmt(self):
            return self.getTypedRuleContext(MiniGoParser.AssignStmtContext,0)


        def vardecl(self):
            return self.getTypedRuleContext(MiniGoParser.VardeclContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_forStepInitialization

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitForStepInitialization" ):
                return visitor.visitForStepInitialization(self)
            else:
                return visitor.visitChildren(self)




    def forStepInitialization(self):

        localctx = MiniGoParser.ForStepInitializationContext(self, self._ctx, self.state)
        self.enterRule(localctx, 88, self.RULE_forStepInitialization)
        try:
            self.state = 453
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [MiniGoParser.T__7, MiniGoParser.ID]:
                self.enterOuterAlt(localctx, 1)
                self.state = 451
                self.assignStmt()
                pass
            elif token in [MiniGoParser.T__0]:
                self.enterOuterAlt(localctx, 2)
                self.state = 452
                self.vardecl()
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


    class ForEachContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

        def ASS_OP(self):
            return self.getToken(MiniGoParser.ASS_OP, 0)

        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def block(self):
            return self.getTypedRuleContext(MiniGoParser.BlockContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_forEach

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitForEach" ):
                return visitor.visitForEach(self)
            else:
                return visitor.visitChildren(self)




    def forEach(self):

        localctx = MiniGoParser.ForEachContext(self, self._ctx, self.state)
        self.enterRule(localctx, 90, self.RULE_forEach)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 455
            self.match(MiniGoParser.ID)
            self.state = 456
            self.match(MiniGoParser.T__3)
            self.state = 457
            self.match(MiniGoParser.ID)
            self.state = 458
            self.match(MiniGoParser.ASS_OP)
            self.state = 459
            self.match(MiniGoParser.T__19)
            self.state = 460
            self.expr(0)
            self.state = 461
            self.block()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BreakStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def BREAK(self):
            return self.getToken(MiniGoParser.BREAK, 0)

        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_breakStmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBreakStmt" ):
                return visitor.visitBreakStmt(self)
            else:
                return visitor.visitChildren(self)




    def breakStmt(self):

        localctx = MiniGoParser.BreakStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 92, self.RULE_breakStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 463
            self.match(MiniGoParser.BREAK)
            self.state = 465
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 464
                self.match(MiniGoParser.SEMI)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ContinueStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CONTINUE(self):
            return self.getToken(MiniGoParser.CONTINUE, 0)

        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_continueStmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitContinueStmt" ):
                return visitor.visitContinueStmt(self)
            else:
                return visitor.visitChildren(self)




    def continueStmt(self):

        localctx = MiniGoParser.ContinueStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 94, self.RULE_continueStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 467
            self.match(MiniGoParser.CONTINUE)
            self.state = 469
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 468
                self.match(MiniGoParser.SEMI)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ReturnStmtContext(ParserRuleContext):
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
            return MiniGoParser.RULE_returnStmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitReturnStmt" ):
                return visitor.visitReturnStmt(self)
            else:
                return visitor.visitChildren(self)




    def returnStmt(self):

        localctx = MiniGoParser.ReturnStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 96, self.RULE_returnStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 471
            self.match(MiniGoParser.RETURN)
            self.state = 473
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,45,self._ctx)
            if la_ == 1:
                self.state = 472
                self.expr(0)


            self.state = 476
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 475
                self.match(MiniGoParser.SEMI)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FuncCallContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def arglist(self):
            return self.getTypedRuleContext(MiniGoParser.ArglistContext,0)


        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_funcCall

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFuncCall" ):
                return visitor.visitFuncCall(self)
            else:
                return visitor.visitChildren(self)




    def funcCall(self):

        localctx = MiniGoParser.FuncCallContext(self, self._ctx, self.state)
        self.enterRule(localctx, 98, self.RULE_funcCall)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 478
            self.match(MiniGoParser.ID)
            self.state = 479
            self.match(MiniGoParser.T__7)
            self.state = 481
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__7) | (1 << MiniGoParser.T__14) | (1 << MiniGoParser.NIL) | (1 << MiniGoParser.BOOLLIT) | (1 << MiniGoParser.ID) | (1 << MiniGoParser.SUB_OP) | (1 << MiniGoParser.NOT_OP) | (1 << MiniGoParser.INTLIT) | (1 << MiniGoParser.FLOATLIT) | (1 << MiniGoParser.STRINGLIT))) != 0):
                self.state = 480
                self.arglist()


            self.state = 483
            self.match(MiniGoParser.T__8)
            self.state = 485
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,48,self._ctx)
            if la_ == 1:
                self.state = 484
                self.match(MiniGoParser.SEMI)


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

        def fieldAccessRecv(self):
            return self.getTypedRuleContext(MiniGoParser.FieldAccessRecvContext,0)


        def ACCESS_OP(self):
            return self.getToken(MiniGoParser.ACCESS_OP, 0)

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_fieldAccess

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFieldAccess" ):
                return visitor.visitFieldAccess(self)
            else:
                return visitor.visitChildren(self)




    def fieldAccess(self):

        localctx = MiniGoParser.FieldAccessContext(self, self._ctx, self.state)
        self.enterRule(localctx, 100, self.RULE_fieldAccess)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 487
            self.fieldAccessRecv()
            self.state = 488
            self.match(MiniGoParser.ACCESS_OP)
            self.state = 489
            self.match(MiniGoParser.ID)
            self.state = 491
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,49,self._ctx)
            if la_ == 1:
                self.state = 490
                self.match(MiniGoParser.SEMI)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FieldAccessRecvContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def funcCall(self):
            return self.getTypedRuleContext(MiniGoParser.FuncCallContext,0)


        def arrayCell(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayCellContext,0)


        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def methCall(self):
            return self.getTypedRuleContext(MiniGoParser.MethCallContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_fieldAccessRecv

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFieldAccessRecv" ):
                return visitor.visitFieldAccessRecv(self)
            else:
                return visitor.visitChildren(self)




    def fieldAccessRecv(self):

        localctx = MiniGoParser.FieldAccessRecvContext(self, self._ctx, self.state)
        self.enterRule(localctx, 102, self.RULE_fieldAccessRecv)
        try:
            self.state = 504
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,50,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 493
                self.match(MiniGoParser.T__7)
                self.state = 494
                self.expr(0)
                self.state = 495
                self.match(MiniGoParser.T__8)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 497
                self.funcCall()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 498
                self.arrayCell()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 499
                self.match(MiniGoParser.ID)
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 500
                self.match(MiniGoParser.T__7)
                self.state = 501
                self.methCall()
                self.state = 502
                self.match(MiniGoParser.T__8)
                pass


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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTerm" ):
                return visitor.visitTerm(self)
            else:
                return visitor.visitChildren(self)




    def term(self):

        localctx = MiniGoParser.TermContext(self, self._ctx, self.state)
        self.enterRule(localctx, 104, self.RULE_term)
        self._la = 0 # Token type
        try:
            self.state = 518
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,53,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 507
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==MiniGoParser.SUB_OP:
                    self.state = 506
                    self.match(MiniGoParser.SUB_OP)


                self.state = 509
                self.match(MiniGoParser.INTLIT)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 511
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==MiniGoParser.SUB_OP:
                    self.state = 510
                    self.match(MiniGoParser.SUB_OP)


                self.state = 513
                self.match(MiniGoParser.FLOATLIT)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 514
                self.match(MiniGoParser.BOOLLIT)
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 515
                self.match(MiniGoParser.STRINGLIT)
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 516
                self.match(MiniGoParser.NIL)
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 517
                self.match(MiniGoParser.ID)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MethCallContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def methCallRecv(self):
            return self.getTypedRuleContext(MiniGoParser.MethCallRecvContext,0)


        def ACCESS_OP(self):
            return self.getToken(MiniGoParser.ACCESS_OP, 0)

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def arglist(self):
            return self.getTypedRuleContext(MiniGoParser.ArglistContext,0)


        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_methCall

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMethCall" ):
                return visitor.visitMethCall(self)
            else:
                return visitor.visitChildren(self)




    def methCall(self):

        localctx = MiniGoParser.MethCallContext(self, self._ctx, self.state)
        self.enterRule(localctx, 106, self.RULE_methCall)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 520
            self.methCallRecv()
            self.state = 521
            self.match(MiniGoParser.ACCESS_OP)
            self.state = 522
            self.match(MiniGoParser.ID)
            self.state = 523
            self.match(MiniGoParser.T__7)
            self.state = 525
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__7) | (1 << MiniGoParser.T__14) | (1 << MiniGoParser.NIL) | (1 << MiniGoParser.BOOLLIT) | (1 << MiniGoParser.ID) | (1 << MiniGoParser.SUB_OP) | (1 << MiniGoParser.NOT_OP) | (1 << MiniGoParser.INTLIT) | (1 << MiniGoParser.FLOATLIT) | (1 << MiniGoParser.STRINGLIT))) != 0):
                self.state = 524
                self.arglist()


            self.state = 527
            self.match(MiniGoParser.T__8)
            self.state = 529
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,55,self._ctx)
            if la_ == 1:
                self.state = 528
                self.match(MiniGoParser.SEMI)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MethCallRecvContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def funcCall(self):
            return self.getTypedRuleContext(MiniGoParser.FuncCallContext,0)


        def arrayCell(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayCellContext,0)


        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def fieldAccess(self):
            return self.getTypedRuleContext(MiniGoParser.FieldAccessContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_methCallRecv

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMethCallRecv" ):
                return visitor.visitMethCallRecv(self)
            else:
                return visitor.visitChildren(self)




    def methCallRecv(self):

        localctx = MiniGoParser.MethCallRecvContext(self, self._ctx, self.state)
        self.enterRule(localctx, 108, self.RULE_methCallRecv)
        try:
            self.state = 539
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,56,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 531
                self.match(MiniGoParser.T__7)
                self.state = 532
                self.expr(0)
                self.state = 533
                self.match(MiniGoParser.T__8)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 535
                self.funcCall()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 536
                self.arrayCell()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 537
                self.match(MiniGoParser.ID)
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 538
                self.fieldAccess()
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


        def term(self):
            return self.getTypedRuleContext(MiniGoParser.TermContext,0)


        def arrayLiteral(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayLiteralContext,0)


        def structLiteral(self):
            return self.getTypedRuleContext(MiniGoParser.StructLiteralContext,0)


        def methCall(self):
            return self.getTypedRuleContext(MiniGoParser.MethCallContext,0)


        def methCallRecv(self):
            return self.getTypedRuleContext(MiniGoParser.MethCallRecvContext,0)


        def fieldAccessRecv(self):
            return self.getTypedRuleContext(MiniGoParser.FieldAccessRecvContext,0)


        def arrayCellArr(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayCellArrContext,0)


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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpr" ):
                return visitor.visitExpr(self)
            else:
                return visitor.visitChildren(self)



    def expr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = MiniGoParser.ExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 110
        self.enterRecursionRule(localctx, 110, self.RULE_expr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 555
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,57,self._ctx)
            if la_ == 1:
                self.state = 542
                self.match(MiniGoParser.NOT_OP)
                self.state = 543
                self.expr(9)
                pass

            elif la_ == 2:
                self.state = 544
                self.match(MiniGoParser.T__7)
                self.state = 545
                self.expr(0)
                self.state = 546
                self.match(MiniGoParser.T__8)
                pass

            elif la_ == 3:
                self.state = 548
                self.term()
                pass

            elif la_ == 4:
                self.state = 549
                self.arrayLiteral()
                pass

            elif la_ == 5:
                self.state = 550
                self.structLiteral()
                pass

            elif la_ == 6:
                self.state = 551
                self.methCall()
                pass

            elif la_ == 7:
                self.state = 552
                self.methCallRecv()
                pass

            elif la_ == 8:
                self.state = 553
                self.fieldAccessRecv()
                pass

            elif la_ == 9:
                self.state = 554
                self.arrayCellArr()
                pass


            self._ctx.stop = self._input.LT(-1)
            self.state = 571
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,59,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 569
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,58,self._ctx)
                    if la_ == 1:
                        localctx = MiniGoParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 557
                        if not self.precpred(self._ctx, 13):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 13)")
                        self.state = 558
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.MUL_OP) | (1 << MiniGoParser.DIV_OP) | (1 << MiniGoParser.MOD_OP))) != 0)):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 559
                        self.expr(14)
                        pass

                    elif la_ == 2:
                        localctx = MiniGoParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 560
                        if not self.precpred(self._ctx, 12):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 12)")
                        self.state = 561
                        _la = self._input.LA(1)
                        if not(_la==MiniGoParser.ADD_OP or _la==MiniGoParser.SUB_OP):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 562
                        self.expr(13)
                        pass

                    elif la_ == 3:
                        localctx = MiniGoParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 563
                        if not self.precpred(self._ctx, 11):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 11)")
                        self.state = 564
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.EQ_OP) | (1 << MiniGoParser.NEQ_OP) | (1 << MiniGoParser.LT_OP) | (1 << MiniGoParser.LTEQ_OP) | (1 << MiniGoParser.GT_OP) | (1 << MiniGoParser.GTEQ_OP))) != 0)):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 565
                        self.expr(12)
                        pass

                    elif la_ == 4:
                        localctx = MiniGoParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 566
                        if not self.precpred(self._ctx, 10):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 10)")
                        self.state = 567
                        _la = self._input.LA(1)
                        if not(_la==MiniGoParser.AND_OP or _la==MiniGoParser.OR_OP):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 568
                        self.expr(11)
                        pass

             
                self.state = 573
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,59,self._ctx)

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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArglist" ):
                return visitor.visitArglist(self)
            else:
                return visitor.visitChildren(self)




    def arglist(self):

        localctx = MiniGoParser.ArglistContext(self, self._ctx, self.state)
        self.enterRule(localctx, 112, self.RULE_arglist)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 574
            self.expr(0)
            self.state = 579
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==MiniGoParser.T__3:
                self.state = 575
                self.match(MiniGoParser.T__3)
                self.state = 576
                self.expr(0)
                self.state = 581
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
        self._predicates[55] = self.expr_sempred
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
         




