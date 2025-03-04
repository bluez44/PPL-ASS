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
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\3@")
        buf.write("\u0221\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\4\6\t\6\4\7\t\7")
        buf.write("\4\b\t\b\4\t\t\t\4\n\t\n\4\13\t\13\4\f\t\f\4\r\t\r\4\16")
        buf.write("\t\16\4\17\t\17\4\20\t\20\4\21\t\21\4\22\t\22\4\23\t\23")
        buf.write("\4\24\t\24\4\25\t\25\4\26\t\26\4\27\t\27\4\30\t\30\4\31")
        buf.write("\t\31\4\32\t\32\4\33\t\33\4\34\t\34\4\35\t\35\3\2\6\2")
        buf.write("<\n\2\r\2\16\2=\3\2\3\2\3\3\3\3\3\3\3\3\5\3F\n\3\3\4\3")
        buf.write("\4\3\4\7\4K\n\4\f\4\16\4N\13\4\3\4\3\4\3\4\3\4\3\4\3\4")
        buf.write("\7\4V\n\4\f\4\16\4Y\13\4\3\4\5\4\\\n\4\3\4\3\4\3\4\3\4")
        buf.write("\7\4b\n\4\f\4\16\4e\13\4\3\4\3\4\3\4\3\4\3\4\3\4\3\4\3")
        buf.write("\4\3\4\3\4\3\4\3\4\7\4s\n\4\f\4\16\4v\13\4\3\4\3\4\3\4")
        buf.write("\3\4\3\4\5\4}\n\4\3\4\5\4\u0080\n\4\3\5\3\5\3\5\3\5\3")
        buf.write("\5\3\5\3\6\3\6\3\6\3\6\3\6\3\6\7\6\u008e\n\6\f\6\16\6")
        buf.write("\u0091\13\6\5\6\u0093\n\6\3\6\3\6\3\6\3\6\3\6\7\6\u009a")
        buf.write("\n\6\f\6\16\6\u009d\13\6\5\6\u009f\n\6\3\6\3\6\3\6\3\6")
        buf.write("\3\6\3\6\7\6\u00a7\n\6\f\6\16\6\u00aa\13\6\5\6\u00ac\n")
        buf.write("\6\3\6\5\6\u00af\n\6\3\6\5\6\u00b2\n\6\3\6\3\6\7\6\u00b6")
        buf.write("\n\6\f\6\16\6\u00b9\13\6\3\6\3\6\5\6\u00bd\n\6\3\7\3\7")
        buf.write("\7\7\u00c1\n\7\f\7\16\7\u00c4\13\7\3\7\3\7\3\7\3\b\3\b")
        buf.write("\3\b\3\b\3\b\7\b\u00ce\n\b\f\b\16\b\u00d1\13\b\3\b\3\b")
        buf.write("\3\b\3\b\7\b\u00d7\n\b\f\b\16\b\u00da\13\b\3\b\5\b\u00dd")
        buf.write("\n\b\3\b\5\b\u00e0\n\b\3\t\3\t\3\t\3\t\3\n\3\n\3\n\3\n")
        buf.write("\3\n\7\n\u00eb\n\n\f\n\16\n\u00ee\13\n\5\n\u00f0\n\n\3")
        buf.write("\n\3\n\5\n\u00f4\n\n\3\n\3\n\3\13\3\13\3\13\3\13\3\13")
        buf.write("\3\13\5\13\u00fe\n\13\3\f\3\f\3\f\3\f\3\f\3\f\3\f\3\f")
        buf.write("\3\f\5\f\u0109\n\f\3\r\3\r\5\r\u010d\n\r\3\r\3\r\3\r\3")
        buf.write("\r\5\r\u0113\n\r\3\r\3\r\3\r\5\r\u0118\n\r\7\r\u011a\n")
        buf.write("\r\f\r\16\r\u011d\13\r\5\r\u011f\n\r\3\r\3\r\5\r\u0123")
        buf.write("\n\r\3\16\3\16\3\16\5\16\u0128\n\16\3\16\3\16\3\16\3\16")
        buf.write("\3\16\5\16\u012f\n\16\3\16\5\16\u0132\n\16\3\17\3\17\3")
        buf.write("\17\3\17\3\17\3\20\3\20\3\20\3\20\3\21\3\21\3\22\3\22")
        buf.write("\5\22\u0141\n\22\3\22\3\22\3\23\3\23\3\23\3\23\7\23\u0149")
        buf.write("\n\23\f\23\16\23\u014c\13\23\3\23\3\23\5\23\u0150\n\23")
        buf.write("\3\23\3\23\3\23\7\23\u0155\n\23\f\23\16\23\u0158\13\23")
        buf.write("\3\23\3\23\5\23\u015c\n\23\5\23\u015e\n\23\3\24\3\24\3")
        buf.write("\24\3\24\3\24\3\24\3\24\3\24\3\24\3\24\3\24\3\24\3\24")
        buf.write("\3\24\5\24\u016e\n\24\3\24\3\24\7\24\u0172\n\24\f\24\16")
        buf.write("\24\u0175\13\24\3\24\3\24\5\24\u0179\n\24\3\25\3\25\3")
        buf.write("\25\3\25\3\25\7\25\u0180\n\25\f\25\16\25\u0183\13\25\5")
        buf.write("\25\u0185\n\25\3\25\3\25\3\25\3\26\3\26\3\26\3\27\3\27")
        buf.write("\3\27\3\30\3\30\3\30\3\30\3\30\3\30\3\30\3\30\3\30\5\30")
        buf.write("\u0199\n\30\3\31\3\31\3\31\3\31\7\31\u019f\n\31\f\31\16")
        buf.write("\31\u01a2\13\31\3\31\3\31\3\32\3\32\3\32\6\32\u01a9\n")
        buf.write("\32\r\32\16\32\u01aa\3\32\5\32\u01ae\n\32\3\32\5\32\u01b1")
        buf.write("\n\32\3\33\3\33\3\33\3\33\7\33\u01b7\n\33\f\33\16\33\u01ba")
        buf.write("\13\33\3\33\3\33\3\33\3\33\5\33\u01c0\n\33\3\33\3\33\3")
        buf.write("\33\3\33\5\33\u01c6\n\33\7\33\u01c8\n\33\f\33\16\33\u01cb")
        buf.write("\13\33\5\33\u01cd\n\33\3\33\3\33\3\34\3\34\3\34\3\34\3")
        buf.write("\34\7\34\u01d6\n\34\f\34\16\34\u01d9\13\34\3\34\3\34\3")
        buf.write("\34\3\35\3\35\3\35\3\35\3\35\3\35\3\35\3\35\3\35\3\35")
        buf.write("\3\35\3\35\3\35\3\35\3\35\7\35\u01ed\n\35\f\35\16\35\u01f0")
        buf.write("\13\35\5\35\u01f2\n\35\3\35\5\35\u01f5\n\35\3\35\3\35")
        buf.write("\3\35\3\35\3\35\3\35\3\35\3\35\3\35\3\35\3\35\7\35\u0202")
        buf.write("\n\35\f\35\16\35\u0205\13\35\3\35\3\35\3\35\3\35\3\35")
        buf.write("\3\35\3\35\3\35\3\35\3\35\5\35\u0211\n\35\3\35\3\35\3")
        buf.write("\35\3\35\3\35\3\35\3\35\3\35\3\35\7\35\u021c\n\35\f\35")
        buf.write("\16\35\u021f\13\35\3\35\2\38\36\2\4\6\b\n\f\16\20\22\24")
        buf.write("\26\30\32\34\36 \"$&(*,.\60\62\64\668\2\7\3\2(.\3\2\66")
        buf.write("\67\3\2\27\33\3\2\34!\3\2\"#\2\u026f\2;\3\2\2\2\4E\3\2")
        buf.write("\2\2\6G\3\2\2\2\b\u0081\3\2\2\2\n\u0087\3\2\2\2\f\u00c2")
        buf.write("\3\2\2\2\16\u00c8\3\2\2\2\20\u00e1\3\2\2\2\22\u00e5\3")
        buf.write("\2\2\2\24\u00fd\3\2\2\2\26\u0108\3\2\2\2\30\u010c\3\2")
        buf.write("\2\2\32\u0127\3\2\2\2\34\u0133\3\2\2\2\36\u0138\3\2\2")
        buf.write("\2 \u013c\3\2\2\2\"\u013e\3\2\2\2$\u0144\3\2\2\2&\u015f")
        buf.write("\3\2\2\2(\u017a\3\2\2\2*\u0189\3\2\2\2,\u018c\3\2\2\2")
        buf.write(".\u018f\3\2\2\2\60\u019a\3\2\2\2\62\u01a8\3\2\2\2\64\u01b2")
        buf.write("\3\2\2\2\66\u01d0\3\2\2\28\u0210\3\2\2\2:<\5\4\3\2;:\3")
        buf.write("\2\2\2<=\3\2\2\2=;\3\2\2\2=>\3\2\2\2>?\3\2\2\2?@\7\2\2")
        buf.write("\3@\3\3\2\2\2AF\5\6\4\2BF\5\b\5\2CF\5\n\6\2DF\5\16\b\2")
        buf.write("EA\3\2\2\2EB\3\2\2\2EC\3\2\2\2ED\3\2\2\2F\5\3\2\2\2GL")
        buf.write("\7\3\2\2HI\7\66\2\2IK\7\4\2\2JH\3\2\2\2KN\3\2\2\2LJ\3")
        buf.write("\2\2\2LM\3\2\2\2MO\3\2\2\2NL\3\2\2\2O|\7\66\2\2P[\5\24")
        buf.write("\13\2QW\7)\2\2RS\58\35\2ST\7\4\2\2TV\3\2\2\2UR\3\2\2\2")
        buf.write("VY\3\2\2\2WU\3\2\2\2WX\3\2\2\2XZ\3\2\2\2YW\3\2\2\2Z\\")
        buf.write("\58\35\2[Q\3\2\2\2[\\\3\2\2\2\\}\3\2\2\2]c\7)\2\2^_\5")
        buf.write("8\35\2_`\7\4\2\2`b\3\2\2\2a^\3\2\2\2be\3\2\2\2ca\3\2\2")
        buf.write("\2cd\3\2\2\2df\3\2\2\2ec\3\2\2\2f}\58\35\2gh\7)\2\2h}")
        buf.write("\5\62\32\2ij\7\66\2\2jk\7)\2\2kl\7\66\2\2lt\7/\2\2mn\7")
        buf.write("\66\2\2no\7\5\2\2op\58\35\2pq\7\4\2\2qs\3\2\2\2rm\3\2")
        buf.write("\2\2sv\3\2\2\2tr\3\2\2\2tu\3\2\2\2uw\3\2\2\2vt\3\2\2\2")
        buf.write("wx\7\66\2\2xy\7\5\2\2yz\58\35\2z{\7\60\2\2{}\3\2\2\2|")
        buf.write("P\3\2\2\2|]\3\2\2\2|g\3\2\2\2|i\3\2\2\2}\177\3\2\2\2~")
        buf.write("\u0080\7\'\2\2\177~\3\2\2\2\177\u0080\3\2\2\2\u0080\7")
        buf.write("\3\2\2\2\u0081\u0082\7\6\2\2\u0082\u0083\7\66\2\2\u0083")
        buf.write("\u0084\7)\2\2\u0084\u0085\58\35\2\u0085\u0086\7\'\2\2")
        buf.write("\u0086\t\3\2\2\2\u0087\u00ae\7\7\2\2\u0088\u0089\7\66")
        buf.write("\2\2\u0089\u0092\7\b\2\2\u008a\u008f\5\f\7\2\u008b\u008c")
        buf.write("\7\4\2\2\u008c\u008e\5\f\7\2\u008d\u008b\3\2\2\2\u008e")
        buf.write("\u0091\3\2\2\2\u008f\u008d\3\2\2\2\u008f\u0090\3\2\2\2")
        buf.write("\u0090\u0093\3\2\2\2\u0091\u008f\3\2\2\2\u0092\u008a\3")
        buf.write("\2\2\2\u0092\u0093\3\2\2\2\u0093\u0094\3\2\2\2\u0094\u00af")
        buf.write("\7\t\2\2\u0095\u009e\7\b\2\2\u0096\u009b\5\f\7\2\u0097")
        buf.write("\u0098\7\4\2\2\u0098\u009a\5\f\7\2\u0099\u0097\3\2\2\2")
        buf.write("\u009a\u009d\3\2\2\2\u009b\u0099\3\2\2\2\u009b\u009c\3")
        buf.write("\2\2\2\u009c\u009f\3\2\2\2\u009d\u009b\3\2\2\2\u009e\u0096")
        buf.write("\3\2\2\2\u009e\u009f\3\2\2\2\u009f\u00a0\3\2\2\2\u00a0")
        buf.write("\u00a1\7\t\2\2\u00a1\u00a2\7\66\2\2\u00a2\u00ab\7\b\2")
        buf.write("\2\u00a3\u00a8\5\f\7\2\u00a4\u00a5\7\4\2\2\u00a5\u00a7")
        buf.write("\5\f\7\2\u00a6\u00a4\3\2\2\2\u00a7\u00aa\3\2\2\2\u00a8")
        buf.write("\u00a6\3\2\2\2\u00a8\u00a9\3\2\2\2\u00a9\u00ac\3\2\2\2")
        buf.write("\u00aa\u00a8\3\2\2\2\u00ab\u00a3\3\2\2\2\u00ab\u00ac\3")
        buf.write("\2\2\2\u00ac\u00ad\3\2\2\2\u00ad\u00af\7\t\2\2\u00ae\u0088")
        buf.write("\3\2\2\2\u00ae\u0095\3\2\2\2\u00af\u00b1\3\2\2\2\u00b0")
        buf.write("\u00b2\5\24\13\2\u00b1\u00b0\3\2\2\2\u00b1\u00b2\3\2\2")
        buf.write("\2\u00b2\u00b3\3\2\2\2\u00b3\u00b7\7/\2\2\u00b4\u00b6")
        buf.write("\5\26\f\2\u00b5\u00b4\3\2\2\2\u00b6\u00b9\3\2\2\2\u00b7")
        buf.write("\u00b5\3\2\2\2\u00b7\u00b8\3\2\2\2\u00b8\u00ba\3\2\2\2")
        buf.write("\u00b9\u00b7\3\2\2\2\u00ba\u00bc\7\60\2\2\u00bb\u00bd")
        buf.write("\7\'\2\2\u00bc\u00bb\3\2\2\2\u00bc\u00bd\3\2\2\2\u00bd")
        buf.write("\13\3\2\2\2\u00be\u00bf\7\66\2\2\u00bf\u00c1\7\4\2\2\u00c0")
        buf.write("\u00be\3\2\2\2\u00c1\u00c4\3\2\2\2\u00c2\u00c0\3\2\2\2")
        buf.write("\u00c2\u00c3\3\2\2\2\u00c3\u00c5\3\2\2\2\u00c4\u00c2\3")
        buf.write("\2\2\2\u00c5\u00c6\7\66\2\2\u00c6\u00c7\5\24\13\2\u00c7")
        buf.write("\r\3\2\2\2\u00c8\u00c9\7\n\2\2\u00c9\u00dc\7\66\2\2\u00ca")
        buf.write("\u00cb\7\13\2\2\u00cb\u00cf\7/\2\2\u00cc\u00ce\5\20\t")
        buf.write("\2\u00cd\u00cc\3\2\2\2\u00ce\u00d1\3\2\2\2\u00cf\u00cd")
        buf.write("\3\2\2\2\u00cf\u00d0\3\2\2\2\u00d0\u00d2\3\2\2\2\u00d1")
        buf.write("\u00cf\3\2\2\2\u00d2\u00dd\7\60\2\2\u00d3\u00d4\7\f\2")
        buf.write("\2\u00d4\u00d8\7/\2\2\u00d5\u00d7\5\22\n\2\u00d6\u00d5")
        buf.write("\3\2\2\2\u00d7\u00da\3\2\2\2\u00d8\u00d6\3\2\2\2\u00d8")
        buf.write("\u00d9\3\2\2\2\u00d9\u00db\3\2\2\2\u00da\u00d8\3\2\2\2")
        buf.write("\u00db\u00dd\7\60\2\2\u00dc\u00ca\3\2\2\2\u00dc\u00d3")
        buf.write("\3\2\2\2\u00dd\u00df\3\2\2\2\u00de\u00e0\7\'\2\2\u00df")
        buf.write("\u00de\3\2\2\2\u00df\u00e0\3\2\2\2\u00e0\17\3\2\2\2\u00e1")
        buf.write("\u00e2\7\66\2\2\u00e2\u00e3\5\24\13\2\u00e3\u00e4\7\'")
        buf.write("\2\2\u00e4\21\3\2\2\2\u00e5\u00e6\7\66\2\2\u00e6\u00ef")
        buf.write("\7\b\2\2\u00e7\u00ec\5\f\7\2\u00e8\u00e9\7\4\2\2\u00e9")
        buf.write("\u00eb\5\f\7\2\u00ea\u00e8\3\2\2\2\u00eb\u00ee\3\2\2\2")
        buf.write("\u00ec\u00ea\3\2\2\2\u00ec\u00ed\3\2\2\2\u00ed\u00f0\3")
        buf.write("\2\2\2\u00ee\u00ec\3\2\2\2\u00ef\u00e7\3\2\2\2\u00ef\u00f0")
        buf.write("\3\2\2\2\u00f0\u00f1\3\2\2\2\u00f1\u00f3\7\t\2\2\u00f2")
        buf.write("\u00f4\5\24\13\2\u00f3\u00f2\3\2\2\2\u00f3\u00f4\3\2\2")
        buf.write("\2\u00f4\u00f5\3\2\2\2\u00f5\u00f6\7\'\2\2\u00f6\23\3")
        buf.write("\2\2\2\u00f7\u00fe\7\r\2\2\u00f8\u00fe\7\16\2\2\u00f9")
        buf.write("\u00fe\7\61\2\2\u00fa\u00fe\7\17\2\2\u00fb\u00fe\7\66")
        buf.write("\2\2\u00fc\u00fe\5\62\32\2\u00fd\u00f7\3\2\2\2\u00fd\u00f8")
        buf.write("\3\2\2\2\u00fd\u00f9\3\2\2\2\u00fd\u00fa\3\2\2\2\u00fd")
        buf.write("\u00fb\3\2\2\2\u00fd\u00fc\3\2\2\2\u00fe\25\3\2\2\2\u00ff")
        buf.write("\u0109\5\6\4\2\u0100\u0109\5\32\16\2\u0101\u0109\5\"\22")
        buf.write("\2\u0102\u0109\5$\23\2\u0103\u0109\5&\24\2\u0104\u0109")
        buf.write("\5(\25\2\u0105\u0109\5*\26\2\u0106\u0109\5,\27\2\u0107")
        buf.write("\u0109\5\30\r\2\u0108\u00ff\3\2\2\2\u0108\u0100\3\2\2")
        buf.write("\2\u0108\u0101\3\2\2\2\u0108\u0102\3\2\2\2\u0108\u0103")
        buf.write("\3\2\2\2\u0108\u0104\3\2\2\2\u0108\u0105\3\2\2\2\u0108")
        buf.write("\u0106\3\2\2\2\u0108\u0107\3\2\2\2\u0109\27\3\2\2\2\u010a")
        buf.write("\u010b\7\66\2\2\u010b\u010d\7\20\2\2\u010c\u010a\3\2\2")
        buf.write("\2\u010c\u010d\3\2\2\2\u010d\u010e\3\2\2\2\u010e\u010f")
        buf.write("\7\66\2\2\u010f\u011e\7\b\2\2\u0110\u0113\58\35\2\u0111")
        buf.write("\u0113\5\30\r\2\u0112\u0110\3\2\2\2\u0112\u0111\3\2\2")
        buf.write("\2\u0113\u011b\3\2\2\2\u0114\u0117\7\4\2\2\u0115\u0118")
        buf.write("\58\35\2\u0116\u0118\5\30\r\2\u0117\u0115\3\2\2\2\u0117")
        buf.write("\u0116\3\2\2\2\u0118\u011a\3\2\2\2\u0119\u0114\3\2\2\2")
        buf.write("\u011a\u011d\3\2\2\2\u011b\u0119\3\2\2\2\u011b\u011c\3")
        buf.write("\2\2\2\u011c\u011f\3\2\2\2\u011d\u011b\3\2\2\2\u011e\u0112")
        buf.write("\3\2\2\2\u011e\u011f\3\2\2\2\u011f\u0120\3\2\2\2\u0120")
        buf.write("\u0122\7\t\2\2\u0121\u0123\7\'\2\2\u0122\u0121\3\2\2\2")
        buf.write("\u0122\u0123\3\2\2\2\u0123\31\3\2\2\2\u0124\u0128\7\66")
        buf.write("\2\2\u0125\u0128\5\34\17\2\u0126\u0128\5\36\20\2\u0127")
        buf.write("\u0124\3\2\2\2\u0127\u0125\3\2\2\2\u0127\u0126\3\2\2\2")
        buf.write("\u0128\u0129\3\2\2\2\u0129\u012e\5 \21\2\u012a\u012f\5")
        buf.write("8\35\2\u012b\u012f\5\62\32\2\u012c\u012f\5\30\r\2\u012d")
        buf.write("\u012f\5\34\17\2\u012e\u012a\3\2\2\2\u012e\u012b\3\2\2")
        buf.write("\2\u012e\u012c\3\2\2\2\u012e\u012d\3\2\2\2\u012f\u0131")
        buf.write("\3\2\2\2\u0130\u0132\7\'\2\2\u0131\u0130\3\2\2\2\u0131")
        buf.write("\u0132\3\2\2\2\u0132\33\3\2\2\2\u0133\u0134\7\66\2\2\u0134")
        buf.write("\u0135\7\21\2\2\u0135\u0136\58\35\2\u0136\u0137\7\22\2")
        buf.write("\2\u0137\35\3\2\2\2\u0138\u0139\7\66\2\2\u0139\u013a\7")
        buf.write("\20\2\2\u013a\u013b\7\66\2\2\u013b\37\3\2\2\2\u013c\u013d")
        buf.write("\t\2\2\2\u013d!\3\2\2\2\u013e\u0140\7\64\2\2\u013f\u0141")
        buf.write("\58\35\2\u0140\u013f\3\2\2\2\u0140\u0141\3\2\2\2\u0141")
        buf.write("\u0142\3\2\2\2\u0142\u0143\7\'\2\2\u0143#\3\2\2\2\u0144")
        buf.write("\u0145\7\23\2\2\u0145\u0146\58\35\2\u0146\u014a\7/\2\2")
        buf.write("\u0147\u0149\5\26\f\2\u0148\u0147\3\2\2\2\u0149\u014c")
        buf.write("\3\2\2\2\u014a\u0148\3\2\2\2\u014a\u014b\3\2\2\2\u014b")
        buf.write("\u014d\3\2\2\2\u014c\u014a\3\2\2\2\u014d\u014f\7\60\2")
        buf.write("\2\u014e\u0150\7\'\2\2\u014f\u014e\3\2\2\2\u014f\u0150")
        buf.write("\3\2\2\2\u0150\u015d\3\2\2\2\u0151\u0152\7\24\2\2\u0152")
        buf.write("\u0156\7/\2\2\u0153\u0155\5\26\f\2\u0154\u0153\3\2\2\2")
        buf.write("\u0155\u0158\3\2\2\2\u0156\u0154\3\2\2\2\u0156\u0157\3")
        buf.write("\2\2\2\u0157\u0159\3\2\2\2\u0158\u0156\3\2\2\2\u0159\u015b")
        buf.write("\7\60\2\2\u015a\u015c\7\'\2\2\u015b\u015a\3\2\2\2\u015b")
        buf.write("\u015c\3\2\2\2\u015c\u015e\3\2\2\2\u015d\u0151\3\2\2\2")
        buf.write("\u015d\u015e\3\2\2\2\u015e%\3\2\2\2\u015f\u016d\7\25\2")
        buf.write("\2\u0160\u0161\5\32\16\2\u0161\u0162\7\'\2\2\u0162\u0163")
        buf.write("\58\35\2\u0163\u0164\7\'\2\2\u0164\u0165\5\32\16\2\u0165")
        buf.write("\u016e\3\2\2\2\u0166\u0167\7\66\2\2\u0167\u0168\7\4\2")
        buf.write("\2\u0168\u0169\7\66\2\2\u0169\u016a\7(\2\2\u016a\u016b")
        buf.write("\7\26\2\2\u016b\u016e\7\66\2\2\u016c\u016e\58\35\2\u016d")
        buf.write("\u0160\3\2\2\2\u016d\u0166\3\2\2\2\u016d\u016c\3\2\2\2")
        buf.write("\u016e\u016f\3\2\2\2\u016f\u0173\7/\2\2\u0170\u0172\5")
        buf.write("\26\f\2\u0171\u0170\3\2\2\2\u0172\u0175\3\2\2\2\u0173")
        buf.write("\u0171\3\2\2\2\u0173\u0174\3\2\2\2\u0174\u0176\3\2\2\2")
        buf.write("\u0175\u0173\3\2\2\2\u0176\u0178\7\60\2\2\u0177\u0179")
        buf.write("\7\'\2\2\u0178\u0177\3\2\2\2\u0178\u0179\3\2\2\2\u0179")
        buf.write("\'\3\2\2\2\u017a\u017b\7\66\2\2\u017b\u0184\7\b\2\2\u017c")
        buf.write("\u0181\58\35\2\u017d\u017e\7\4\2\2\u017e\u0180\58\35\2")
        buf.write("\u017f\u017d\3\2\2\2\u0180\u0183\3\2\2\2\u0181\u017f\3")
        buf.write("\2\2\2\u0181\u0182\3\2\2\2\u0182\u0185\3\2\2\2\u0183\u0181")
        buf.write("\3\2\2\2\u0184\u017c\3\2\2\2\u0184\u0185\3\2\2\2\u0185")
        buf.write("\u0186\3\2\2\2\u0186\u0187\7\t\2\2\u0187\u0188\7\'\2\2")
        buf.write("\u0188)\3\2\2\2\u0189\u018a\7\62\2\2\u018a\u018b\7\'\2")
        buf.write("\2\u018b+\3\2\2\2\u018c\u018d\7\63\2\2\u018d\u018e\7\'")
        buf.write("\2\2\u018e-\3\2\2\2\u018f\u0190\7\66\2\2\u0190\u0198\7")
        buf.write("\5\2\2\u0191\u0199\7\67\2\2\u0192\u0199\78\2\2\u0193\u0199")
        buf.write("\79\2\2\u0194\u0199\7\61\2\2\u0195\u0199\7\65\2\2\u0196")
        buf.write("\u0199\5\62\32\2\u0197\u0199\5\60\31\2\u0198\u0191\3\2")
        buf.write("\2\2\u0198\u0192\3\2\2\2\u0198\u0193\3\2\2\2\u0198\u0194")
        buf.write("\3\2\2\2\u0198\u0195\3\2\2\2\u0198\u0196\3\2\2\2\u0198")
        buf.write("\u0197\3\2\2\2\u0199/\3\2\2\2\u019a\u019b\7/\2\2\u019b")
        buf.write("\u01a0\58\35\2\u019c\u019d\7\4\2\2\u019d\u019f\58\35\2")
        buf.write("\u019e\u019c\3\2\2\2\u019f\u01a2\3\2\2\2\u01a0\u019e\3")
        buf.write("\2\2\2\u01a0\u01a1\3\2\2\2\u01a1\u01a3\3\2\2\2\u01a2\u01a0")
        buf.write("\3\2\2\2\u01a3\u01a4\7\60\2\2\u01a4\61\3\2\2\2\u01a5\u01a6")
        buf.write("\7\21\2\2\u01a6\u01a7\t\3\2\2\u01a7\u01a9\7\22\2\2\u01a8")
        buf.write("\u01a5\3\2\2\2\u01a9\u01aa\3\2\2\2\u01aa\u01a8\3\2\2\2")
        buf.write("\u01aa\u01ab\3\2\2\2\u01ab\u01ad\3\2\2\2\u01ac\u01ae\5")
        buf.write("\24\13\2\u01ad\u01ac\3\2\2\2\u01ad\u01ae\3\2\2\2\u01ae")
        buf.write("\u01b0\3\2\2\2\u01af\u01b1\5\64\33\2\u01b0\u01af\3\2\2")
        buf.write("\2\u01b0\u01b1\3\2\2\2\u01b1\63\3\2\2\2\u01b2\u01cc\7")
        buf.write("/\2\2\u01b3\u01b4\5\64\33\2\u01b4\u01b5\7\4\2\2\u01b5")
        buf.write("\u01b7\3\2\2\2\u01b6\u01b3\3\2\2\2\u01b7\u01ba\3\2\2\2")
        buf.write("\u01b8\u01b6\3\2\2\2\u01b8\u01b9\3\2\2\2\u01b9\u01bb\3")
        buf.write("\2\2\2\u01ba\u01b8\3\2\2\2\u01bb\u01cd\5\64\33\2\u01bc")
        buf.write("\u01c0\58\35\2\u01bd\u01c0\5\66\34\2\u01be\u01c0\5\30")
        buf.write("\r\2\u01bf\u01bc\3\2\2\2\u01bf\u01bd\3\2\2\2\u01bf\u01be")
        buf.write("\3\2\2\2\u01c0\u01c9\3\2\2\2\u01c1\u01c5\7\4\2\2\u01c2")
        buf.write("\u01c6\58\35\2\u01c3\u01c6\5\66\34\2\u01c4\u01c6\5\30")
        buf.write("\r\2\u01c5\u01c2\3\2\2\2\u01c5\u01c3\3\2\2\2\u01c5\u01c4")
        buf.write("\3\2\2\2\u01c6\u01c8\3\2\2\2\u01c7\u01c1\3\2\2\2\u01c8")
        buf.write("\u01cb\3\2\2\2\u01c9\u01c7\3\2\2\2\u01c9\u01ca\3\2\2\2")
        buf.write("\u01ca\u01cd\3\2\2\2\u01cb\u01c9\3\2\2\2\u01cc\u01b8\3")
        buf.write("\2\2\2\u01cc\u01bf\3\2\2\2\u01cd\u01ce\3\2\2\2\u01ce\u01cf")
        buf.write("\7\60\2\2\u01cf\65\3\2\2\2\u01d0\u01d1\7\66\2\2\u01d1")
        buf.write("\u01d7\7/\2\2\u01d2\u01d3\5.\30\2\u01d3\u01d4\7\4\2\2")
        buf.write("\u01d4\u01d6\3\2\2\2\u01d5\u01d2\3\2\2\2\u01d6\u01d9\3")
        buf.write("\2\2\2\u01d7\u01d5\3\2\2\2\u01d7\u01d8\3\2\2\2\u01d8\u01da")
        buf.write("\3\2\2\2\u01d9\u01d7\3\2\2\2\u01da\u01db\5.\30\2\u01db")
        buf.write("\u01dc\7\60\2\2\u01dc\67\3\2\2\2\u01dd\u01de\b\35\1\2")
        buf.write("\u01de\u01df\7$\2\2\u01df\u0211\58\35\21\u01e0\u01e1\7")
        buf.write("\b\2\2\u01e1\u01e2\58\35\2\u01e2\u01e3\7\t\2\2\u01e3\u0211")
        buf.write("\3\2\2\2\u01e4\u0211\7\66\2\2\u01e5\u01e6\7\66\2\2\u01e6")
        buf.write("\u01e7\7\20\2\2\u01e7\u01f4\7\66\2\2\u01e8\u01f1\7\b\2")
        buf.write("\2\u01e9\u01ee\58\35\2\u01ea\u01eb\7\4\2\2\u01eb\u01ed")
        buf.write("\58\35\2\u01ec\u01ea\3\2\2\2\u01ed\u01f0\3\2\2\2\u01ee")
        buf.write("\u01ec\3\2\2\2\u01ee\u01ef\3\2\2\2\u01ef\u01f2\3\2\2\2")
        buf.write("\u01f0\u01ee\3\2\2\2\u01f1\u01e9\3\2\2\2\u01f1\u01f2\3")
        buf.write("\2\2\2\u01f2\u01f3\3\2\2\2\u01f3\u01f5\7\t\2\2\u01f4\u01e8")
        buf.write("\3\2\2\2\u01f4\u01f5\3\2\2\2\u01f5\u0211\3\2\2\2\u01f6")
        buf.write("\u0211\7\67\2\2\u01f7\u0211\78\2\2\u01f8\u0211\79\2\2")
        buf.write("\u01f9\u0211\7%\2\2\u01fa\u0211\7&\2\2\u01fb\u0211\7\65")
        buf.write("\2\2\u01fc\u01fd\7\66\2\2\u01fd\u01fe\7/\2\2\u01fe\u0203")
        buf.write("\5.\30\2\u01ff\u0200\7\4\2\2\u0200\u0202\5.\30\2\u0201")
        buf.write("\u01ff\3\2\2\2\u0202\u0205\3\2\2\2\u0203\u0201\3\2\2\2")
        buf.write("\u0203\u0204\3\2\2\2\u0204\u0206\3\2\2\2\u0205\u0203\3")
        buf.write("\2\2\2\u0206\u0207\7\60\2\2\u0207\u0211\3\2\2\2\u0208")
        buf.write("\u0211\5\62\32\2\u0209\u020a\7\66\2\2\u020a\u020b\7\21")
        buf.write("\2\2\u020b\u020c\58\35\2\u020c\u020d\7\22\2\2\u020d\u0211")
        buf.write("\3\2\2\2\u020e\u0211\5\66\34\2\u020f\u0211\5\30\r\2\u0210")
        buf.write("\u01dd\3\2\2\2\u0210\u01e0\3\2\2\2\u0210\u01e4\3\2\2\2")
        buf.write("\u0210\u01e5\3\2\2\2\u0210\u01f6\3\2\2\2\u0210\u01f7\3")
        buf.write("\2\2\2\u0210\u01f8\3\2\2\2\u0210\u01f9\3\2\2\2\u0210\u01fa")
        buf.write("\3\2\2\2\u0210\u01fb\3\2\2\2\u0210\u01fc\3\2\2\2\u0210")
        buf.write("\u0208\3\2\2\2\u0210\u0209\3\2\2\2\u0210\u020e\3\2\2\2")
        buf.write("\u0210\u020f\3\2\2\2\u0211\u021d\3\2\2\2\u0212\u0213\f")
        buf.write("\24\2\2\u0213\u0214\t\4\2\2\u0214\u021c\58\35\25\u0215")
        buf.write("\u0216\f\23\2\2\u0216\u0217\t\5\2\2\u0217\u021c\58\35")
        buf.write("\24\u0218\u0219\f\22\2\2\u0219\u021a\t\6\2\2\u021a\u021c")
        buf.write("\58\35\23\u021b\u0212\3\2\2\2\u021b\u0215\3\2\2\2\u021b")
        buf.write("\u0218\3\2\2\2\u021c\u021f\3\2\2\2\u021d\u021b\3\2\2\2")
        buf.write("\u021d\u021e\3\2\2\2\u021e9\3\2\2\2\u021f\u021d\3\2\2")
        buf.write("\2E=ELW[ct|\177\u008f\u0092\u009b\u009e\u00a8\u00ab\u00ae")
        buf.write("\u00b1\u00b7\u00bc\u00c2\u00cf\u00d8\u00dc\u00df\u00ec")
        buf.write("\u00ef\u00f3\u00fd\u0108\u010c\u0112\u0117\u011b\u011e")
        buf.write("\u0122\u0127\u012e\u0131\u0140\u014a\u014f\u0156\u015b")
        buf.write("\u015d\u016d\u0173\u0178\u0181\u0184\u0198\u01a0\u01aa")
        buf.write("\u01ad\u01b0\u01b8\u01bf\u01c5\u01c9\u01cc\u01d7\u01ee")
        buf.write("\u01f1\u01f4\u0203\u0210\u021b\u021d")
        return buf.getvalue()


class MiniGoParser ( Parser ):

    grammarFileName = "MiniGo.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'var'", "','", "':'", "'const'", "'func'", 
                     "'('", "')'", "'type'", "'struct'", "'interface'", 
                     "'int'", "'float'", "'string'", "'.'", "'['", "']'", 
                     "'if'", "'else'", "'for'", "'range'", "'+'", "'-'", 
                     "'*'", "'/'", "'%'", "'=='", "'!='", "'<'", "'<='", 
                     "'>'", "'>='", "'&&'", "'||'", "'!'", "'true'", "'false'", 
                     "';'", "':='", "'='", "'+='", "'-='", "'*='", "'/='", 
                     "'%='", "'{'", "'}'", "'boolean'", "'break'", "'continue'", 
                     "'return'", "'nil'", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "'\n'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "SEMI", "COLON_ASSIGN", "ASSIGN", "ADD_ASSIGN", 
                      "SUB_ASSIGN", "MUL_ASSIGN", "DIV_ASSIGN", "MOD_ASSIGN", 
                      "LEFT_BRACE", "RIGHT_BRACE", "BOOL", "BREAK", "CONTINUE", 
                      "RETURN", "NIL", "ID", "INTLIT", "FLOATLIT", "STRINGLIT", 
                      "WS", "NL", "COMMENT", "BLOCK_COMMENT", "UNCLOSE_STRING", 
                      "ILLEGAL_ESCAPE", "ERROR_CHAR" ]

    RULE_program = 0
    RULE_decl = 1
    RULE_vardecl = 2
    RULE_constdecl = 3
    RULE_funcdecl = 4
    RULE_param = 5
    RULE_typedecl = 6
    RULE_fielddecl = 7
    RULE_methoddecl = 8
    RULE_typeID = 9
    RULE_stmt = 10
    RULE_funccal = 11
    RULE_assignstmt = 12
    RULE_arrayaccess = 13
    RULE_structaccess = 14
    RULE_assign_op = 15
    RULE_returnstmt = 16
    RULE_ifstmt = 17
    RULE_forstmt = 18
    RULE_callstmt = 19
    RULE_breakstmt = 20
    RULE_continuestmt = 21
    RULE_funcVar = 22
    RULE_arrayType = 23
    RULE_arrayVar = 24
    RULE_multimarray = 25
    RULE_objectVar = 26
    RULE_expr = 27

    ruleNames =  [ "program", "decl", "vardecl", "constdecl", "funcdecl", 
                   "param", "typedecl", "fielddecl", "methoddecl", "typeID", 
                   "stmt", "funccal", "assignstmt", "arrayaccess", "structaccess", 
                   "assign_op", "returnstmt", "ifstmt", "forstmt", "callstmt", 
                   "breakstmt", "continuestmt", "funcVar", "arrayType", 
                   "arrayVar", "multimarray", "objectVar", "expr" ]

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
    SEMI=37
    COLON_ASSIGN=38
    ASSIGN=39
    ADD_ASSIGN=40
    SUB_ASSIGN=41
    MUL_ASSIGN=42
    DIV_ASSIGN=43
    MOD_ASSIGN=44
    LEFT_BRACE=45
    RIGHT_BRACE=46
    BOOL=47
    BREAK=48
    CONTINUE=49
    RETURN=50
    NIL=51
    ID=52
    INTLIT=53
    FLOATLIT=54
    STRINGLIT=55
    WS=56
    NL=57
    COMMENT=58
    BLOCK_COMMENT=59
    UNCLOSE_STRING=60
    ILLEGAL_ESCAPE=61
    ERROR_CHAR=62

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
            self.state = 57 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 56
                self.decl()
                self.state = 59 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__0) | (1 << MiniGoParser.T__3) | (1 << MiniGoParser.T__4) | (1 << MiniGoParser.T__7))) != 0)):
                    break

            self.state = 61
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


        def funcdecl(self):
            return self.getTypedRuleContext(MiniGoParser.FuncdeclContext,0)


        def typedecl(self):
            return self.getTypedRuleContext(MiniGoParser.TypedeclContext,0)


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
            self.state = 67
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [MiniGoParser.T__0]:
                self.enterOuterAlt(localctx, 1)
                self.state = 63
                self.vardecl()
                pass
            elif token in [MiniGoParser.T__3]:
                self.enterOuterAlt(localctx, 2)
                self.state = 64
                self.constdecl()
                pass
            elif token in [MiniGoParser.T__4]:
                self.enterOuterAlt(localctx, 3)
                self.state = 65
                self.funcdecl()
                pass
            elif token in [MiniGoParser.T__7]:
                self.enterOuterAlt(localctx, 4)
                self.state = 66
                self.typedecl()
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

        def typeID(self):
            return self.getTypedRuleContext(MiniGoParser.TypeIDContext,0)


        def ASSIGN(self):
            return self.getToken(MiniGoParser.ASSIGN, 0)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ExprContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ExprContext,i)


        def arrayVar(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayVarContext,0)


        def LEFT_BRACE(self):
            return self.getToken(MiniGoParser.LEFT_BRACE, 0)

        def RIGHT_BRACE(self):
            return self.getToken(MiniGoParser.RIGHT_BRACE, 0)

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
            self.state = 69
            self.match(MiniGoParser.T__0)
            self.state = 74
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,2,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 70
                    self.match(MiniGoParser.ID)
                    self.state = 71
                    self.match(MiniGoParser.T__1) 
                self.state = 76
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,2,self._ctx)

            self.state = 77
            self.match(MiniGoParser.ID)
            self.state = 122
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,7,self._ctx)
            if la_ == 1:
                self.state = 78
                self.typeID()
                self.state = 89
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==MiniGoParser.ASSIGN:
                    self.state = 79
                    self.match(MiniGoParser.ASSIGN)
                    self.state = 85
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,3,self._ctx)
                    while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                        if _alt==1:
                            self.state = 80
                            self.expr(0)
                            self.state = 81
                            self.match(MiniGoParser.T__1) 
                        self.state = 87
                        self._errHandler.sync(self)
                        _alt = self._interp.adaptivePredict(self._input,3,self._ctx)

                    self.state = 88
                    self.expr(0)


                pass

            elif la_ == 2:
                self.state = 91
                self.match(MiniGoParser.ASSIGN)
                self.state = 97
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,5,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 92
                        self.expr(0)
                        self.state = 93
                        self.match(MiniGoParser.T__1) 
                    self.state = 99
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,5,self._ctx)

                self.state = 100
                self.expr(0)
                pass

            elif la_ == 3:
                self.state = 101
                self.match(MiniGoParser.ASSIGN)
                self.state = 102
                self.arrayVar()
                pass

            elif la_ == 4:
                self.state = 103
                self.match(MiniGoParser.ID)
                self.state = 104
                self.match(MiniGoParser.ASSIGN)
                self.state = 105
                self.match(MiniGoParser.ID)
                self.state = 106
                self.match(MiniGoParser.LEFT_BRACE)
                self.state = 114
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,6,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 107
                        self.match(MiniGoParser.ID)
                        self.state = 108
                        self.match(MiniGoParser.T__2)
                        self.state = 109
                        self.expr(0)
                        self.state = 110
                        self.match(MiniGoParser.T__1) 
                    self.state = 116
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,6,self._ctx)

                self.state = 117
                self.match(MiniGoParser.ID)
                self.state = 118
                self.match(MiniGoParser.T__2)
                self.state = 119
                self.expr(0)
                self.state = 120
                self.match(MiniGoParser.RIGHT_BRACE)
                pass


            self.state = 125
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 124
                self.match(MiniGoParser.SEMI)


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

        def ASSIGN(self):
            return self.getToken(MiniGoParser.ASSIGN, 0)

        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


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
        self.enterRule(localctx, 6, self.RULE_constdecl)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 127
            self.match(MiniGoParser.T__3)
            self.state = 128
            self.match(MiniGoParser.ID)
            self.state = 129
            self.match(MiniGoParser.ASSIGN)
            self.state = 130
            self.expr(0)
            self.state = 131
            self.match(MiniGoParser.SEMI)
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

        def LEFT_BRACE(self):
            return self.getToken(MiniGoParser.LEFT_BRACE, 0)

        def RIGHT_BRACE(self):
            return self.getToken(MiniGoParser.RIGHT_BRACE, 0)

        def typeID(self):
            return self.getTypedRuleContext(MiniGoParser.TypeIDContext,0)


        def stmt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.StmtContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.StmtContext,i)


        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def param(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ParamContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ParamContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_funcdecl

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFuncdecl" ):
                return visitor.visitFuncdecl(self)
            else:
                return visitor.visitChildren(self)




    def funcdecl(self):

        localctx = MiniGoParser.FuncdeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_funcdecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 133
            self.match(MiniGoParser.T__4)
            self.state = 172
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [MiniGoParser.ID]:
                self.state = 134
                self.match(MiniGoParser.ID)
                self.state = 135
                self.match(MiniGoParser.T__5)
                self.state = 144
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==MiniGoParser.ID:
                    self.state = 136
                    self.param()
                    self.state = 141
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    while _la==MiniGoParser.T__1:
                        self.state = 137
                        self.match(MiniGoParser.T__1)
                        self.state = 138
                        self.param()
                        self.state = 143
                        self._errHandler.sync(self)
                        _la = self._input.LA(1)



                self.state = 146
                self.match(MiniGoParser.T__6)
                pass
            elif token in [MiniGoParser.T__5]:
                self.state = 147
                self.match(MiniGoParser.T__5)
                self.state = 156
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==MiniGoParser.ID:
                    self.state = 148
                    self.param()
                    self.state = 153
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    while _la==MiniGoParser.T__1:
                        self.state = 149
                        self.match(MiniGoParser.T__1)
                        self.state = 150
                        self.param()
                        self.state = 155
                        self._errHandler.sync(self)
                        _la = self._input.LA(1)



                self.state = 158
                self.match(MiniGoParser.T__6)
                self.state = 159
                self.match(MiniGoParser.ID)
                self.state = 160
                self.match(MiniGoParser.T__5)
                self.state = 169
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==MiniGoParser.ID:
                    self.state = 161
                    self.param()
                    self.state = 166
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    while _la==MiniGoParser.T__1:
                        self.state = 162
                        self.match(MiniGoParser.T__1)
                        self.state = 163
                        self.param()
                        self.state = 168
                        self._errHandler.sync(self)
                        _la = self._input.LA(1)



                self.state = 171
                self.match(MiniGoParser.T__6)
                pass
            else:
                raise NoViableAltException(self)

            self.state = 175
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__10) | (1 << MiniGoParser.T__11) | (1 << MiniGoParser.T__12) | (1 << MiniGoParser.T__14) | (1 << MiniGoParser.BOOL) | (1 << MiniGoParser.ID))) != 0):
                self.state = 174
                self.typeID()


            self.state = 177
            self.match(MiniGoParser.LEFT_BRACE)
            self.state = 181
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__0) | (1 << MiniGoParser.T__16) | (1 << MiniGoParser.T__18) | (1 << MiniGoParser.BREAK) | (1 << MiniGoParser.CONTINUE) | (1 << MiniGoParser.RETURN) | (1 << MiniGoParser.ID))) != 0):
                self.state = 178
                self.stmt()
                self.state = 183
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 184
            self.match(MiniGoParser.RIGHT_BRACE)
            self.state = 186
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 185
                self.match(MiniGoParser.SEMI)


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

        def typeID(self):
            return self.getTypedRuleContext(MiniGoParser.TypeIDContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_param

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParam" ):
                return visitor.visitParam(self)
            else:
                return visitor.visitChildren(self)




    def param(self):

        localctx = MiniGoParser.ParamContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_param)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 192
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,19,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 188
                    self.match(MiniGoParser.ID)
                    self.state = 189
                    self.match(MiniGoParser.T__1) 
                self.state = 194
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,19,self._ctx)

            self.state = 195
            self.match(MiniGoParser.ID)
            self.state = 196
            self.typeID()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TypedeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def LEFT_BRACE(self):
            return self.getToken(MiniGoParser.LEFT_BRACE, 0)

        def RIGHT_BRACE(self):
            return self.getToken(MiniGoParser.RIGHT_BRACE, 0)

        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def fielddecl(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.FielddeclContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.FielddeclContext,i)


        def methoddecl(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.MethoddeclContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.MethoddeclContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_typedecl

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTypedecl" ):
                return visitor.visitTypedecl(self)
            else:
                return visitor.visitChildren(self)




    def typedecl(self):

        localctx = MiniGoParser.TypedeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_typedecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 198
            self.match(MiniGoParser.T__7)
            self.state = 199
            self.match(MiniGoParser.ID)
            self.state = 218
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [MiniGoParser.T__8]:
                self.state = 200
                self.match(MiniGoParser.T__8)
                self.state = 201
                self.match(MiniGoParser.LEFT_BRACE)
                self.state = 205
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==MiniGoParser.ID:
                    self.state = 202
                    self.fielddecl()
                    self.state = 207
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 208
                self.match(MiniGoParser.RIGHT_BRACE)
                pass
            elif token in [MiniGoParser.T__9]:
                self.state = 209
                self.match(MiniGoParser.T__9)
                self.state = 210
                self.match(MiniGoParser.LEFT_BRACE)
                self.state = 214
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==MiniGoParser.ID:
                    self.state = 211
                    self.methoddecl()
                    self.state = 216
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 217
                self.match(MiniGoParser.RIGHT_BRACE)
                pass
            else:
                raise NoViableAltException(self)

            self.state = 221
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 220
                self.match(MiniGoParser.SEMI)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FielddeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def typeID(self):
            return self.getTypedRuleContext(MiniGoParser.TypeIDContext,0)


        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_fielddecl

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFielddecl" ):
                return visitor.visitFielddecl(self)
            else:
                return visitor.visitChildren(self)




    def fielddecl(self):

        localctx = MiniGoParser.FielddeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_fielddecl)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 223
            self.match(MiniGoParser.ID)
            self.state = 224
            self.typeID()
            self.state = 225
            self.match(MiniGoParser.SEMI)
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

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def param(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ParamContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ParamContext,i)


        def typeID(self):
            return self.getTypedRuleContext(MiniGoParser.TypeIDContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_methoddecl

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMethoddecl" ):
                return visitor.visitMethoddecl(self)
            else:
                return visitor.visitChildren(self)




    def methoddecl(self):

        localctx = MiniGoParser.MethoddeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_methoddecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 227
            self.match(MiniGoParser.ID)
            self.state = 228
            self.match(MiniGoParser.T__5)
            self.state = 237
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.ID:
                self.state = 229
                self.param()
                self.state = 234
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==MiniGoParser.T__1:
                    self.state = 230
                    self.match(MiniGoParser.T__1)
                    self.state = 231
                    self.param()
                    self.state = 236
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)



            self.state = 239
            self.match(MiniGoParser.T__6)
            self.state = 241
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__10) | (1 << MiniGoParser.T__11) | (1 << MiniGoParser.T__12) | (1 << MiniGoParser.T__14) | (1 << MiniGoParser.BOOL) | (1 << MiniGoParser.ID))) != 0):
                self.state = 240
                self.typeID()


            self.state = 243
            self.match(MiniGoParser.SEMI)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TypeIDContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def BOOL(self):
            return self.getToken(MiniGoParser.BOOL, 0)

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def arrayVar(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayVarContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_typeID

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTypeID" ):
                return visitor.visitTypeID(self)
            else:
                return visitor.visitChildren(self)




    def typeID(self):

        localctx = MiniGoParser.TypeIDContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_typeID)
        try:
            self.state = 251
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [MiniGoParser.T__10]:
                self.enterOuterAlt(localctx, 1)
                self.state = 245
                self.match(MiniGoParser.T__10)
                pass
            elif token in [MiniGoParser.T__11]:
                self.enterOuterAlt(localctx, 2)
                self.state = 246
                self.match(MiniGoParser.T__11)
                pass
            elif token in [MiniGoParser.BOOL]:
                self.enterOuterAlt(localctx, 3)
                self.state = 247
                self.match(MiniGoParser.BOOL)
                pass
            elif token in [MiniGoParser.T__12]:
                self.enterOuterAlt(localctx, 4)
                self.state = 248
                self.match(MiniGoParser.T__12)
                pass
            elif token in [MiniGoParser.ID]:
                self.enterOuterAlt(localctx, 5)
                self.state = 249
                self.match(MiniGoParser.ID)
                pass
            elif token in [MiniGoParser.T__14]:
                self.enterOuterAlt(localctx, 6)
                self.state = 250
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


    class StmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def vardecl(self):
            return self.getTypedRuleContext(MiniGoParser.VardeclContext,0)


        def assignstmt(self):
            return self.getTypedRuleContext(MiniGoParser.AssignstmtContext,0)


        def returnstmt(self):
            return self.getTypedRuleContext(MiniGoParser.ReturnstmtContext,0)


        def ifstmt(self):
            return self.getTypedRuleContext(MiniGoParser.IfstmtContext,0)


        def forstmt(self):
            return self.getTypedRuleContext(MiniGoParser.ForstmtContext,0)


        def callstmt(self):
            return self.getTypedRuleContext(MiniGoParser.CallstmtContext,0)


        def breakstmt(self):
            return self.getTypedRuleContext(MiniGoParser.BreakstmtContext,0)


        def continuestmt(self):
            return self.getTypedRuleContext(MiniGoParser.ContinuestmtContext,0)


        def funccal(self):
            return self.getTypedRuleContext(MiniGoParser.FunccalContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_stmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStmt" ):
                return visitor.visitStmt(self)
            else:
                return visitor.visitChildren(self)




    def stmt(self):

        localctx = MiniGoParser.StmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_stmt)
        try:
            self.state = 262
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,28,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 253
                self.vardecl()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 254
                self.assignstmt()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 255
                self.returnstmt()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 256
                self.ifstmt()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 257
                self.forstmt()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 258
                self.callstmt()
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 259
                self.breakstmt()
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 260
                self.continuestmt()
                pass

            elif la_ == 9:
                self.enterOuterAlt(localctx, 9)
                self.state = 261
                self.funccal()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FunccalContext(ParserRuleContext):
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

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ExprContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ExprContext,i)


        def funccal(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.FunccalContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.FunccalContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_funccal

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFunccal" ):
                return visitor.visitFunccal(self)
            else:
                return visitor.visitChildren(self)




    def funccal(self):

        localctx = MiniGoParser.FunccalContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_funccal)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 266
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,29,self._ctx)
            if la_ == 1:
                self.state = 264
                self.match(MiniGoParser.ID)
                self.state = 265
                self.match(MiniGoParser.T__13)


            self.state = 268
            self.match(MiniGoParser.ID)
            self.state = 269
            self.match(MiniGoParser.T__5)
            self.state = 284
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__5) | (1 << MiniGoParser.T__14) | (1 << MiniGoParser.T__33) | (1 << MiniGoParser.T__34) | (1 << MiniGoParser.T__35) | (1 << MiniGoParser.NIL) | (1 << MiniGoParser.ID) | (1 << MiniGoParser.INTLIT) | (1 << MiniGoParser.FLOATLIT) | (1 << MiniGoParser.STRINGLIT))) != 0):
                self.state = 272
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,30,self._ctx)
                if la_ == 1:
                    self.state = 270
                    self.expr(0)
                    pass

                elif la_ == 2:
                    self.state = 271
                    self.funccal()
                    pass


                self.state = 281
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==MiniGoParser.T__1:
                    self.state = 274
                    self.match(MiniGoParser.T__1)
                    self.state = 277
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,31,self._ctx)
                    if la_ == 1:
                        self.state = 275
                        self.expr(0)
                        pass

                    elif la_ == 2:
                        self.state = 276
                        self.funccal()
                        pass


                    self.state = 283
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)



            self.state = 286
            self.match(MiniGoParser.T__6)
            self.state = 288
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,34,self._ctx)
            if la_ == 1:
                self.state = 287
                self.match(MiniGoParser.SEMI)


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

        def assign_op(self):
            return self.getTypedRuleContext(MiniGoParser.Assign_opContext,0)


        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def arrayaccess(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ArrayaccessContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ArrayaccessContext,i)


        def structaccess(self):
            return self.getTypedRuleContext(MiniGoParser.StructaccessContext,0)


        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def arrayVar(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayVarContext,0)


        def funccal(self):
            return self.getTypedRuleContext(MiniGoParser.FunccalContext,0)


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
        self.enterRule(localctx, 24, self.RULE_assignstmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 293
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,35,self._ctx)
            if la_ == 1:
                self.state = 290
                self.match(MiniGoParser.ID)
                pass

            elif la_ == 2:
                self.state = 291
                self.arrayaccess()
                pass

            elif la_ == 3:
                self.state = 292
                self.structaccess()
                pass


            self.state = 295
            self.assign_op()
            self.state = 300
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,36,self._ctx)
            if la_ == 1:
                self.state = 296
                self.expr(0)
                pass

            elif la_ == 2:
                self.state = 297
                self.arrayVar()
                pass

            elif la_ == 3:
                self.state = 298
                self.funccal()
                pass

            elif la_ == 4:
                self.state = 299
                self.arrayaccess()
                pass


            self.state = 303
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,37,self._ctx)
            if la_ == 1:
                self.state = 302
                self.match(MiniGoParser.SEMI)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArrayaccessContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_arrayaccess

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArrayaccess" ):
                return visitor.visitArrayaccess(self)
            else:
                return visitor.visitChildren(self)




    def arrayaccess(self):

        localctx = MiniGoParser.ArrayaccessContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_arrayaccess)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 305
            self.match(MiniGoParser.ID)
            self.state = 306
            self.match(MiniGoParser.T__14)
            self.state = 307
            self.expr(0)
            self.state = 308
            self.match(MiniGoParser.T__15)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StructaccessContext(ParserRuleContext):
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
            return MiniGoParser.RULE_structaccess

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStructaccess" ):
                return visitor.visitStructaccess(self)
            else:
                return visitor.visitChildren(self)




    def structaccess(self):

        localctx = MiniGoParser.StructaccessContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_structaccess)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 310
            self.match(MiniGoParser.ID)
            self.state = 311
            self.match(MiniGoParser.T__13)
            self.state = 312
            self.match(MiniGoParser.ID)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Assign_opContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def COLON_ASSIGN(self):
            return self.getToken(MiniGoParser.COLON_ASSIGN, 0)

        def ASSIGN(self):
            return self.getToken(MiniGoParser.ASSIGN, 0)

        def ADD_ASSIGN(self):
            return self.getToken(MiniGoParser.ADD_ASSIGN, 0)

        def SUB_ASSIGN(self):
            return self.getToken(MiniGoParser.SUB_ASSIGN, 0)

        def MUL_ASSIGN(self):
            return self.getToken(MiniGoParser.MUL_ASSIGN, 0)

        def DIV_ASSIGN(self):
            return self.getToken(MiniGoParser.DIV_ASSIGN, 0)

        def MOD_ASSIGN(self):
            return self.getToken(MiniGoParser.MOD_ASSIGN, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_assign_op

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAssign_op" ):
                return visitor.visitAssign_op(self)
            else:
                return visitor.visitChildren(self)




    def assign_op(self):

        localctx = MiniGoParser.Assign_opContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_assign_op)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 314
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.COLON_ASSIGN) | (1 << MiniGoParser.ASSIGN) | (1 << MiniGoParser.ADD_ASSIGN) | (1 << MiniGoParser.SUB_ASSIGN) | (1 << MiniGoParser.MUL_ASSIGN) | (1 << MiniGoParser.DIV_ASSIGN) | (1 << MiniGoParser.MOD_ASSIGN))) != 0)):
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


    class ReturnstmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def RETURN(self):
            return self.getToken(MiniGoParser.RETURN, 0)

        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_returnstmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitReturnstmt" ):
                return visitor.visitReturnstmt(self)
            else:
                return visitor.visitChildren(self)




    def returnstmt(self):

        localctx = MiniGoParser.ReturnstmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_returnstmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 316
            self.match(MiniGoParser.RETURN)
            self.state = 318
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__5) | (1 << MiniGoParser.T__14) | (1 << MiniGoParser.T__33) | (1 << MiniGoParser.T__34) | (1 << MiniGoParser.T__35) | (1 << MiniGoParser.NIL) | (1 << MiniGoParser.ID) | (1 << MiniGoParser.INTLIT) | (1 << MiniGoParser.FLOATLIT) | (1 << MiniGoParser.STRINGLIT))) != 0):
                self.state = 317
                self.expr(0)


            self.state = 320
            self.match(MiniGoParser.SEMI)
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


        def LEFT_BRACE(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.LEFT_BRACE)
            else:
                return self.getToken(MiniGoParser.LEFT_BRACE, i)

        def RIGHT_BRACE(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.RIGHT_BRACE)
            else:
                return self.getToken(MiniGoParser.RIGHT_BRACE, i)

        def stmt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.StmtContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.StmtContext,i)


        def SEMI(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.SEMI)
            else:
                return self.getToken(MiniGoParser.SEMI, i)

        def getRuleIndex(self):
            return MiniGoParser.RULE_ifstmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIfstmt" ):
                return visitor.visitIfstmt(self)
            else:
                return visitor.visitChildren(self)




    def ifstmt(self):

        localctx = MiniGoParser.IfstmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_ifstmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 322
            self.match(MiniGoParser.T__16)
            self.state = 323
            self.expr(0)
            self.state = 324
            self.match(MiniGoParser.LEFT_BRACE)
            self.state = 328
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__0) | (1 << MiniGoParser.T__16) | (1 << MiniGoParser.T__18) | (1 << MiniGoParser.BREAK) | (1 << MiniGoParser.CONTINUE) | (1 << MiniGoParser.RETURN) | (1 << MiniGoParser.ID))) != 0):
                self.state = 325
                self.stmt()
                self.state = 330
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 331
            self.match(MiniGoParser.RIGHT_BRACE)
            self.state = 333
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 332
                self.match(MiniGoParser.SEMI)


            self.state = 347
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.T__17:
                self.state = 335
                self.match(MiniGoParser.T__17)
                self.state = 336
                self.match(MiniGoParser.LEFT_BRACE)
                self.state = 340
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__0) | (1 << MiniGoParser.T__16) | (1 << MiniGoParser.T__18) | (1 << MiniGoParser.BREAK) | (1 << MiniGoParser.CONTINUE) | (1 << MiniGoParser.RETURN) | (1 << MiniGoParser.ID))) != 0):
                    self.state = 337
                    self.stmt()
                    self.state = 342
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 343
                self.match(MiniGoParser.RIGHT_BRACE)
                self.state = 345
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==MiniGoParser.SEMI:
                    self.state = 344
                    self.match(MiniGoParser.SEMI)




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

        def LEFT_BRACE(self):
            return self.getToken(MiniGoParser.LEFT_BRACE, 0)

        def RIGHT_BRACE(self):
            return self.getToken(MiniGoParser.RIGHT_BRACE, 0)

        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def stmt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.StmtContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.StmtContext,i)


        def SEMI(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.SEMI)
            else:
                return self.getToken(MiniGoParser.SEMI, i)

        def assignstmt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.AssignstmtContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.AssignstmtContext,i)


        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

        def COLON_ASSIGN(self):
            return self.getToken(MiniGoParser.COLON_ASSIGN, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_forstmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitForstmt" ):
                return visitor.visitForstmt(self)
            else:
                return visitor.visitChildren(self)




    def forstmt(self):

        localctx = MiniGoParser.ForstmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_forstmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 349
            self.match(MiniGoParser.T__18)
            self.state = 363
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,44,self._ctx)
            if la_ == 1:
                self.state = 350
                self.assignstmt()
                self.state = 351
                self.match(MiniGoParser.SEMI)
                self.state = 352
                self.expr(0)
                self.state = 353
                self.match(MiniGoParser.SEMI)
                self.state = 354
                self.assignstmt()
                pass

            elif la_ == 2:
                self.state = 356
                self.match(MiniGoParser.ID)
                self.state = 357
                self.match(MiniGoParser.T__1)
                self.state = 358
                self.match(MiniGoParser.ID)
                self.state = 359
                self.match(MiniGoParser.COLON_ASSIGN)
                self.state = 360
                self.match(MiniGoParser.T__19)
                self.state = 361
                self.match(MiniGoParser.ID)
                pass

            elif la_ == 3:
                self.state = 362
                self.expr(0)
                pass


            self.state = 365
            self.match(MiniGoParser.LEFT_BRACE)
            self.state = 369
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__0) | (1 << MiniGoParser.T__16) | (1 << MiniGoParser.T__18) | (1 << MiniGoParser.BREAK) | (1 << MiniGoParser.CONTINUE) | (1 << MiniGoParser.RETURN) | (1 << MiniGoParser.ID))) != 0):
                self.state = 366
                self.stmt()
                self.state = 371
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 372
            self.match(MiniGoParser.RIGHT_BRACE)
            self.state = 374
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 373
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

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ExprContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ExprContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_callstmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCallstmt" ):
                return visitor.visitCallstmt(self)
            else:
                return visitor.visitChildren(self)




    def callstmt(self):

        localctx = MiniGoParser.CallstmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_callstmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 376
            self.match(MiniGoParser.ID)
            self.state = 377
            self.match(MiniGoParser.T__5)
            self.state = 386
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__5) | (1 << MiniGoParser.T__14) | (1 << MiniGoParser.T__33) | (1 << MiniGoParser.T__34) | (1 << MiniGoParser.T__35) | (1 << MiniGoParser.NIL) | (1 << MiniGoParser.ID) | (1 << MiniGoParser.INTLIT) | (1 << MiniGoParser.FLOATLIT) | (1 << MiniGoParser.STRINGLIT))) != 0):
                self.state = 378
                self.expr(0)
                self.state = 383
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==MiniGoParser.T__1:
                    self.state = 379
                    self.match(MiniGoParser.T__1)
                    self.state = 380
                    self.expr(0)
                    self.state = 385
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)



            self.state = 388
            self.match(MiniGoParser.T__6)
            self.state = 389
            self.match(MiniGoParser.SEMI)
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
        self.enterRule(localctx, 40, self.RULE_breakstmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 391
            self.match(MiniGoParser.BREAK)
            self.state = 392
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
        self.enterRule(localctx, 42, self.RULE_continuestmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 394
            self.match(MiniGoParser.CONTINUE)
            self.state = 395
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

        def INTLIT(self):
            return self.getToken(MiniGoParser.INTLIT, 0)

        def FLOATLIT(self):
            return self.getToken(MiniGoParser.FLOATLIT, 0)

        def STRINGLIT(self):
            return self.getToken(MiniGoParser.STRINGLIT, 0)

        def BOOL(self):
            return self.getToken(MiniGoParser.BOOL, 0)

        def NIL(self):
            return self.getToken(MiniGoParser.NIL, 0)

        def arrayVar(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayVarContext,0)


        def arrayType(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayTypeContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_funcVar

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFuncVar" ):
                return visitor.visitFuncVar(self)
            else:
                return visitor.visitChildren(self)




    def funcVar(self):

        localctx = MiniGoParser.FuncVarContext(self, self._ctx, self.state)
        self.enterRule(localctx, 44, self.RULE_funcVar)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 397
            self.match(MiniGoParser.ID)
            self.state = 398
            self.match(MiniGoParser.T__2)
            self.state = 406
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [MiniGoParser.INTLIT]:
                self.state = 399
                self.match(MiniGoParser.INTLIT)
                pass
            elif token in [MiniGoParser.FLOATLIT]:
                self.state = 400
                self.match(MiniGoParser.FLOATLIT)
                pass
            elif token in [MiniGoParser.STRINGLIT]:
                self.state = 401
                self.match(MiniGoParser.STRINGLIT)
                pass
            elif token in [MiniGoParser.BOOL]:
                self.state = 402
                self.match(MiniGoParser.BOOL)
                pass
            elif token in [MiniGoParser.NIL]:
                self.state = 403
                self.match(MiniGoParser.NIL)
                pass
            elif token in [MiniGoParser.T__14]:
                self.state = 404
                self.arrayVar()
                pass
            elif token in [MiniGoParser.LEFT_BRACE]:
                self.state = 405
                self.arrayType()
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


    class ArrayTypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LEFT_BRACE(self):
            return self.getToken(MiniGoParser.LEFT_BRACE, 0)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ExprContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ExprContext,i)


        def RIGHT_BRACE(self):
            return self.getToken(MiniGoParser.RIGHT_BRACE, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_arrayType

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArrayType" ):
                return visitor.visitArrayType(self)
            else:
                return visitor.visitChildren(self)




    def arrayType(self):

        localctx = MiniGoParser.ArrayTypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 46, self.RULE_arrayType)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 408
            self.match(MiniGoParser.LEFT_BRACE)
            self.state = 409
            self.expr(0)
            self.state = 414
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==MiniGoParser.T__1:
                self.state = 410
                self.match(MiniGoParser.T__1)
                self.state = 411
                self.expr(0)
                self.state = 416
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 417
            self.match(MiniGoParser.RIGHT_BRACE)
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

        def typeID(self):
            return self.getTypedRuleContext(MiniGoParser.TypeIDContext,0)


        def multimarray(self):
            return self.getTypedRuleContext(MiniGoParser.MultimarrayContext,0)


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
            return MiniGoParser.RULE_arrayVar

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArrayVar" ):
                return visitor.visitArrayVar(self)
            else:
                return visitor.visitChildren(self)




    def arrayVar(self):

        localctx = MiniGoParser.ArrayVarContext(self, self._ctx, self.state)
        self.enterRule(localctx, 48, self.RULE_arrayVar)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 422 
            self._errHandler.sync(self)
            _alt = 1
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt == 1:
                    self.state = 419
                    self.match(MiniGoParser.T__14)
                    self.state = 420
                    _la = self._input.LA(1)
                    if not(_la==MiniGoParser.ID or _la==MiniGoParser.INTLIT):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 421
                    self.match(MiniGoParser.T__15)

                else:
                    raise NoViableAltException(self)
                self.state = 424 
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,51,self._ctx)

            self.state = 427
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,52,self._ctx)
            if la_ == 1:
                self.state = 426
                self.typeID()


            self.state = 430
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,53,self._ctx)
            if la_ == 1:
                self.state = 429
                self.multimarray()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MultimarrayContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LEFT_BRACE(self):
            return self.getToken(MiniGoParser.LEFT_BRACE, 0)

        def RIGHT_BRACE(self):
            return self.getToken(MiniGoParser.RIGHT_BRACE, 0)

        def multimarray(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.MultimarrayContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.MultimarrayContext,i)


        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ExprContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ExprContext,i)


        def objectVar(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ObjectVarContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ObjectVarContext,i)


        def funccal(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.FunccalContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.FunccalContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_multimarray

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMultimarray" ):
                return visitor.visitMultimarray(self)
            else:
                return visitor.visitChildren(self)




    def multimarray(self):

        localctx = MiniGoParser.MultimarrayContext(self, self._ctx, self.state)
        self.enterRule(localctx, 50, self.RULE_multimarray)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 432
            self.match(MiniGoParser.LEFT_BRACE)
            self.state = 458
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [MiniGoParser.LEFT_BRACE]:
                self.state = 438
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,54,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 433
                        self.multimarray()
                        self.state = 434
                        self.match(MiniGoParser.T__1) 
                    self.state = 440
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,54,self._ctx)

                self.state = 441
                self.multimarray()
                pass
            elif token in [MiniGoParser.T__5, MiniGoParser.T__14, MiniGoParser.T__33, MiniGoParser.T__34, MiniGoParser.T__35, MiniGoParser.NIL, MiniGoParser.ID, MiniGoParser.INTLIT, MiniGoParser.FLOATLIT, MiniGoParser.STRINGLIT]:
                self.state = 445
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,55,self._ctx)
                if la_ == 1:
                    self.state = 442
                    self.expr(0)
                    pass

                elif la_ == 2:
                    self.state = 443
                    self.objectVar()
                    pass

                elif la_ == 3:
                    self.state = 444
                    self.funccal()
                    pass


                self.state = 455
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==MiniGoParser.T__1:
                    self.state = 447
                    self.match(MiniGoParser.T__1)
                    self.state = 451
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,56,self._ctx)
                    if la_ == 1:
                        self.state = 448
                        self.expr(0)
                        pass

                    elif la_ == 2:
                        self.state = 449
                        self.objectVar()
                        pass

                    elif la_ == 3:
                        self.state = 450
                        self.funccal()
                        pass


                    self.state = 457
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass
            else:
                raise NoViableAltException(self)

            self.state = 460
            self.match(MiniGoParser.RIGHT_BRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ObjectVarContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def LEFT_BRACE(self):
            return self.getToken(MiniGoParser.LEFT_BRACE, 0)

        def funcVar(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.FuncVarContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.FuncVarContext,i)


        def RIGHT_BRACE(self):
            return self.getToken(MiniGoParser.RIGHT_BRACE, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_objectVar

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitObjectVar" ):
                return visitor.visitObjectVar(self)
            else:
                return visitor.visitChildren(self)




    def objectVar(self):

        localctx = MiniGoParser.ObjectVarContext(self, self._ctx, self.state)
        self.enterRule(localctx, 52, self.RULE_objectVar)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 462
            self.match(MiniGoParser.ID)
            self.state = 463
            self.match(MiniGoParser.LEFT_BRACE)
            self.state = 469
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,59,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 464
                    self.funcVar()
                    self.state = 465
                    self.match(MiniGoParser.T__1) 
                self.state = 471
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,59,self._ctx)

            self.state = 472
            self.funcVar()
            self.state = 473
            self.match(MiniGoParser.RIGHT_BRACE)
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

        def INTLIT(self):
            return self.getToken(MiniGoParser.INTLIT, 0)

        def FLOATLIT(self):
            return self.getToken(MiniGoParser.FLOATLIT, 0)

        def STRINGLIT(self):
            return self.getToken(MiniGoParser.STRINGLIT, 0)

        def NIL(self):
            return self.getToken(MiniGoParser.NIL, 0)

        def LEFT_BRACE(self):
            return self.getToken(MiniGoParser.LEFT_BRACE, 0)

        def funcVar(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.FuncVarContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.FuncVarContext,i)


        def RIGHT_BRACE(self):
            return self.getToken(MiniGoParser.RIGHT_BRACE, 0)

        def arrayVar(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayVarContext,0)


        def objectVar(self):
            return self.getTypedRuleContext(MiniGoParser.ObjectVarContext,0)


        def funccal(self):
            return self.getTypedRuleContext(MiniGoParser.FunccalContext,0)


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
            self.state = 526
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,64,self._ctx)
            if la_ == 1:
                self.state = 476
                self.match(MiniGoParser.T__33)
                self.state = 477
                self.expr(15)
                pass

            elif la_ == 2:
                self.state = 478
                self.match(MiniGoParser.T__5)
                self.state = 479
                self.expr(0)
                self.state = 480
                self.match(MiniGoParser.T__6)
                pass

            elif la_ == 3:
                self.state = 482
                self.match(MiniGoParser.ID)
                pass

            elif la_ == 4:
                self.state = 483
                self.match(MiniGoParser.ID)
                self.state = 484
                self.match(MiniGoParser.T__13)
                self.state = 485
                self.match(MiniGoParser.ID)
                self.state = 498
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,62,self._ctx)
                if la_ == 1:
                    self.state = 486
                    self.match(MiniGoParser.T__5)
                    self.state = 495
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__5) | (1 << MiniGoParser.T__14) | (1 << MiniGoParser.T__33) | (1 << MiniGoParser.T__34) | (1 << MiniGoParser.T__35) | (1 << MiniGoParser.NIL) | (1 << MiniGoParser.ID) | (1 << MiniGoParser.INTLIT) | (1 << MiniGoParser.FLOATLIT) | (1 << MiniGoParser.STRINGLIT))) != 0):
                        self.state = 487
                        self.expr(0)
                        self.state = 492
                        self._errHandler.sync(self)
                        _la = self._input.LA(1)
                        while _la==MiniGoParser.T__1:
                            self.state = 488
                            self.match(MiniGoParser.T__1)
                            self.state = 489
                            self.expr(0)
                            self.state = 494
                            self._errHandler.sync(self)
                            _la = self._input.LA(1)



                    self.state = 497
                    self.match(MiniGoParser.T__6)


                pass

            elif la_ == 5:
                self.state = 500
                self.match(MiniGoParser.INTLIT)
                pass

            elif la_ == 6:
                self.state = 501
                self.match(MiniGoParser.FLOATLIT)
                pass

            elif la_ == 7:
                self.state = 502
                self.match(MiniGoParser.STRINGLIT)
                pass

            elif la_ == 8:
                self.state = 503
                self.match(MiniGoParser.T__34)
                pass

            elif la_ == 9:
                self.state = 504
                self.match(MiniGoParser.T__35)
                pass

            elif la_ == 10:
                self.state = 505
                self.match(MiniGoParser.NIL)
                pass

            elif la_ == 11:
                self.state = 506
                self.match(MiniGoParser.ID)
                self.state = 507
                self.match(MiniGoParser.LEFT_BRACE)
                self.state = 508
                self.funcVar()
                self.state = 513
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==MiniGoParser.T__1:
                    self.state = 509
                    self.match(MiniGoParser.T__1)
                    self.state = 510
                    self.funcVar()
                    self.state = 515
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 516
                self.match(MiniGoParser.RIGHT_BRACE)
                pass

            elif la_ == 12:
                self.state = 518
                self.arrayVar()
                pass

            elif la_ == 13:
                self.state = 519
                self.match(MiniGoParser.ID)
                self.state = 520
                self.match(MiniGoParser.T__14)
                self.state = 521
                self.expr(0)
                self.state = 522
                self.match(MiniGoParser.T__15)
                pass

            elif la_ == 14:
                self.state = 524
                self.objectVar()
                pass

            elif la_ == 15:
                self.state = 525
                self.funccal()
                pass


            self._ctx.stop = self._input.LT(-1)
            self.state = 539
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,66,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 537
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,65,self._ctx)
                    if la_ == 1:
                        localctx = MiniGoParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 528
                        if not self.precpred(self._ctx, 18):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 18)")
                        self.state = 529
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__20) | (1 << MiniGoParser.T__21) | (1 << MiniGoParser.T__22) | (1 << MiniGoParser.T__23) | (1 << MiniGoParser.T__24))) != 0)):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 530
                        self.expr(19)
                        pass

                    elif la_ == 2:
                        localctx = MiniGoParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 531
                        if not self.precpred(self._ctx, 17):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 17)")
                        self.state = 532
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__25) | (1 << MiniGoParser.T__26) | (1 << MiniGoParser.T__27) | (1 << MiniGoParser.T__28) | (1 << MiniGoParser.T__29) | (1 << MiniGoParser.T__30))) != 0)):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 533
                        self.expr(18)
                        pass

                    elif la_ == 3:
                        localctx = MiniGoParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 534
                        if not self.precpred(self._ctx, 16):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 16)")
                        self.state = 535
                        _la = self._input.LA(1)
                        if not(_la==MiniGoParser.T__31 or _la==MiniGoParser.T__32):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 536
                        self.expr(17)
                        pass

             
                self.state = 541
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,66,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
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
                return self.precpred(self._ctx, 18)
         

            if predIndex == 1:
                return self.precpred(self._ctx, 17)
         

            if predIndex == 2:
                return self.precpred(self._ctx, 16)
         




