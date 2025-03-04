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
        buf.write("\u01ce\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\4\6\t\6\4\7\t\7")
        buf.write("\4\b\t\b\4\t\t\t\4\n\t\n\4\13\t\13\4\f\t\f\4\r\t\r\4\16")
        buf.write("\t\16\4\17\t\17\4\20\t\20\4\21\t\21\4\22\t\22\4\23\t\23")
        buf.write("\4\24\t\24\4\25\t\25\4\26\t\26\4\27\t\27\4\30\t\30\4\31")
        buf.write("\t\31\4\32\t\32\4\33\t\33\4\34\t\34\4\35\t\35\4\36\t\36")
        buf.write("\3\2\6\2>\n\2\r\2\16\2?\3\2\3\2\3\3\3\3\3\3\3\3\5\3H\n")
        buf.write("\3\3\4\3\4\3\4\7\4M\n\4\f\4\16\4P\13\4\3\4\3\4\3\4\3\4")
        buf.write("\3\4\3\4\7\4X\n\4\f\4\16\4[\13\4\3\4\5\4^\n\4\3\4\3\4")
        buf.write("\3\4\3\4\7\4d\n\4\f\4\16\4g\13\4\3\4\5\4j\n\4\3\4\3\4")
        buf.write("\3\4\3\4\3\4\5\4q\n\4\3\4\3\4\3\5\3\5\3\5\3\5\3\5\3\5")
        buf.write("\3\6\3\6\3\6\3\6\5\6\177\n\6\3\7\3\7\3\7\3\7\3\7\3\7\3")
        buf.write("\7\3\7\3\7\5\7\u008a\n\7\3\b\3\b\3\b\3\b\7\b\u0090\n\b")
        buf.write("\f\b\16\b\u0093\13\b\3\b\3\b\3\t\3\t\3\t\3\t\3\t\7\t\u009c")
        buf.write("\n\t\f\t\16\t\u009f\13\t\3\t\3\t\5\t\u00a3\n\t\3\t\3\t")
        buf.write("\3\n\3\n\3\n\3\n\3\n\3\n\7\n\u00ad\n\n\f\n\16\n\u00b0")
        buf.write("\13\n\3\n\3\n\3\n\3\13\3\13\3\13\3\13\3\13\5\13\u00ba")
        buf.write("\n\13\3\13\3\13\5\13\u00be\n\13\3\13\7\13\u00c1\n\13\f")
        buf.write("\13\16\13\u00c4\13\13\3\13\3\13\3\13\3\f\3\f\3\f\3\f\3")
        buf.write("\f\5\f\u00ce\n\f\3\f\3\f\3\f\5\f\u00d3\n\f\3\f\3\f\5\f")
        buf.write("\u00d7\n\f\3\f\3\f\3\r\3\r\3\r\7\r\u00de\n\r\f\r\16\r")
        buf.write("\u00e1\13\r\3\16\3\16\3\16\7\16\u00e6\n\16\f\16\16\16")
        buf.write("\u00e9\13\16\3\16\3\16\3\17\3\17\3\17\3\17\3\17\3\17\5")
        buf.write("\17\u00f3\n\17\3\20\3\20\3\20\6\20\u00f8\n\20\r\20\16")
        buf.write("\20\u00f9\3\20\5\20\u00fd\n\20\3\20\5\20\u0100\n\20\3")
        buf.write("\21\3\21\3\21\3\21\7\21\u0106\n\21\f\21\16\21\u0109\13")
        buf.write("\21\3\21\3\21\3\21\5\21\u010e\n\21\3\21\3\21\3\21\5\21")
        buf.write("\u0113\n\21\7\21\u0115\n\21\f\21\16\21\u0118\13\21\5\21")
        buf.write("\u011a\n\21\3\21\3\21\3\22\3\22\7\22\u0120\n\22\f\22\16")
        buf.write("\22\u0123\13\22\3\22\3\22\5\22\u0127\n\22\3\23\3\23\3")
        buf.write("\24\3\24\3\24\3\24\3\24\3\24\3\24\3\24\5\24\u0133\n\24")
        buf.write("\3\25\3\25\3\25\3\25\5\25\u0139\n\25\3\26\3\26\3\26\3")
        buf.write("\26\3\26\5\26\u0140\n\26\3\27\3\27\3\27\3\27\3\27\3\27")
        buf.write("\3\27\3\27\7\27\u014a\n\27\f\27\16\27\u014d\13\27\3\27")
        buf.write("\3\27\5\27\u0151\n\27\3\30\3\30\3\30\3\30\3\30\3\30\3")
        buf.write("\30\3\30\3\30\3\30\5\30\u015d\n\30\3\30\3\30\3\30\5\30")
        buf.write("\u0162\n\30\3\30\3\30\3\30\5\30\u0167\n\30\3\30\3\30\3")
        buf.write("\31\3\31\5\31\u016d\n\31\3\32\3\32\5\32\u0171\n\32\3\33")
        buf.write("\3\33\5\33\u0175\n\33\3\33\5\33\u0178\n\33\3\34\3\34\3")
        buf.write("\34\5\34\u017d\n\34\3\34\3\34\5\34\u0181\n\34\3\34\3\34")
        buf.write("\5\34\u0185\n\34\3\35\3\35\3\35\3\35\3\35\3\35\3\35\3")
        buf.write("\35\3\35\3\35\3\35\5\35\u0192\n\35\3\35\3\35\5\35\u0196")
        buf.write("\n\35\3\35\3\35\3\35\5\35\u019b\n\35\3\35\3\35\3\35\3")
        buf.write("\35\5\35\u01a1\n\35\3\35\5\35\u01a4\n\35\3\35\5\35\u01a7")
        buf.write("\n\35\3\35\3\35\5\35\u01ab\n\35\3\35\3\35\3\35\3\35\3")
        buf.write("\35\3\35\5\35\u01b3\n\35\3\35\3\35\3\35\3\35\3\35\3\35")
        buf.write("\3\35\3\35\3\35\3\35\3\35\3\35\7\35\u01c1\n\35\f\35\16")
        buf.write("\35\u01c4\13\35\3\36\3\36\3\36\7\36\u01c9\n\36\f\36\16")
        buf.write("\36\u01cc\13\36\3\36\2\38\37\2\4\6\b\n\f\16\20\22\24\26")
        buf.write("\30\32\34\36 \"$&(*,.\60\62\64\668:\2\t\4\2==AA\4\2\64")
        buf.write("\64\66\66\3\2\24\31\3\2\37!\3\2\"#\3\2$)\3\2*+\2\u020c")
        buf.write("\2=\3\2\2\2\4G\3\2\2\2\6I\3\2\2\2\bt\3\2\2\2\nz\3\2\2")
        buf.write("\2\f\u0080\3\2\2\2\16\u008b\3\2\2\2\20\u0096\3\2\2\2\22")
        buf.write("\u00a6\3\2\2\2\24\u00b4\3\2\2\2\26\u00c8\3\2\2\2\30\u00da")
        buf.write("\3\2\2\2\32\u00e2\3\2\2\2\34\u00f2\3\2\2\2\36\u00f7\3")
        buf.write("\2\2\2 \u0101\3\2\2\2\"\u011d\3\2\2\2$\u0128\3\2\2\2&")
        buf.write("\u0132\3\2\2\2(\u0134\3\2\2\2*\u013f\3\2\2\2,\u0141\3")
        buf.write("\2\2\2.\u0152\3\2\2\2\60\u016a\3\2\2\2\62\u016e\3\2\2")
        buf.write("\2\64\u0172\3\2\2\2\66\u0179\3\2\2\28\u01b2\3\2\2\2:\u01c5")
        buf.write("\3\2\2\2<>\5&\24\2=<\3\2\2\2>?\3\2\2\2?=\3\2\2\2?@\3\2")
        buf.write("\2\2@A\3\2\2\2AB\7\2\2\3B\3\3\2\2\2CH\5\6\4\2DH\5\b\5")
        buf.write("\2EH\5\n\6\2FH\5\26\f\2GC\3\2\2\2GD\3\2\2\2GE\3\2\2\2")
        buf.write("GF\3\2\2\2H\5\3\2\2\2IN\7\3\2\2JK\7\64\2\2KM\7\4\2\2L")
        buf.write("J\3\2\2\2MP\3\2\2\2NL\3\2\2\2NO\3\2\2\2OQ\3\2\2\2PN\3")
        buf.write("\2\2\2Qp\7\64\2\2R]\5\34\17\2SY\7\5\2\2TU\58\35\2UV\7")
        buf.write("\4\2\2VX\3\2\2\2WT\3\2\2\2X[\3\2\2\2YW\3\2\2\2YZ\3\2\2")
        buf.write("\2Z\\\3\2\2\2[Y\3\2\2\2\\^\58\35\2]S\3\2\2\2]^\3\2\2\2")
        buf.write("^j\3\2\2\2_e\7\5\2\2`a\58\35\2ab\7\4\2\2bd\3\2\2\2c`\3")
        buf.write("\2\2\2dg\3\2\2\2ec\3\2\2\2ef\3\2\2\2fh\3\2\2\2ge\3\2\2")
        buf.write("\2hj\58\35\2iR\3\2\2\2i_\3\2\2\2jq\3\2\2\2kl\7\5\2\2l")
        buf.write("q\5\36\20\2mn\7\64\2\2no\7\5\2\2oq\5\20\t\2pi\3\2\2\2")
        buf.write("pk\3\2\2\2pm\3\2\2\2qr\3\2\2\2rs\t\2\2\2s\7\3\2\2\2tu")
        buf.write("\7\6\2\2uv\7\64\2\2vw\7\5\2\2wx\58\35\2xy\t\2\2\2y\t\3")
        buf.write("\2\2\2z{\7\7\2\2{~\7\64\2\2|\177\5\22\n\2}\177\5\24\13")
        buf.write("\2~|\3\2\2\2~}\3\2\2\2\177\13\3\2\2\2\u0080\u0081\7\64")
        buf.write("\2\2\u0081\u0089\7\b\2\2\u0082\u008a\7\66\2\2\u0083\u008a")
        buf.write("\7\67\2\2\u0084\u008a\78\2\2\u0085\u008a\7\62\2\2\u0086")
        buf.write("\u008a\7\60\2\2\u0087\u008a\5\36\20\2\u0088\u008a\5\16")
        buf.write("\b\2\u0089\u0082\3\2\2\2\u0089\u0083\3\2\2\2\u0089\u0084")
        buf.write("\3\2\2\2\u0089\u0085\3\2\2\2\u0089\u0086\3\2\2\2\u0089")
        buf.write("\u0087\3\2\2\2\u0089\u0088\3\2\2\2\u008a\r\3\2\2\2\u008b")
        buf.write("\u008c\7;\2\2\u008c\u0091\58\35\2\u008d\u008e\7\4\2\2")
        buf.write("\u008e\u0090\58\35\2\u008f\u008d\3\2\2\2\u0090\u0093\3")
        buf.write("\2\2\2\u0091\u008f\3\2\2\2\u0091\u0092\3\2\2\2\u0092\u0094")
        buf.write("\3\2\2\2\u0093\u0091\3\2\2\2\u0094\u0095\7<\2\2\u0095")
        buf.write("\17\3\2\2\2\u0096\u0097\7\64\2\2\u0097\u00a2\7;\2\2\u0098")
        buf.write("\u0099\5\f\7\2\u0099\u009a\7\4\2\2\u009a\u009c\3\2\2\2")
        buf.write("\u009b\u0098\3\2\2\2\u009c\u009f\3\2\2\2\u009d\u009b\3")
        buf.write("\2\2\2\u009d\u009e\3\2\2\2\u009e\u00a0\3\2\2\2\u009f\u009d")
        buf.write("\3\2\2\2\u00a0\u00a3\5\f\7\2\u00a1\u00a3\3\2\2\2\u00a2")
        buf.write("\u009d\3\2\2\2\u00a2\u00a1\3\2\2\2\u00a3\u00a4\3\2\2\2")
        buf.write("\u00a4\u00a5\7<\2\2\u00a5\21\3\2\2\2\u00a6\u00a7\7\t\2")
        buf.write("\2\u00a7\u00ae\7;\2\2\u00a8\u00a9\7\64\2\2\u00a9\u00aa")
        buf.write("\5\34\17\2\u00aa\u00ab\t\2\2\2\u00ab\u00ad\3\2\2\2\u00ac")
        buf.write("\u00a8\3\2\2\2\u00ad\u00b0\3\2\2\2\u00ae\u00ac\3\2\2\2")
        buf.write("\u00ae\u00af\3\2\2\2\u00af\u00b1\3\2\2\2\u00b0\u00ae\3")
        buf.write("\2\2\2\u00b1\u00b2\7<\2\2\u00b2\u00b3\t\2\2\2\u00b3\23")
        buf.write("\3\2\2\2\u00b4\u00b5\7\n\2\2\u00b5\u00c2\7;\2\2\u00b6")
        buf.write("\u00b7\7\64\2\2\u00b7\u00b9\7\13\2\2\u00b8\u00ba\5\30")
        buf.write("\r\2\u00b9\u00b8\3\2\2\2\u00b9\u00ba\3\2\2\2\u00ba\u00bb")
        buf.write("\3\2\2\2\u00bb\u00bd\7\f\2\2\u00bc\u00be\5\34\17\2\u00bd")
        buf.write("\u00bc\3\2\2\2\u00bd\u00be\3\2\2\2\u00be\u00bf\3\2\2\2")
        buf.write("\u00bf\u00c1\t\2\2\2\u00c0\u00b6\3\2\2\2\u00c1\u00c4\3")
        buf.write("\2\2\2\u00c2\u00c0\3\2\2\2\u00c2\u00c3\3\2\2\2\u00c3\u00c5")
        buf.write("\3\2\2\2\u00c4\u00c2\3\2\2\2\u00c5\u00c6\7<\2\2\u00c6")
        buf.write("\u00c7\t\2\2\2\u00c7\25\3\2\2\2\u00c8\u00cd\7\r\2\2\u00c9")
        buf.write("\u00ca\7\13\2\2\u00ca\u00cb\7\64\2\2\u00cb\u00cc\7\64")
        buf.write("\2\2\u00cc\u00ce\7\f\2\2\u00cd\u00c9\3\2\2\2\u00cd\u00ce")
        buf.write("\3\2\2\2\u00ce\u00cf\3\2\2\2\u00cf\u00d0\7\64\2\2\u00d0")
        buf.write("\u00d2\7\13\2\2\u00d1\u00d3\5\30\r\2\u00d2\u00d1\3\2\2")
        buf.write("\2\u00d2\u00d3\3\2\2\2\u00d3\u00d4\3\2\2\2\u00d4\u00d6")
        buf.write("\7\f\2\2\u00d5\u00d7\5\34\17\2\u00d6\u00d5\3\2\2\2\u00d6")
        buf.write("\u00d7\3\2\2\2\u00d7\u00d8\3\2\2\2\u00d8\u00d9\5\"\22")
        buf.write("\2\u00d9\27\3\2\2\2\u00da\u00df\5\32\16\2\u00db\u00dc")
        buf.write("\7\4\2\2\u00dc\u00de\5\32\16\2\u00dd\u00db\3\2\2\2\u00de")
        buf.write("\u00e1\3\2\2\2\u00df\u00dd\3\2\2\2\u00df\u00e0\3\2\2\2")
        buf.write("\u00e0\31\3\2\2\2\u00e1\u00df\3\2\2\2\u00e2\u00e7\7\64")
        buf.write("\2\2\u00e3\u00e4\7\4\2\2\u00e4\u00e6\7\64\2\2\u00e5\u00e3")
        buf.write("\3\2\2\2\u00e6\u00e9\3\2\2\2\u00e7\u00e5\3\2\2\2\u00e7")
        buf.write("\u00e8\3\2\2\2\u00e8\u00ea\3\2\2\2\u00e9\u00e7\3\2\2\2")
        buf.write("\u00ea\u00eb\5\34\17\2\u00eb\33\3\2\2\2\u00ec\u00f3\7")
        buf.write("\16\2\2\u00ed\u00f3\7\17\2\2\u00ee\u00f3\7\61\2\2\u00ef")
        buf.write("\u00f3\7\20\2\2\u00f0\u00f3\7\64\2\2\u00f1\u00f3\5\36")
        buf.write("\20\2\u00f2\u00ec\3\2\2\2\u00f2\u00ed\3\2\2\2\u00f2\u00ee")
        buf.write("\3\2\2\2\u00f2\u00ef\3\2\2\2\u00f2\u00f0\3\2\2\2\u00f2")
        buf.write("\u00f1\3\2\2\2\u00f3\35\3\2\2\2\u00f4\u00f5\7\21\2\2\u00f5")
        buf.write("\u00f6\t\3\2\2\u00f6\u00f8\7\22\2\2\u00f7\u00f4\3\2\2")
        buf.write("\2\u00f8\u00f9\3\2\2\2\u00f9\u00f7\3\2\2\2\u00f9\u00fa")
        buf.write("\3\2\2\2\u00fa\u00fc\3\2\2\2\u00fb\u00fd\5\34\17\2\u00fc")
        buf.write("\u00fb\3\2\2\2\u00fc\u00fd\3\2\2\2\u00fd\u00ff\3\2\2\2")
        buf.write("\u00fe\u0100\5 \21\2\u00ff\u00fe\3\2\2\2\u00ff\u0100\3")
        buf.write("\2\2\2\u0100\37\3\2\2\2\u0101\u0119\7;\2\2\u0102\u0103")
        buf.write("\5 \21\2\u0103\u0104\7\4\2\2\u0104\u0106\3\2\2\2\u0105")
        buf.write("\u0102\3\2\2\2\u0106\u0109\3\2\2\2\u0107\u0105\3\2\2\2")
        buf.write("\u0107\u0108\3\2\2\2\u0108\u010a\3\2\2\2\u0109\u0107\3")
        buf.write("\2\2\2\u010a\u011a\5 \21\2\u010b\u010e\5\20\t\2\u010c")
        buf.write("\u010e\58\35\2\u010d\u010b\3\2\2\2\u010d\u010c\3\2\2\2")
        buf.write("\u010e\u0116\3\2\2\2\u010f\u0112\7\4\2\2\u0110\u0113\5")
        buf.write("8\35\2\u0111\u0113\5\20\t\2\u0112\u0110\3\2\2\2\u0112")
        buf.write("\u0111\3\2\2\2\u0113\u0115\3\2\2\2\u0114\u010f\3\2\2\2")
        buf.write("\u0115\u0118\3\2\2\2\u0116\u0114\3\2\2\2\u0116\u0117\3")
        buf.write("\2\2\2\u0117\u011a\3\2\2\2\u0118\u0116\3\2\2\2\u0119\u0107")
        buf.write("\3\2\2\2\u0119\u010d\3\2\2\2\u011a\u011b\3\2\2\2\u011b")
        buf.write("\u011c\7<\2\2\u011c!\3\2\2\2\u011d\u0121\7;\2\2\u011e")
        buf.write("\u0120\5&\24\2\u011f\u011e\3\2\2\2\u0120\u0123\3\2\2\2")
        buf.write("\u0121\u011f\3\2\2\2\u0121\u0122\3\2\2\2\u0122\u0124\3")
        buf.write("\2\2\2\u0123\u0121\3\2\2\2\u0124\u0126\7<\2\2\u0125\u0127")
        buf.write("\7=\2\2\u0126\u0125\3\2\2\2\u0126\u0127\3\2\2\2\u0127")
        buf.write("#\3\2\2\2\u0128\u0129\7\23\2\2\u0129%\3\2\2\2\u012a\u0133")
        buf.write("\5\4\3\2\u012b\u0133\5(\25\2\u012c\u0133\5,\27\2\u012d")
        buf.write("\u0133\5.\30\2\u012e\u0133\5\60\31\2\u012f\u0133\5\62")
        buf.write("\32\2\u0130\u0133\5\64\33\2\u0131\u0133\5\66\34\2\u0132")
        buf.write("\u012a\3\2\2\2\u0132\u012b\3\2\2\2\u0132\u012c\3\2\2\2")
        buf.write("\u0132\u012d\3\2\2\2\u0132\u012e\3\2\2\2\u0132\u012f\3")
        buf.write("\2\2\2\u0132\u0130\3\2\2\2\u0132\u0131\3\2\2\2\u0133\'")
        buf.write("\3\2\2\2\u0134\u0135\5*\26\2\u0135\u0136\t\4\2\2\u0136")
        buf.write("\u0138\58\35\2\u0137\u0139\7=\2\2\u0138\u0137\3\2\2\2")
        buf.write("\u0138\u0139\3\2\2\2\u0139)\3\2\2\2\u013a\u0140\7\64\2")
        buf.write("\2\u013b\u0140\58\35\2\u013c\u013d\7\64\2\2\u013d\u013e")
        buf.write("\7\32\2\2\u013e\u0140\7\64\2\2\u013f\u013a\3\2\2\2\u013f")
        buf.write("\u013b\3\2\2\2\u013f\u013c\3\2\2\2\u0140+\3\2\2\2\u0141")
        buf.write("\u0142\7\33\2\2\u0142\u0143\58\35\2\u0143\u014b\5\"\22")
        buf.write("\2\u0144\u0145\7\34\2\2\u0145\u0146\7\33\2\2\u0146\u0147")
        buf.write("\58\35\2\u0147\u0148\5\"\22\2\u0148\u014a\3\2\2\2\u0149")
        buf.write("\u0144\3\2\2\2\u014a\u014d\3\2\2\2\u014b\u0149\3\2\2\2")
        buf.write("\u014b\u014c\3\2\2\2\u014c\u0150\3\2\2\2\u014d\u014b\3")
        buf.write("\2\2\2\u014e\u014f\7\34\2\2\u014f\u0151\5\"\22\2\u0150")
        buf.write("\u014e\3\2\2\2\u0150\u0151\3\2\2\2\u0151-\3\2\2\2\u0152")
        buf.write("\u0166\7\35\2\2\u0153\u0154\5(\25\2\u0154\u0155\7=\2\2")
        buf.write("\u0155\u0156\58\35\2\u0156\u0157\7=\2\2\u0157\u0158\5")
        buf.write("(\25\2\u0158\u0167\3\2\2\2\u0159\u0167\58\35\2\u015a\u015d")
        buf.write("\7\64\2\2\u015b\u015d\5$\23\2\u015c\u015a\3\2\2\2\u015c")
        buf.write("\u015b\3\2\2\2\u015d\u015e\3\2\2\2\u015e\u0161\7\4\2\2")
        buf.write("\u015f\u0162\7\64\2\2\u0160\u0162\5$\23\2\u0161\u015f")
        buf.write("\3\2\2\2\u0161\u0160\3\2\2\2\u0162\u0163\3\2\2\2\u0163")
        buf.write("\u0164\7\24\2\2\u0164\u0165\7\36\2\2\u0165\u0167\7\64")
        buf.write("\2\2\u0166\u0153\3\2\2\2\u0166\u0159\3\2\2\2\u0166\u015c")
        buf.write("\3\2\2\2\u0167\u0168\3\2\2\2\u0168\u0169\5\"\22\2\u0169")
        buf.write("/\3\2\2\2\u016a\u016c\7.\2\2\u016b\u016d\7=\2\2\u016c")
        buf.write("\u016b\3\2\2\2\u016c\u016d\3\2\2\2\u016d\61\3\2\2\2\u016e")
        buf.write("\u0170\7/\2\2\u016f\u0171\7=\2\2\u0170\u016f\3\2\2\2\u0170")
        buf.write("\u0171\3\2\2\2\u0171\63\3\2\2\2\u0172\u0174\7-\2\2\u0173")
        buf.write("\u0175\58\35\2\u0174\u0173\3\2\2\2\u0174\u0175\3\2\2\2")
        buf.write("\u0175\u0177\3\2\2\2\u0176\u0178\7=\2\2\u0177\u0176\3")
        buf.write("\2\2\2\u0177\u0178\3\2\2\2\u0178\65\3\2\2\2\u0179\u017c")
        buf.write("\7\64\2\2\u017a\u017b\7\32\2\2\u017b\u017d\7\64\2\2\u017c")
        buf.write("\u017a\3\2\2\2\u017c\u017d\3\2\2\2\u017d\u017e\3\2\2\2")
        buf.write("\u017e\u0180\7\13\2\2\u017f\u0181\5:\36\2\u0180\u017f")
        buf.write("\3\2\2\2\u0180\u0181\3\2\2\2\u0181\u0182\3\2\2\2\u0182")
        buf.write("\u0184\7\f\2\2\u0183\u0185\t\2\2\2\u0184\u0183\3\2\2\2")
        buf.write("\u0184\u0185\3\2\2\2\u0185\67\3\2\2\2\u0186\u0187\b\35")
        buf.write("\1\2\u0187\u0188\7,\2\2\u0188\u01b3\58\35\17\u0189\u018a")
        buf.write("\7\13\2\2\u018a\u018b\58\35\2\u018b\u018c\7\f\2\2\u018c")
        buf.write("\u01b3\3\2\2\2\u018d\u01b3\7\64\2\2\u018e\u018f\7\64\2")
        buf.write("\2\u018f\u0191\7\13\2\2\u0190\u0192\5:\36\2\u0191\u0190")
        buf.write("\3\2\2\2\u0191\u0192\3\2\2\2\u0192\u0193\3\2\2\2\u0193")
        buf.write("\u01b3\7\f\2\2\u0194\u0196\7\64\2\2\u0195\u0194\3\2\2")
        buf.write("\2\u0195\u0196\3\2\2\2\u0196\u0197\3\2\2\2\u0197\u01b3")
        buf.write("\5\36\20\2\u0198\u019a\7\64\2\2\u0199\u019b\5\36\20\2")
        buf.write("\u019a\u0199\3\2\2\2\u019a\u019b\3\2\2\2\u019b\u019c\3")
        buf.write("\2\2\2\u019c\u019d\7\32\2\2\u019d\u01a3\7\64\2\2\u019e")
        buf.write("\u01a0\7\13\2\2\u019f\u01a1\5:\36\2\u01a0\u019f\3\2\2")
        buf.write("\2\u01a0\u01a1\3\2\2\2\u01a1\u01a2\3\2\2\2\u01a2\u01a4")
        buf.write("\7\f\2\2\u01a3\u019e\3\2\2\2\u01a3\u01a4\3\2\2\2\u01a4")
        buf.write("\u01b3\3\2\2\2\u01a5\u01a7\7#\2\2\u01a6\u01a5\3\2\2\2")
        buf.write("\u01a6\u01a7\3\2\2\2\u01a7\u01a8\3\2\2\2\u01a8\u01b3\7")
        buf.write("\66\2\2\u01a9\u01ab\7#\2\2\u01aa\u01a9\3\2\2\2\u01aa\u01ab")
        buf.write("\3\2\2\2\u01ab\u01ac\3\2\2\2\u01ac\u01b3\7\67\2\2\u01ad")
        buf.write("\u01b3\78\2\2\u01ae\u01b3\7\63\2\2\u01af\u01b3\7\62\2")
        buf.write("\2\u01b0\u01b3\7\60\2\2\u01b1\u01b3\5\20\t\2\u01b2\u0186")
        buf.write("\3\2\2\2\u01b2\u0189\3\2\2\2\u01b2\u018d\3\2\2\2\u01b2")
        buf.write("\u018e\3\2\2\2\u01b2\u0195\3\2\2\2\u01b2\u0198\3\2\2\2")
        buf.write("\u01b2\u01a6\3\2\2\2\u01b2\u01aa\3\2\2\2\u01b2\u01ad\3")
        buf.write("\2\2\2\u01b2\u01ae\3\2\2\2\u01b2\u01af\3\2\2\2\u01b2\u01b0")
        buf.write("\3\2\2\2\u01b2\u01b1\3\2\2\2\u01b3\u01c2\3\2\2\2\u01b4")
        buf.write("\u01b5\f\23\2\2\u01b5\u01b6\t\5\2\2\u01b6\u01c1\58\35")
        buf.write("\24\u01b7\u01b8\f\22\2\2\u01b8\u01b9\t\6\2\2\u01b9\u01c1")
        buf.write("\58\35\23\u01ba\u01bb\f\21\2\2\u01bb\u01bc\t\7\2\2\u01bc")
        buf.write("\u01c1\58\35\22\u01bd\u01be\f\20\2\2\u01be\u01bf\t\b\2")
        buf.write("\2\u01bf\u01c1\58\35\21\u01c0\u01b4\3\2\2\2\u01c0\u01b7")
        buf.write("\3\2\2\2\u01c0\u01ba\3\2\2\2\u01c0\u01bd\3\2\2\2\u01c1")
        buf.write("\u01c4\3\2\2\2\u01c2\u01c0\3\2\2\2\u01c2\u01c3\3\2\2\2")
        buf.write("\u01c39\3\2\2\2\u01c4\u01c2\3\2\2\2\u01c5\u01ca\58\35")
        buf.write("\2\u01c6\u01c7\7\4\2\2\u01c7\u01c9\58\35\2\u01c8\u01c6")
        buf.write("\3\2\2\2\u01c9\u01cc\3\2\2\2\u01ca\u01c8\3\2\2\2\u01ca")
        buf.write("\u01cb\3\2\2\2\u01cb;\3\2\2\2\u01cc\u01ca\3\2\2\2=?GN")
        buf.write("Y]eip~\u0089\u0091\u009d\u00a2\u00ae\u00b9\u00bd\u00c2")
        buf.write("\u00cd\u00d2\u00d6\u00df\u00e7\u00f2\u00f9\u00fc\u00ff")
        buf.write("\u0107\u010d\u0112\u0116\u0119\u0121\u0126\u0132\u0138")
        buf.write("\u013f\u014b\u0150\u015c\u0161\u0166\u016c\u0170\u0174")
        buf.write("\u0177\u017c\u0180\u0184\u0191\u0195\u019a\u01a0\u01a3")
        buf.write("\u01a6\u01aa\u01b2\u01c0\u01c2\u01ca")
        return buf.getvalue()


class MiniGoParser ( Parser ):

    grammarFileName = "MiniGo.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'var'", "','", "'='", "'const'", "'type'", 
                     "':'", "'struct'", "'interface'", "'('", "')'", "'func'", 
                     "'int'", "'float'", "'string'", "'['", "']'", "'_'", 
                     "':='", "'+='", "'-='", "'*='", "'/='", "'%='", "'.'", 
                     "'if'", "'else'", "'for'", "'range'", "'*'", "'/'", 
                     "'%'", "'+'", "'-'", "'=='", "'!='", "'<'", "'<='", 
                     "'>'", "'>='", "'&&'", "'||'", "'!'", "'return'", "'break'", 
                     "'continue'", "'nil'", "'boolean'", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "'{'", "'}'", 
                     "';'", "<INVALID>", "<INVALID>", "<INVALID>", "'\n'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "RETURN", "BREAK", 
                      "CONTINUE", "NIL", "BOOLEAN", "BOOLLIT", "KEYWORD", 
                      "ID", "OPERATOR", "INTLIT", "FLOATLIT", "STRINGLIT", 
                      "UNCLOSE_STRING", "ILLEGAL_ESCAPE", "LBRACE", "RBRACE", 
                      "SEMI", "SEPARATOR", "WS", "COMMENT", "NEWLINE", "ERROR_CHAR" ]

    RULE_program = 0
    RULE_decl = 1
    RULE_vardecl = 2
    RULE_constdecl = 3
    RULE_typedef = 4
    RULE_funcVar = 5
    RULE_arrayVar = 6
    RULE_objdecl = 7
    RULE_structdecl = 8
    RULE_interfacedecl = 9
    RULE_funcdecl = 10
    RULE_paramlist = 11
    RULE_param = 12
    RULE_datatype = 13
    RULE_arraytype = 14
    RULE_multidimarray = 15
    RULE_block = 16
    RULE_blank_id = 17
    RULE_stmt = 18
    RULE_assignstmt = 19
    RULE_lval = 20
    RULE_ifstmt = 21
    RULE_forstmt = 22
    RULE_breakstmt = 23
    RULE_continuestmt = 24
    RULE_returnstmt = 25
    RULE_callstmt = 26
    RULE_expr = 27
    RULE_arglist = 28

    ruleNames =  [ "program", "decl", "vardecl", "constdecl", "typedef", 
                   "funcVar", "arrayVar", "objdecl", "structdecl", "interfacedecl", 
                   "funcdecl", "paramlist", "param", "datatype", "arraytype", 
                   "multidimarray", "block", "blank_id", "stmt", "assignstmt", 
                   "lval", "ifstmt", "forstmt", "breakstmt", "continuestmt", 
                   "returnstmt", "callstmt", "expr", "arglist" ]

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
    T__21=22
    T__22=23
    T__23=24
    T__24=25
    T__25=26
    T__26=27
    T__27=28
    T__28=29
    T__29=30
    T__30=31
    T__31=32
    T__32=33
    T__33=34
    T__34=35
    T__35=36
    T__36=37
    T__37=38
    T__38=39
    T__39=40
    T__40=41
    T__41=42
    RETURN=43
    BREAK=44
    CONTINUE=45
    NIL=46
    BOOLEAN=47
    BOOLLIT=48
    KEYWORD=49
    ID=50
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

        def stmt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.StmtContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.StmtContext,i)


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
            self.state = 59 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 58
                self.stmt()
                self.state = 61 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__0) | (1 << MiniGoParser.T__3) | (1 << MiniGoParser.T__4) | (1 << MiniGoParser.T__8) | (1 << MiniGoParser.T__10) | (1 << MiniGoParser.T__14) | (1 << MiniGoParser.T__24) | (1 << MiniGoParser.T__26) | (1 << MiniGoParser.T__32) | (1 << MiniGoParser.T__41) | (1 << MiniGoParser.RETURN) | (1 << MiniGoParser.BREAK) | (1 << MiniGoParser.CONTINUE) | (1 << MiniGoParser.NIL) | (1 << MiniGoParser.BOOLLIT) | (1 << MiniGoParser.KEYWORD) | (1 << MiniGoParser.ID) | (1 << MiniGoParser.INTLIT) | (1 << MiniGoParser.FLOATLIT) | (1 << MiniGoParser.STRINGLIT))) != 0)):
                    break

            self.state = 63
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
            self.state = 69
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [MiniGoParser.T__0]:
                self.enterOuterAlt(localctx, 1)
                self.state = 65
                self.vardecl()
                pass
            elif token in [MiniGoParser.T__3]:
                self.enterOuterAlt(localctx, 2)
                self.state = 66
                self.constdecl()
                pass
            elif token in [MiniGoParser.T__4]:
                self.enterOuterAlt(localctx, 3)
                self.state = 67
                self.typedef()
                pass
            elif token in [MiniGoParser.T__10]:
                self.enterOuterAlt(localctx, 4)
                self.state = 68
                self.funcdecl()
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


    class VardeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def NEWLINE(self):
            return self.getToken(MiniGoParser.NEWLINE, 0)

        def arraytype(self):
            return self.getTypedRuleContext(MiniGoParser.ArraytypeContext,0)


        def objdecl(self):
            return self.getTypedRuleContext(MiniGoParser.ObjdeclContext,0)


        def datatype(self):
            return self.getTypedRuleContext(MiniGoParser.DatatypeContext,0)


        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ExprContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ExprContext,i)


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
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 71
            self.match(MiniGoParser.T__0)
            self.state = 76
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,2,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 72
                    self.match(MiniGoParser.ID)
                    self.state = 73
                    self.match(MiniGoParser.T__1) 
                self.state = 78
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,2,self._ctx)

            self.state = 79
            self.match(MiniGoParser.ID)
            self.state = 110
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,7,self._ctx)
            if la_ == 1:
                self.state = 103
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [MiniGoParser.T__11, MiniGoParser.T__12, MiniGoParser.T__13, MiniGoParser.T__14, MiniGoParser.BOOLEAN, MiniGoParser.ID]:
                    self.state = 80
                    self.datatype()
                    self.state = 91
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if _la==MiniGoParser.T__2:
                        self.state = 81
                        self.match(MiniGoParser.T__2)
                        self.state = 87
                        self._errHandler.sync(self)
                        _alt = self._interp.adaptivePredict(self._input,3,self._ctx)
                        while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                            if _alt==1:
                                self.state = 82
                                self.expr(0)
                                self.state = 83
                                self.match(MiniGoParser.T__1) 
                            self.state = 89
                            self._errHandler.sync(self)
                            _alt = self._interp.adaptivePredict(self._input,3,self._ctx)

                        self.state = 90
                        self.expr(0)


                    pass
                elif token in [MiniGoParser.T__2]:
                    self.state = 93
                    self.match(MiniGoParser.T__2)
                    self.state = 99
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,5,self._ctx)
                    while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                        if _alt==1:
                            self.state = 94
                            self.expr(0)
                            self.state = 95
                            self.match(MiniGoParser.T__1) 
                        self.state = 101
                        self._errHandler.sync(self)
                        _alt = self._interp.adaptivePredict(self._input,5,self._ctx)

                    self.state = 102
                    self.expr(0)
                    pass
                else:
                    raise NoViableAltException(self)

                pass

            elif la_ == 2:
                self.state = 105
                self.match(MiniGoParser.T__2)
                self.state = 106
                self.arraytype()
                pass

            elif la_ == 3:
                self.state = 107
                self.match(MiniGoParser.ID)
                self.state = 108
                self.match(MiniGoParser.T__2)
                self.state = 109
                self.objdecl()
                pass


            self.state = 112
            _la = self._input.LA(1)
            if not(_la==MiniGoParser.SEMI or _la==MiniGoParser.NEWLINE):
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


    class ConstdeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def NEWLINE(self):
            return self.getToken(MiniGoParser.NEWLINE, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_constdecl

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConstdecl" ):
                return visitor.visitConstdecl(self)
            else:
                return visitor.visitChildren(self)




    def constdecl(self):

        localctx = MiniGoParser.ConstdeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_constdecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 114
            self.match(MiniGoParser.T__3)
            self.state = 115
            self.match(MiniGoParser.ID)
            self.state = 116
            self.match(MiniGoParser.T__2)
            self.state = 117
            self.expr(0)
            self.state = 118
            _la = self._input.LA(1)
            if not(_la==MiniGoParser.SEMI or _la==MiniGoParser.NEWLINE):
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTypedef" ):
                return visitor.visitTypedef(self)
            else:
                return visitor.visitChildren(self)




    def typedef(self):

        localctx = MiniGoParser.TypedefContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_typedef)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 120
            self.match(MiniGoParser.T__4)
            self.state = 121
            self.match(MiniGoParser.ID)
            self.state = 124
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [MiniGoParser.T__6]:
                self.state = 122
                self.structdecl()
                pass
            elif token in [MiniGoParser.T__7]:
                self.state = 123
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

        def arraytype(self):
            return self.getTypedRuleContext(MiniGoParser.ArraytypeContext,0)


        def arrayVar(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayVarContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_funcVar

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFuncVar" ):
                return visitor.visitFuncVar(self)
            else:
                return visitor.visitChildren(self)




    def funcVar(self):

        localctx = MiniGoParser.FuncVarContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_funcVar)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 126
            self.match(MiniGoParser.ID)
            self.state = 127
            self.match(MiniGoParser.T__5)
            self.state = 135
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [MiniGoParser.INTLIT]:
                self.state = 128
                self.match(MiniGoParser.INTLIT)
                pass
            elif token in [MiniGoParser.FLOATLIT]:
                self.state = 129
                self.match(MiniGoParser.FLOATLIT)
                pass
            elif token in [MiniGoParser.STRINGLIT]:
                self.state = 130
                self.match(MiniGoParser.STRINGLIT)
                pass
            elif token in [MiniGoParser.BOOLLIT]:
                self.state = 131
                self.match(MiniGoParser.BOOLLIT)
                pass
            elif token in [MiniGoParser.NIL]:
                self.state = 132
                self.match(MiniGoParser.NIL)
                pass
            elif token in [MiniGoParser.T__14]:
                self.state = 133
                self.arraytype()
                pass
            elif token in [MiniGoParser.LBRACE]:
                self.state = 134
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArrayVar" ):
                return visitor.visitArrayVar(self)
            else:
                return visitor.visitChildren(self)




    def arrayVar(self):

        localctx = MiniGoParser.ArrayVarContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_arrayVar)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 137
            self.match(MiniGoParser.LBRACE)
            self.state = 138
            self.expr(0)
            self.state = 143
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==MiniGoParser.T__1:
                self.state = 139
                self.match(MiniGoParser.T__1)
                self.state = 140
                self.expr(0)
                self.state = 145
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 146
            self.match(MiniGoParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ObjdeclContext(ParserRuleContext):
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
            return MiniGoParser.RULE_objdecl

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitObjdecl" ):
                return visitor.visitObjdecl(self)
            else:
                return visitor.visitChildren(self)




    def objdecl(self):

        localctx = MiniGoParser.ObjdeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_objdecl)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 148
            self.match(MiniGoParser.ID)
            self.state = 149
            self.match(MiniGoParser.LBRACE)
            self.state = 160
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [MiniGoParser.ID]:
                self.state = 155
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,11,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 150
                        self.funcVar()
                        self.state = 151
                        self.match(MiniGoParser.T__1) 
                    self.state = 157
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,11,self._ctx)

                self.state = 158
                self.funcVar()
                pass
            elif token in [MiniGoParser.RBRACE]:
                pass
            else:
                raise NoViableAltException(self)

            self.state = 162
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStructdecl" ):
                return visitor.visitStructdecl(self)
            else:
                return visitor.visitChildren(self)




    def structdecl(self):

        localctx = MiniGoParser.StructdeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_structdecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 164
            self.match(MiniGoParser.T__6)
            self.state = 165
            self.match(MiniGoParser.LBRACE)
            self.state = 172
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==MiniGoParser.ID:
                self.state = 166
                self.match(MiniGoParser.ID)
                self.state = 167
                self.datatype()
                self.state = 168
                _la = self._input.LA(1)
                if not(_la==MiniGoParser.SEMI or _la==MiniGoParser.NEWLINE):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 174
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 175
            self.match(MiniGoParser.RBRACE)
            self.state = 176
            _la = self._input.LA(1)
            if not(_la==MiniGoParser.SEMI or _la==MiniGoParser.NEWLINE):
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

        def paramlist(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ParamlistContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ParamlistContext,i)


        def datatype(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.DatatypeContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.DatatypeContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_interfacedecl

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInterfacedecl" ):
                return visitor.visitInterfacedecl(self)
            else:
                return visitor.visitChildren(self)




    def interfacedecl(self):

        localctx = MiniGoParser.InterfacedeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_interfacedecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 178
            self.match(MiniGoParser.T__7)
            self.state = 179
            self.match(MiniGoParser.LBRACE)
            self.state = 192
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==MiniGoParser.ID:
                self.state = 180
                self.match(MiniGoParser.ID)
                self.state = 181
                self.match(MiniGoParser.T__8)
                self.state = 183
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==MiniGoParser.ID:
                    self.state = 182
                    self.paramlist()


                self.state = 185
                self.match(MiniGoParser.T__9)
                self.state = 187
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__11) | (1 << MiniGoParser.T__12) | (1 << MiniGoParser.T__13) | (1 << MiniGoParser.T__14) | (1 << MiniGoParser.BOOLEAN) | (1 << MiniGoParser.ID))) != 0):
                    self.state = 186
                    self.datatype()


                self.state = 189
                _la = self._input.LA(1)
                if not(_la==MiniGoParser.SEMI or _la==MiniGoParser.NEWLINE):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 194
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 195
            self.match(MiniGoParser.RBRACE)
            self.state = 196
            _la = self._input.LA(1)
            if not(_la==MiniGoParser.SEMI or _la==MiniGoParser.NEWLINE):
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
            return MiniGoParser.RULE_funcdecl

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFuncdecl" ):
                return visitor.visitFuncdecl(self)
            else:
                return visitor.visitChildren(self)




    def funcdecl(self):

        localctx = MiniGoParser.FuncdeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_funcdecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 198
            self.match(MiniGoParser.T__10)
            self.state = 203
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.T__8:
                self.state = 199
                self.match(MiniGoParser.T__8)
                self.state = 200
                self.match(MiniGoParser.ID)
                self.state = 201
                self.match(MiniGoParser.ID)
                self.state = 202
                self.match(MiniGoParser.T__9)


            self.state = 205
            self.match(MiniGoParser.ID)
            self.state = 206
            self.match(MiniGoParser.T__8)
            self.state = 208
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.ID:
                self.state = 207
                self.paramlist()


            self.state = 210
            self.match(MiniGoParser.T__9)
            self.state = 212
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__11) | (1 << MiniGoParser.T__12) | (1 << MiniGoParser.T__13) | (1 << MiniGoParser.T__14) | (1 << MiniGoParser.BOOLEAN) | (1 << MiniGoParser.ID))) != 0):
                self.state = 211
                self.datatype()


            self.state = 214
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

        def param(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ParamContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ParamContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_paramlist

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParamlist" ):
                return visitor.visitParamlist(self)
            else:
                return visitor.visitChildren(self)




    def paramlist(self):

        localctx = MiniGoParser.ParamlistContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_paramlist)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 216
            self.param()
            self.state = 221
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==MiniGoParser.T__1:
                self.state = 217
                self.match(MiniGoParser.T__1)
                self.state = 218
                self.param()
                self.state = 223
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ParamContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

        def datatype(self):
            return self.getTypedRuleContext(MiniGoParser.DatatypeContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_param

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParam" ):
                return visitor.visitParam(self)
            else:
                return visitor.visitChildren(self)




    def param(self):

        localctx = MiniGoParser.ParamContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_param)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 224
            self.match(MiniGoParser.ID)
            self.state = 229
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==MiniGoParser.T__1:
                self.state = 225
                self.match(MiniGoParser.T__1)
                self.state = 226
                self.match(MiniGoParser.ID)
                self.state = 231
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 232
            self.datatype()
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

        def BOOLEAN(self):
            return self.getToken(MiniGoParser.BOOLEAN, 0)

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def arraytype(self):
            return self.getTypedRuleContext(MiniGoParser.ArraytypeContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_datatype

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDatatype" ):
                return visitor.visitDatatype(self)
            else:
                return visitor.visitChildren(self)




    def datatype(self):

        localctx = MiniGoParser.DatatypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_datatype)
        try:
            self.state = 240
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [MiniGoParser.T__11]:
                self.enterOuterAlt(localctx, 1)
                self.state = 234
                self.match(MiniGoParser.T__11)
                pass
            elif token in [MiniGoParser.T__12]:
                self.enterOuterAlt(localctx, 2)
                self.state = 235
                self.match(MiniGoParser.T__12)
                pass
            elif token in [MiniGoParser.BOOLEAN]:
                self.enterOuterAlt(localctx, 3)
                self.state = 236
                self.match(MiniGoParser.BOOLEAN)
                pass
            elif token in [MiniGoParser.T__13]:
                self.enterOuterAlt(localctx, 4)
                self.state = 237
                self.match(MiniGoParser.T__13)
                pass
            elif token in [MiniGoParser.ID]:
                self.enterOuterAlt(localctx, 5)
                self.state = 238
                self.match(MiniGoParser.ID)
                pass
            elif token in [MiniGoParser.T__14]:
                self.enterOuterAlt(localctx, 6)
                self.state = 239
                self.arraytype()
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


    class ArraytypeContext(ParserRuleContext):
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
            return MiniGoParser.RULE_arraytype

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArraytype" ):
                return visitor.visitArraytype(self)
            else:
                return visitor.visitChildren(self)




    def arraytype(self):

        localctx = MiniGoParser.ArraytypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_arraytype)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 245 
            self._errHandler.sync(self)
            _alt = 1
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt == 1:
                    self.state = 242
                    self.match(MiniGoParser.T__14)
                    self.state = 243
                    _la = self._input.LA(1)
                    if not(_la==MiniGoParser.ID or _la==MiniGoParser.INTLIT):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 244
                    self.match(MiniGoParser.T__15)

                else:
                    raise NoViableAltException(self)
                self.state = 247 
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,23,self._ctx)

            self.state = 250
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,24,self._ctx)
            if la_ == 1:
                self.state = 249
                self.datatype()


            self.state = 253
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,25,self._ctx)
            if la_ == 1:
                self.state = 252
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


        def objdecl(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ObjdeclContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ObjdeclContext,i)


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
        self.enterRule(localctx, 30, self.RULE_multidimarray)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 255
            self.match(MiniGoParser.LBRACE)
            self.state = 279
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [MiniGoParser.LBRACE]:
                self.state = 261
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,26,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 256
                        self.multidimarray()
                        self.state = 257
                        self.match(MiniGoParser.T__1) 
                    self.state = 263
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,26,self._ctx)

                self.state = 264
                self.multidimarray()
                pass
            elif token in [MiniGoParser.T__8, MiniGoParser.T__14, MiniGoParser.T__32, MiniGoParser.T__41, MiniGoParser.NIL, MiniGoParser.BOOLLIT, MiniGoParser.KEYWORD, MiniGoParser.ID, MiniGoParser.INTLIT, MiniGoParser.FLOATLIT, MiniGoParser.STRINGLIT]:
                self.state = 267
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,27,self._ctx)
                if la_ == 1:
                    self.state = 265
                    self.objdecl()
                    pass

                elif la_ == 2:
                    self.state = 266
                    self.expr(0)
                    pass


                self.state = 276
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==MiniGoParser.T__1:
                    self.state = 269
                    self.match(MiniGoParser.T__1)
                    self.state = 272
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,28,self._ctx)
                    if la_ == 1:
                        self.state = 270
                        self.expr(0)
                        pass

                    elif la_ == 2:
                        self.state = 271
                        self.objdecl()
                        pass


                    self.state = 278
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass
            else:
                raise NoViableAltException(self)

            self.state = 281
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
        self.enterRule(localctx, 32, self.RULE_block)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 283
            self.match(MiniGoParser.LBRACE)
            self.state = 287
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__0) | (1 << MiniGoParser.T__3) | (1 << MiniGoParser.T__4) | (1 << MiniGoParser.T__8) | (1 << MiniGoParser.T__10) | (1 << MiniGoParser.T__14) | (1 << MiniGoParser.T__24) | (1 << MiniGoParser.T__26) | (1 << MiniGoParser.T__32) | (1 << MiniGoParser.T__41) | (1 << MiniGoParser.RETURN) | (1 << MiniGoParser.BREAK) | (1 << MiniGoParser.CONTINUE) | (1 << MiniGoParser.NIL) | (1 << MiniGoParser.BOOLLIT) | (1 << MiniGoParser.KEYWORD) | (1 << MiniGoParser.ID) | (1 << MiniGoParser.INTLIT) | (1 << MiniGoParser.FLOATLIT) | (1 << MiniGoParser.STRINGLIT))) != 0):
                self.state = 284
                self.stmt()
                self.state = 289
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 290
            self.match(MiniGoParser.RBRACE)
            self.state = 292
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 291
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBlank_id" ):
                return visitor.visitBlank_id(self)
            else:
                return visitor.visitChildren(self)




    def blank_id(self):

        localctx = MiniGoParser.Blank_idContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_blank_id)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 294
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStmt" ):
                return visitor.visitStmt(self)
            else:
                return visitor.visitChildren(self)




    def stmt(self):

        localctx = MiniGoParser.StmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_stmt)
        try:
            self.state = 304
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,33,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 296
                self.decl()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 297
                self.assignstmt()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 298
                self.ifstmt()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 299
                self.forstmt()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 300
                self.breakstmt()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 301
                self.continuestmt()
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 302
                self.returnstmt()
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 303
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


        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_assignstmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAssignstmt" ):
                return visitor.visitAssignstmt(self)
            else:
                return visitor.visitChildren(self)




    def assignstmt(self):

        localctx = MiniGoParser.AssignstmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_assignstmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 306
            self.lval()
            self.state = 307
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__17) | (1 << MiniGoParser.T__18) | (1 << MiniGoParser.T__19) | (1 << MiniGoParser.T__20) | (1 << MiniGoParser.T__21) | (1 << MiniGoParser.T__22))) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 308
            self.expr(0)
            self.state = 310
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,34,self._ctx)
            if la_ == 1:
                self.state = 309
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


        def getRuleIndex(self):
            return MiniGoParser.RULE_lval

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLval" ):
                return visitor.visitLval(self)
            else:
                return visitor.visitChildren(self)




    def lval(self):

        localctx = MiniGoParser.LvalContext(self, self._ctx, self.state)
        self.enterRule(localctx, 40, self.RULE_lval)
        try:
            self.state = 317
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,35,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 312
                self.match(MiniGoParser.ID)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 313
                self.expr(0)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 314
                self.match(MiniGoParser.ID)
                self.state = 315
                self.match(MiniGoParser.T__23)
                self.state = 316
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIfstmt" ):
                return visitor.visitIfstmt(self)
            else:
                return visitor.visitChildren(self)




    def ifstmt(self):

        localctx = MiniGoParser.IfstmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 42, self.RULE_ifstmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 319
            self.match(MiniGoParser.T__24)
            self.state = 320
            self.expr(0)
            self.state = 321
            self.block()
            self.state = 329
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,36,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 322
                    self.match(MiniGoParser.T__25)
                    self.state = 323
                    self.match(MiniGoParser.T__24)
                    self.state = 324
                    self.expr(0)
                    self.state = 325
                    self.block() 
                self.state = 331
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,36,self._ctx)

            self.state = 334
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.T__25:
                self.state = 332
                self.match(MiniGoParser.T__25)
                self.state = 333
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitForstmt" ):
                return visitor.visitForstmt(self)
            else:
                return visitor.visitChildren(self)




    def forstmt(self):

        localctx = MiniGoParser.ForstmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 44, self.RULE_forstmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 336
            self.match(MiniGoParser.T__26)
            self.state = 356
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,40,self._ctx)
            if la_ == 1:
                self.state = 337
                self.assignstmt()
                self.state = 338
                self.match(MiniGoParser.SEMI)
                self.state = 339
                self.expr(0)
                self.state = 340
                self.match(MiniGoParser.SEMI)
                self.state = 341
                self.assignstmt()
                pass

            elif la_ == 2:
                self.state = 343
                self.expr(0)
                pass

            elif la_ == 3:
                self.state = 346
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [MiniGoParser.ID]:
                    self.state = 344
                    self.match(MiniGoParser.ID)
                    pass
                elif token in [MiniGoParser.T__16]:
                    self.state = 345
                    self.blank_id()
                    pass
                else:
                    raise NoViableAltException(self)

                self.state = 348
                self.match(MiniGoParser.T__1)
                self.state = 351
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [MiniGoParser.ID]:
                    self.state = 349
                    self.match(MiniGoParser.ID)
                    pass
                elif token in [MiniGoParser.T__16]:
                    self.state = 350
                    self.blank_id()
                    pass
                else:
                    raise NoViableAltException(self)

                self.state = 353
                self.match(MiniGoParser.T__17)
                self.state = 354
                self.match(MiniGoParser.T__27)
                self.state = 355
                self.match(MiniGoParser.ID)
                pass


            self.state = 358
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBreakstmt" ):
                return visitor.visitBreakstmt(self)
            else:
                return visitor.visitChildren(self)




    def breakstmt(self):

        localctx = MiniGoParser.BreakstmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 46, self.RULE_breakstmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 360
            self.match(MiniGoParser.BREAK)
            self.state = 362
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 361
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitContinuestmt" ):
                return visitor.visitContinuestmt(self)
            else:
                return visitor.visitChildren(self)




    def continuestmt(self):

        localctx = MiniGoParser.ContinuestmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 48, self.RULE_continuestmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 364
            self.match(MiniGoParser.CONTINUE)
            self.state = 366
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 365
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitReturnstmt" ):
                return visitor.visitReturnstmt(self)
            else:
                return visitor.visitChildren(self)




    def returnstmt(self):

        localctx = MiniGoParser.ReturnstmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 50, self.RULE_returnstmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 368
            self.match(MiniGoParser.RETURN)
            self.state = 370
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,43,self._ctx)
            if la_ == 1:
                self.state = 369
                self.expr(0)


            self.state = 373
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 372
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

        def arglist(self):
            return self.getTypedRuleContext(MiniGoParser.ArglistContext,0)


        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def NEWLINE(self):
            return self.getToken(MiniGoParser.NEWLINE, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_callstmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCallstmt" ):
                return visitor.visitCallstmt(self)
            else:
                return visitor.visitChildren(self)




    def callstmt(self):

        localctx = MiniGoParser.CallstmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 52, self.RULE_callstmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 375
            self.match(MiniGoParser.ID)
            self.state = 378
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.T__23:
                self.state = 376
                self.match(MiniGoParser.T__23)
                self.state = 377
                self.match(MiniGoParser.ID)


            self.state = 380
            self.match(MiniGoParser.T__8)
            self.state = 382
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__8) | (1 << MiniGoParser.T__14) | (1 << MiniGoParser.T__32) | (1 << MiniGoParser.T__41) | (1 << MiniGoParser.NIL) | (1 << MiniGoParser.BOOLLIT) | (1 << MiniGoParser.KEYWORD) | (1 << MiniGoParser.ID) | (1 << MiniGoParser.INTLIT) | (1 << MiniGoParser.FLOATLIT) | (1 << MiniGoParser.STRINGLIT))) != 0):
                self.state = 381
                self.arglist()


            self.state = 384
            self.match(MiniGoParser.T__9)
            self.state = 386
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI or _la==MiniGoParser.NEWLINE:
                self.state = 385
                _la = self._input.LA(1)
                if not(_la==MiniGoParser.SEMI or _la==MiniGoParser.NEWLINE):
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


        def arraytype(self):
            return self.getTypedRuleContext(MiniGoParser.ArraytypeContext,0)


        def INTLIT(self):
            return self.getToken(MiniGoParser.INTLIT, 0)

        def FLOATLIT(self):
            return self.getToken(MiniGoParser.FLOATLIT, 0)

        def STRINGLIT(self):
            return self.getToken(MiniGoParser.STRINGLIT, 0)

        def KEYWORD(self):
            return self.getToken(MiniGoParser.KEYWORD, 0)

        def BOOLLIT(self):
            return self.getToken(MiniGoParser.BOOLLIT, 0)

        def NIL(self):
            return self.getToken(MiniGoParser.NIL, 0)

        def objdecl(self):
            return self.getTypedRuleContext(MiniGoParser.ObjdeclContext,0)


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
        _startState = 54
        self.enterRecursionRule(localctx, 54, self.RULE_expr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 432
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,55,self._ctx)
            if la_ == 1:
                self.state = 389
                self.match(MiniGoParser.T__41)
                self.state = 390
                self.expr(13)
                pass

            elif la_ == 2:
                self.state = 391
                self.match(MiniGoParser.T__8)
                self.state = 392
                self.expr(0)
                self.state = 393
                self.match(MiniGoParser.T__9)
                pass

            elif la_ == 3:
                self.state = 395
                self.match(MiniGoParser.ID)
                pass

            elif la_ == 4:
                self.state = 396
                self.match(MiniGoParser.ID)
                self.state = 397
                self.match(MiniGoParser.T__8)
                self.state = 399
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__8) | (1 << MiniGoParser.T__14) | (1 << MiniGoParser.T__32) | (1 << MiniGoParser.T__41) | (1 << MiniGoParser.NIL) | (1 << MiniGoParser.BOOLLIT) | (1 << MiniGoParser.KEYWORD) | (1 << MiniGoParser.ID) | (1 << MiniGoParser.INTLIT) | (1 << MiniGoParser.FLOATLIT) | (1 << MiniGoParser.STRINGLIT))) != 0):
                    self.state = 398
                    self.arglist()


                self.state = 401
                self.match(MiniGoParser.T__9)
                pass

            elif la_ == 5:
                self.state = 403
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==MiniGoParser.ID:
                    self.state = 402
                    self.match(MiniGoParser.ID)


                self.state = 405
                self.arraytype()
                pass

            elif la_ == 6:
                self.state = 406
                self.match(MiniGoParser.ID)
                self.state = 408
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==MiniGoParser.T__14:
                    self.state = 407
                    self.arraytype()


                self.state = 410
                self.match(MiniGoParser.T__23)
                self.state = 411
                self.match(MiniGoParser.ID)
                self.state = 417
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,52,self._ctx)
                if la_ == 1:
                    self.state = 412
                    self.match(MiniGoParser.T__8)
                    self.state = 414
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__8) | (1 << MiniGoParser.T__14) | (1 << MiniGoParser.T__32) | (1 << MiniGoParser.T__41) | (1 << MiniGoParser.NIL) | (1 << MiniGoParser.BOOLLIT) | (1 << MiniGoParser.KEYWORD) | (1 << MiniGoParser.ID) | (1 << MiniGoParser.INTLIT) | (1 << MiniGoParser.FLOATLIT) | (1 << MiniGoParser.STRINGLIT))) != 0):
                        self.state = 413
                        self.arglist()


                    self.state = 416
                    self.match(MiniGoParser.T__9)


                pass

            elif la_ == 7:
                self.state = 420
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==MiniGoParser.T__32:
                    self.state = 419
                    self.match(MiniGoParser.T__32)


                self.state = 422
                self.match(MiniGoParser.INTLIT)
                pass

            elif la_ == 8:
                self.state = 424
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==MiniGoParser.T__32:
                    self.state = 423
                    self.match(MiniGoParser.T__32)


                self.state = 426
                self.match(MiniGoParser.FLOATLIT)
                pass

            elif la_ == 9:
                self.state = 427
                self.match(MiniGoParser.STRINGLIT)
                pass

            elif la_ == 10:
                self.state = 428
                self.match(MiniGoParser.KEYWORD)
                pass

            elif la_ == 11:
                self.state = 429
                self.match(MiniGoParser.BOOLLIT)
                pass

            elif la_ == 12:
                self.state = 430
                self.match(MiniGoParser.NIL)
                pass

            elif la_ == 13:
                self.state = 431
                self.objdecl()
                pass


            self._ctx.stop = self._input.LT(-1)
            self.state = 448
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,57,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 446
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,56,self._ctx)
                    if la_ == 1:
                        localctx = MiniGoParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 434
                        if not self.precpred(self._ctx, 17):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 17)")
                        self.state = 435
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__28) | (1 << MiniGoParser.T__29) | (1 << MiniGoParser.T__30))) != 0)):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 436
                        self.expr(18)
                        pass

                    elif la_ == 2:
                        localctx = MiniGoParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 437
                        if not self.precpred(self._ctx, 16):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 16)")
                        self.state = 438
                        _la = self._input.LA(1)
                        if not(_la==MiniGoParser.T__31 or _la==MiniGoParser.T__32):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 439
                        self.expr(17)
                        pass

                    elif la_ == 3:
                        localctx = MiniGoParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 440
                        if not self.precpred(self._ctx, 15):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 15)")
                        self.state = 441
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__33) | (1 << MiniGoParser.T__34) | (1 << MiniGoParser.T__35) | (1 << MiniGoParser.T__36) | (1 << MiniGoParser.T__37) | (1 << MiniGoParser.T__38))) != 0)):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 442
                        self.expr(16)
                        pass

                    elif la_ == 4:
                        localctx = MiniGoParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 443
                        if not self.precpred(self._ctx, 14):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 14)")
                        self.state = 444
                        _la = self._input.LA(1)
                        if not(_la==MiniGoParser.T__39 or _la==MiniGoParser.T__40):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 445
                        self.expr(15)
                        pass

             
                self.state = 450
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArglist" ):
                return visitor.visitArglist(self)
            else:
                return visitor.visitChildren(self)




    def arglist(self):

        localctx = MiniGoParser.ArglistContext(self, self._ctx, self.state)
        self.enterRule(localctx, 56, self.RULE_arglist)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 451
            self.expr(0)
            self.state = 456
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==MiniGoParser.T__1:
                self.state = 452
                self.match(MiniGoParser.T__1)
                self.state = 453
                self.expr(0)
                self.state = 458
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
        self._predicates[27] = self.expr_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def expr_sempred(self, localctx:ExprContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 17)
         

            if predIndex == 1:
                return self.precpred(self._ctx, 16)
         

            if predIndex == 2:
                return self.precpred(self._ctx, 15)
         

            if predIndex == 3:
                return self.precpred(self._ctx, 14)
         




