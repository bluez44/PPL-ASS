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
        buf.write("\u02b5\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\4\6\t\6\4\7\t\7")
        buf.write("\4\b\t\b\4\t\t\t\4\n\t\n\4\13\t\13\4\f\t\f\4\r\t\r\4\16")
        buf.write("\t\16\4\17\t\17\4\20\t\20\4\21\t\21\4\22\t\22\4\23\t\23")
        buf.write("\4\24\t\24\4\25\t\25\4\26\t\26\4\27\t\27\4\30\t\30\4\31")
        buf.write("\t\31\4\32\t\32\4\33\t\33\4\34\t\34\4\35\t\35\4\36\t\36")
        buf.write("\4\37\t\37\4 \t \4!\t!\4\"\t\"\4#\t#\4$\t$\4%\t%\4&\t")
        buf.write("&\4\'\t\'\4(\t(\4)\t)\4*\t*\4+\t+\4,\t,\4-\t-\4.\t.\4")
        buf.write("/\t/\4\60\t\60\4\61\t\61\4\62\t\62\4\63\t\63\4\64\t\64")
        buf.write("\4\65\t\65\4\66\t\66\4\67\t\67\48\t8\49\t9\4:\t:\4;\t")
        buf.write(";\4<\t<\4=\t=\4>\t>\4?\t?\4@\t@\4A\tA\4B\tB\4C\tC\4D\t")
        buf.write("D\4E\tE\3\2\6\2\u008c\n\2\r\2\16\2\u008d\3\2\3\2\3\3\3")
        buf.write("\3\3\3\3\3\3\3\3\3\5\3\u0098\n\3\3\4\3\4\5\4\u009c\n\4")
        buf.write("\3\4\5\4\u009f\n\4\3\5\3\5\3\5\3\5\3\5\5\5\u00a6\n\5\3")
        buf.write("\6\3\6\3\6\3\6\3\6\3\7\3\7\3\7\5\7\u00b0\n\7\3\7\3\7\3")
        buf.write("\7\5\7\u00b5\n\7\3\b\3\b\3\b\3\b\3\t\3\t\3\t\3\t\7\t\u00bf")
        buf.write("\n\t\f\t\16\t\u00c2\13\t\3\t\3\t\3\n\3\n\3\n\3\n\3\n\7")
        buf.write("\n\u00cb\n\n\f\n\16\n\u00ce\13\n\3\n\3\n\5\n\u00d2\n\n")
        buf.write("\3\n\3\n\5\n\u00d6\n\n\3\13\3\13\3\13\3\13\3\13\7\13\u00dd")
        buf.write("\n\13\f\13\16\13\u00e0\13\13\3\13\7\13\u00e3\n\13\f\13")
        buf.write("\16\13\u00e6\13\13\3\13\3\13\5\13\u00ea\n\13\3\f\3\f\3")
        buf.write("\f\5\f\u00ef\n\f\3\r\3\r\5\r\u00f3\n\r\3\16\3\16\3\16")
        buf.write("\3\16\3\16\7\16\u00fa\n\16\f\16\16\16\u00fd\13\16\3\16")
        buf.write("\3\16\5\16\u0101\n\16\3\17\3\17\3\17\5\17\u0106\n\17\3")
        buf.write("\17\3\17\5\17\u010a\n\17\3\17\5\17\u010d\n\17\3\20\3\20")
        buf.write("\3\21\3\21\3\22\3\22\3\23\3\23\3\23\3\23\5\23\u0119\n")
        buf.write("\23\3\23\3\23\5\23\u011d\n\23\3\23\3\23\3\24\3\24\3\24")
        buf.write("\3\24\3\24\3\24\3\24\3\24\5\24\u0129\n\24\3\24\3\24\5")
        buf.write("\24\u012d\n\24\3\24\3\24\3\25\3\25\3\25\7\25\u0134\n\25")
        buf.write("\f\25\16\25\u0137\13\25\3\26\3\26\3\26\3\27\3\27\3\27")
        buf.write("\7\27\u013f\n\27\f\27\16\27\u0142\13\27\3\30\3\30\3\30")
        buf.write("\3\30\3\30\3\30\3\30\5\30\u014b\n\30\3\31\3\31\3\32\3")
        buf.write("\32\3\33\3\33\3\34\3\34\3\35\3\35\3\36\3\36\3\37\3\37")
        buf.write("\3\37\3\37\6\37\u015d\n\37\r\37\16\37\u015e\3\37\3\37")
        buf.write("\3 \3 \3 \3 \6 \u0167\n \r \16 \u0168\3 \3 \3 \3!\3!\3")
        buf.write("!\3!\7!\u0172\n!\f!\16!\u0175\13!\3!\3!\3!\3!\7!\u017b")
        buf.write("\n!\f!\16!\u017e\13!\5!\u0180\n!\3!\3!\3\"\3\"\7\"\u0186")
        buf.write("\n\"\f\"\16\"\u0189\13\"\3\"\3\"\5\"\u018d\n\"\3#\3#\3")
        buf.write("#\3#\3#\3#\3#\3#\3#\3#\5#\u0199\n#\3$\3$\3$\3$\5$\u019f")
        buf.write("\n$\3%\3%\3%\5%\u01a4\n%\3&\3&\3&\3&\3&\3&\3&\5&\u01ad")
        buf.write("\n&\3\'\3\'\3(\3(\3(\3(\5(\u01b5\n(\3(\5(\u01b8\n(\3)")
        buf.write("\3)\3)\3*\3*\3*\3*\3*\3*\3*\3+\3+\5+\u01c6\n+\3,\3,\3")
        buf.write(",\3,\3,\3,\3,\3,\3-\3-\5-\u01d2\n-\3.\3.\5.\u01d6\n.\3")
        buf.write("/\3/\5/\u01da\n/\3/\5/\u01dd\n/\3\60\3\60\3\60\5\60\u01e2")
        buf.write("\n\60\3\60\6\60\u01e5\n\60\r\60\16\60\u01e6\3\61\3\61")
        buf.write("\3\61\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62")
        buf.write("\3\62\3\62\3\62\3\62\5\62\u01fa\n\62\3\63\3\63\3\63\3")
        buf.write("\63\5\63\u0200\n\63\3\63\3\63\5\63\u0204\n\63\3\64\3\64")
        buf.write("\3\64\3\64\5\64\u020a\n\64\3\64\5\64\u020d\n\64\3\65\3")
        buf.write("\65\3\65\3\65\3\65\3\65\3\65\3\65\5\65\u0217\n\65\3\66")
        buf.write("\5\66\u021a\n\66\3\66\3\66\5\66\u021e\n\66\3\66\3\66\3")
        buf.write("\66\3\66\3\66\5\66\u0225\n\66\3\67\3\67\3\67\3\67\3\67")
        buf.write("\3\67\5\67\u022d\n\67\3\67\3\67\5\67\u0231\n\67\38\38")
        buf.write("\38\38\38\38\38\58\u023a\n8\39\39\3:\3:\3;\3;\3;\3;\3")
        buf.write(";\3;\7;\u0246\n;\f;\16;\u0249\13;\3<\3<\3<\3<\3<\3<\7")
        buf.write("<\u0251\n<\f<\16<\u0254\13<\3=\3=\3=\3=\3=\3=\3=\7=\u025d")
        buf.write("\n=\f=\16=\u0260\13=\3>\3>\3>\3>\3>\3>\7>\u0268\n>\f>")
        buf.write("\16>\u026b\13>\3?\3?\3?\3?\3?\3?\7?\u0273\n?\f?\16?\u0276")
        buf.write("\13?\3@\3@\3@\5@\u027b\n@\3A\3A\3A\3A\3A\3A\3A\3A\3A\3")
        buf.write("A\3A\3A\3A\3A\3A\3A\3A\5A\u028e\nA\3A\3A\7A\u0292\nA\f")
        buf.write("A\16A\u0295\13A\3B\3B\3B\3B\3B\3B\3B\3B\3B\3B\3B\3B\5")
        buf.write("B\u02a3\nB\3B\3B\5B\u02a7\nB\3C\3C\3D\3D\3E\3E\3E\7E\u02b0")
        buf.write("\nE\fE\16E\u02b3\13E\3E\2\btvxz|\u0080F\2\4\6\b\n\f\16")
        buf.write("\20\22\24\26\30\32\34\36 \"$&(*,.\60\62\64\668:<>@BDF")
        buf.write("HJLNPRTVXZ\\^`bdfhjlnprtvxz|~\u0080\u0082\u0084\u0086")
        buf.write("\u0088\2\b\4\2\36\36\66\66\3\2-\62\3\2$)\3\2\37 \3\2!")
        buf.write("#\4\2  ,,\2\u02dc\2\u008b\3\2\2\2\4\u0097\3\2\2\2\6\u009b")
        buf.write("\3\2\2\2\b\u00a0\3\2\2\2\n\u00a7\3\2\2\2\f\u00ac\3\2\2")
        buf.write("\2\16\u00b6\3\2\2\2\20\u00ba\3\2\2\2\22\u00c5\3\2\2\2")
        buf.write("\24\u00d7\3\2\2\2\26\u00eb\3\2\2\2\30\u00f0\3\2\2\2\32")
        buf.write("\u00f4\3\2\2\2\34\u0102\3\2\2\2\36\u010e\3\2\2\2 \u0110")
        buf.write("\3\2\2\2\"\u0112\3\2\2\2$\u0114\3\2\2\2&\u0120\3\2\2\2")
        buf.write("(\u0130\3\2\2\2*\u0138\3\2\2\2,\u013b\3\2\2\2.\u014a\3")
        buf.write("\2\2\2\60\u014c\3\2\2\2\62\u014e\3\2\2\2\64\u0150\3\2")
        buf.write("\2\2\66\u0152\3\2\2\28\u0154\3\2\2\2:\u0156\3\2\2\2<\u015c")
        buf.write("\3\2\2\2>\u0166\3\2\2\2@\u016d\3\2\2\2B\u0183\3\2\2\2")
        buf.write("D\u0198\3\2\2\2F\u019a\3\2\2\2H\u01a3\3\2\2\2J\u01a5\3")
        buf.write("\2\2\2L\u01ae\3\2\2\2N\u01b0\3\2\2\2P\u01b9\3\2\2\2R\u01bc")
        buf.write("\3\2\2\2T\u01c5\3\2\2\2V\u01c7\3\2\2\2X\u01cf\3\2\2\2")
        buf.write("Z\u01d3\3\2\2\2\\\u01d7\3\2\2\2^\u01e4\3\2\2\2`\u01e8")
        buf.write("\3\2\2\2b\u01f9\3\2\2\2d\u01fb\3\2\2\2f\u0205\3\2\2\2")
        buf.write("h\u0216\3\2\2\2j\u0224\3\2\2\2l\u0226\3\2\2\2n\u0239\3")
        buf.write("\2\2\2p\u023b\3\2\2\2r\u023d\3\2\2\2t\u023f\3\2\2\2v\u024a")
        buf.write("\3\2\2\2x\u0255\3\2\2\2z\u0261\3\2\2\2|\u026c\3\2\2\2")
        buf.write("~\u027a\3\2\2\2\u0080\u027c\3\2\2\2\u0082\u02a6\3\2\2")
        buf.write("\2\u0084\u02a8\3\2\2\2\u0086\u02aa\3\2\2\2\u0088\u02ac")
        buf.write("\3\2\2\2\u008a\u008c\5\4\3\2\u008b\u008a\3\2\2\2\u008c")
        buf.write("\u008d\3\2\2\2\u008d\u008b\3\2\2\2\u008d\u008e\3\2\2\2")
        buf.write("\u008e\u008f\3\2\2\2\u008f\u0090\7\2\2\3\u0090\3\3\2\2")
        buf.write("\2\u0091\u0098\5\6\4\2\u0092\u0098\5\f\7\2\u0093\u0098")
        buf.write("\5\24\13\2\u0094\u0098\5\32\16\2\u0095\u0098\5$\23\2\u0096")
        buf.write("\u0098\5&\24\2\u0097\u0091\3\2\2\2\u0097\u0092\3\2\2\2")
        buf.write("\u0097\u0093\3\2\2\2\u0097\u0094\3\2\2\2\u0097\u0095\3")
        buf.write("\2\2\2\u0097\u0096\3\2\2\2\u0098\5\3\2\2\2\u0099\u009c")
        buf.write("\5\b\5\2\u009a\u009c\5\n\6\2\u009b\u0099\3\2\2\2\u009b")
        buf.write("\u009a\3\2\2\2\u009c\u009e\3\2\2\2\u009d\u009f\7=\2\2")
        buf.write("\u009e\u009d\3\2\2\2\u009e\u009f\3\2\2\2\u009f\7\3\2\2")
        buf.write("\2\u00a0\u00a1\7\3\2\2\u00a1\u00a2\7\36\2\2\u00a2\u00a5")
        buf.write("\5.\30\2\u00a3\u00a4\7\63\2\2\u00a4\u00a6\5r:\2\u00a5")
        buf.write("\u00a3\3\2\2\2\u00a5\u00a6\3\2\2\2\u00a6\t\3\2\2\2\u00a7")
        buf.write("\u00a8\7\3\2\2\u00a8\u00a9\7\36\2\2\u00a9\u00aa\7\63\2")
        buf.write("\2\u00aa\u00ab\5r:\2\u00ab\13\3\2\2\2\u00ac\u00ad\7\4")
        buf.write("\2\2\u00ad\u00af\7\36\2\2\u00ae\u00b0\5.\30\2\u00af\u00ae")
        buf.write("\3\2\2\2\u00af\u00b0\3\2\2\2\u00b0\u00b1\3\2\2\2\u00b1")
        buf.write("\u00b2\7\63\2\2\u00b2\u00b4\5r:\2\u00b3\u00b5\7=\2\2\u00b4")
        buf.write("\u00b3\3\2\2\2\u00b4\u00b5\3\2\2\2\u00b5\r\3\2\2\2\u00b6")
        buf.write("\u00b7\7\36\2\2\u00b7\u00b8\7\5\2\2\u00b8\u00b9\5r:\2")
        buf.write("\u00b9\17\3\2\2\2\u00ba\u00bb\7;\2\2\u00bb\u00c0\5r:\2")
        buf.write("\u00bc\u00bd\7\6\2\2\u00bd\u00bf\5r:\2\u00be\u00bc\3\2")
        buf.write("\2\2\u00bf\u00c2\3\2\2\2\u00c0\u00be\3\2\2\2\u00c0\u00c1")
        buf.write("\3\2\2\2\u00c1\u00c3\3\2\2\2\u00c2\u00c0\3\2\2\2\u00c3")
        buf.write("\u00c4\7<\2\2\u00c4\21\3\2\2\2\u00c5\u00c6\7\36\2\2\u00c6")
        buf.write("\u00d1\7;\2\2\u00c7\u00c8\5\16\b\2\u00c8\u00c9\7\6\2\2")
        buf.write("\u00c9\u00cb\3\2\2\2\u00ca\u00c7\3\2\2\2\u00cb\u00ce\3")
        buf.write("\2\2\2\u00cc\u00ca\3\2\2\2\u00cc\u00cd\3\2\2\2\u00cd\u00cf")
        buf.write("\3\2\2\2\u00ce\u00cc\3\2\2\2\u00cf\u00d2\5\16\b\2\u00d0")
        buf.write("\u00d2\3\2\2\2\u00d1\u00cc\3\2\2\2\u00d1\u00d0\3\2\2\2")
        buf.write("\u00d2\u00d3\3\2\2\2\u00d3\u00d5\7<\2\2\u00d4\u00d6\7")
        buf.write("=\2\2\u00d5\u00d4\3\2\2\2\u00d5\u00d6\3\2\2\2\u00d6\23")
        buf.write("\3\2\2\2\u00d7\u00d8\7\7\2\2\u00d8\u00d9\7\36\2\2\u00d9")
        buf.write("\u00da\7\b\2\2\u00da\u00de\7;\2\2\u00db\u00dd\5\26\f\2")
        buf.write("\u00dc\u00db\3\2\2\2\u00dd\u00e0\3\2\2\2\u00de\u00dc\3")
        buf.write("\2\2\2\u00de\u00df\3\2\2\2\u00df\u00e4\3\2\2\2\u00e0\u00de")
        buf.write("\3\2\2\2\u00e1\u00e3\5\30\r\2\u00e2\u00e1\3\2\2\2\u00e3")
        buf.write("\u00e6\3\2\2\2\u00e4\u00e2\3\2\2\2\u00e4\u00e5\3\2\2\2")
        buf.write("\u00e5\u00e7\3\2\2\2\u00e6\u00e4\3\2\2\2\u00e7\u00e9\7")
        buf.write("<\2\2\u00e8\u00ea\7=\2\2\u00e9\u00e8\3\2\2\2\u00e9\u00ea")
        buf.write("\3\2\2\2\u00ea\25\3\2\2\2\u00eb\u00ec\7\36\2\2\u00ec\u00ee")
        buf.write("\5.\30\2\u00ed\u00ef\7=\2\2\u00ee\u00ed\3\2\2\2\u00ee")
        buf.write("\u00ef\3\2\2\2\u00ef\27\3\2\2\2\u00f0\u00f2\5&\24\2\u00f1")
        buf.write("\u00f3\7=\2\2\u00f2\u00f1\3\2\2\2\u00f2\u00f3\3\2\2\2")
        buf.write("\u00f3\31\3\2\2\2\u00f4\u00f5\7\7\2\2\u00f5\u00f6\7\36")
        buf.write("\2\2\u00f6\u00f7\7\t\2\2\u00f7\u00fb\7;\2\2\u00f8\u00fa")
        buf.write("\5\34\17\2\u00f9\u00f8\3\2\2\2\u00fa\u00fd\3\2\2\2\u00fb")
        buf.write("\u00f9\3\2\2\2\u00fb\u00fc\3\2\2\2\u00fc\u00fe\3\2\2\2")
        buf.write("\u00fd\u00fb\3\2\2\2\u00fe\u0100\7<\2\2\u00ff\u0101\7")
        buf.write("=\2\2\u0100\u00ff\3\2\2\2\u0100\u0101\3\2\2\2\u0101\33")
        buf.write("\3\2\2\2\u0102\u0103\7\36\2\2\u0103\u0105\7\n\2\2\u0104")
        buf.write("\u0106\5(\25\2\u0105\u0104\3\2\2\2\u0105\u0106\3\2\2\2")
        buf.write("\u0106\u0107\3\2\2\2\u0107\u0109\7\13\2\2\u0108\u010a")
        buf.write("\5.\30\2\u0109\u0108\3\2\2\2\u0109\u010a\3\2\2\2\u010a")
        buf.write("\u010c\3\2\2\2\u010b\u010d\7=\2\2\u010c\u010b\3\2\2\2")
        buf.write("\u010c\u010d\3\2\2\2\u010d\35\3\2\2\2\u010e\u010f\7\36")
        buf.write("\2\2\u010f\37\3\2\2\2\u0110\u0111\7\36\2\2\u0111!\3\2")
        buf.write("\2\2\u0112\u0113\7\36\2\2\u0113#\3\2\2\2\u0114\u0115\7")
        buf.write("\f\2\2\u0115\u0116\5\36\20\2\u0116\u0118\7\n\2\2\u0117")
        buf.write("\u0119\5(\25\2\u0118\u0117\3\2\2\2\u0118\u0119\3\2\2\2")
        buf.write("\u0119\u011a\3\2\2\2\u011a\u011c\7\13\2\2\u011b\u011d")
        buf.write("\5.\30\2\u011c\u011b\3\2\2\2\u011c\u011d\3\2\2\2\u011d")
        buf.write("\u011e\3\2\2\2\u011e\u011f\5B\"\2\u011f%\3\2\2\2\u0120")
        buf.write("\u0121\7\f\2\2\u0121\u0122\7\n\2\2\u0122\u0123\5 \21\2")
        buf.write("\u0123\u0124\5\"\22\2\u0124\u0125\7\13\2\2\u0125\u0126")
        buf.write("\5\36\20\2\u0126\u0128\7\n\2\2\u0127\u0129\5(\25\2\u0128")
        buf.write("\u0127\3\2\2\2\u0128\u0129\3\2\2\2\u0129\u012a\3\2\2\2")
        buf.write("\u012a\u012c\7\13\2\2\u012b\u012d\5.\30\2\u012c\u012b")
        buf.write("\3\2\2\2\u012c\u012d\3\2\2\2\u012d\u012e\3\2\2\2\u012e")
        buf.write("\u012f\5B\"\2\u012f\'\3\2\2\2\u0130\u0135\5*\26\2\u0131")
        buf.write("\u0132\7\6\2\2\u0132\u0134\5*\26\2\u0133\u0131\3\2\2\2")
        buf.write("\u0134\u0137\3\2\2\2\u0135\u0133\3\2\2\2\u0135\u0136\3")
        buf.write("\2\2\2\u0136)\3\2\2\2\u0137\u0135\3\2\2\2\u0138\u0139")
        buf.write("\5,\27\2\u0139\u013a\5.\30\2\u013a+\3\2\2\2\u013b\u0140")
        buf.write("\7\36\2\2\u013c\u013d\7\6\2\2\u013d\u013f\7\36\2\2\u013e")
        buf.write("\u013c\3\2\2\2\u013f\u0142\3\2\2\2\u0140\u013e\3\2\2\2")
        buf.write("\u0140\u0141\3\2\2\2\u0141-\3\2\2\2\u0142\u0140\3\2\2")
        buf.write("\2\u0143\u014b\5\60\31\2\u0144\u014b\5\62\32\2\u0145\u014b")
        buf.write("\5\64\33\2\u0146\u014b\5\66\34\2\u0147\u014b\58\35\2\u0148")
        buf.write("\u014b\5<\37\2\u0149\u014b\7\36\2\2\u014a\u0143\3\2\2")
        buf.write("\2\u014a\u0144\3\2\2\2\u014a\u0145\3\2\2\2\u014a\u0146")
        buf.write("\3\2\2\2\u014a\u0147\3\2\2\2\u014a\u0148\3\2\2\2\u014a")
        buf.write("\u0149\3\2\2\2\u014b/\3\2\2\2\u014c\u014d\7\r\2\2\u014d")
        buf.write("\61\3\2\2\2\u014e\u014f\7\16\2\2\u014f\63\3\2\2\2\u0150")
        buf.write("\u0151\7\33\2\2\u0151\65\3\2\2\2\u0152\u0153\7\17\2\2")
        buf.write("\u0153\67\3\2\2\2\u0154\u0155\7\20\2\2\u01559\3\2\2\2")
        buf.write("\u0156\u0157\t\2\2\2\u0157;\3\2\2\2\u0158\u0159\7\21\2")
        buf.write("\2\u0159\u015a\5:\36\2\u015a\u015b\7\22\2\2\u015b\u015d")
        buf.write("\3\2\2\2\u015c\u0158\3\2\2\2\u015d\u015e\3\2\2\2\u015e")
        buf.write("\u015c\3\2\2\2\u015e\u015f\3\2\2\2\u015f\u0160\3\2\2\2")
        buf.write("\u0160\u0161\5.\30\2\u0161=\3\2\2\2\u0162\u0163\7\21\2")
        buf.write("\2\u0163\u0164\5:\36\2\u0164\u0165\7\22\2\2\u0165\u0167")
        buf.write("\3\2\2\2\u0166\u0162\3\2\2\2\u0167\u0168\3\2\2\2\u0168")
        buf.write("\u0166\3\2\2\2\u0168\u0169\3\2\2\2\u0169\u016a\3\2\2\2")
        buf.write("\u016a\u016b\5.\30\2\u016b\u016c\5@!\2\u016c?\3\2\2\2")
        buf.write("\u016d\u017f\7;\2\2\u016e\u016f\5@!\2\u016f\u0170\7\6")
        buf.write("\2\2\u0170\u0172\3\2\2\2\u0171\u016e\3\2\2\2\u0172\u0175")
        buf.write("\3\2\2\2\u0173\u0171\3\2\2\2\u0173\u0174\3\2\2\2\u0174")
        buf.write("\u0176\3\2\2\2\u0175\u0173\3\2\2\2\u0176\u0180\5@!\2\u0177")
        buf.write("\u017c\5r:\2\u0178\u0179\7\6\2\2\u0179\u017b\5r:\2\u017a")
        buf.write("\u0178\3\2\2\2\u017b\u017e\3\2\2\2\u017c\u017a\3\2\2\2")
        buf.write("\u017c\u017d\3\2\2\2\u017d\u0180\3\2\2\2\u017e\u017c\3")
        buf.write("\2\2\2\u017f\u0173\3\2\2\2\u017f\u0177\3\2\2\2\u0180\u0181")
        buf.write("\3\2\2\2\u0181\u0182\7<\2\2\u0182A\3\2\2\2\u0183\u0187")
        buf.write("\7;\2\2\u0184\u0186\5D#\2\u0185\u0184\3\2\2\2\u0186\u0189")
        buf.write("\3\2\2\2\u0187\u0185\3\2\2\2\u0187\u0188\3\2\2\2\u0188")
        buf.write("\u018a\3\2\2\2\u0189\u0187\3\2\2\2\u018a\u018c\7<\2\2")
        buf.write("\u018b\u018d\7=\2\2\u018c\u018b\3\2\2\2\u018c\u018d\3")
        buf.write("\2\2\2\u018dC\3\2\2\2\u018e\u0199\5B\"\2\u018f\u0199\5")
        buf.write("\4\3\2\u0190\u0199\5F$\2\u0191\u0199\5J&\2\u0192\u0199")
        buf.write("\5N(\2\u0193\u0199\5X-\2\u0194\u0199\5Z.\2\u0195\u0199")
        buf.write("\5\\/\2\u0196\u0199\5l\67\2\u0197\u0199\5d\63\2\u0198")
        buf.write("\u018e\3\2\2\2\u0198\u018f\3\2\2\2\u0198\u0190\3\2\2\2")
        buf.write("\u0198\u0191\3\2\2\2\u0198\u0192\3\2\2\2\u0198\u0193\3")
        buf.write("\2\2\2\u0198\u0194\3\2\2\2\u0198\u0195\3\2\2\2\u0198\u0196")
        buf.write("\3\2\2\2\u0198\u0197\3\2\2\2\u0199E\3\2\2\2\u019a\u019b")
        buf.write("\5H%\2\u019b\u019c\t\3\2\2\u019c\u019e\5r:\2\u019d\u019f")
        buf.write("\7=\2\2\u019e\u019d\3\2\2\2\u019e\u019f\3\2\2\2\u019f")
        buf.write("G\3\2\2\2\u01a0\u01a4\7\36\2\2\u01a1\u01a4\5`\61\2\u01a2")
        buf.write("\u01a4\5f\64\2\u01a3\u01a0\3\2\2\2\u01a3\u01a1\3\2\2\2")
        buf.write("\u01a3\u01a2\3\2\2\2\u01a4I\3\2\2\2\u01a5\u01a6\7\23\2")
        buf.write("\2\u01a6\u01a7\7\n\2\2\u01a7\u01a8\5r:\2\u01a8\u01a9\7")
        buf.write("\13\2\2\u01a9\u01ac\5L\'\2\u01aa\u01ab\7\24\2\2\u01ab")
        buf.write("\u01ad\5D#\2\u01ac\u01aa\3\2\2\2\u01ac\u01ad\3\2\2\2\u01ad")
        buf.write("K\3\2\2\2\u01ae\u01af\5D#\2\u01afM\3\2\2\2\u01b0\u01b4")
        buf.write("\7\25\2\2\u01b1\u01b5\5P)\2\u01b2\u01b5\5R*\2\u01b3\u01b5")
        buf.write("\5V,\2\u01b4\u01b1\3\2\2\2\u01b4\u01b2\3\2\2\2\u01b4\u01b3")
        buf.write("\3\2\2\2\u01b5\u01b7\3\2\2\2\u01b6\u01b8\7=\2\2\u01b7")
        buf.write("\u01b6\3\2\2\2\u01b7\u01b8\3\2\2\2\u01b8O\3\2\2\2\u01b9")
        buf.write("\u01ba\5r:\2\u01ba\u01bb\5B\"\2\u01bbQ\3\2\2\2\u01bc\u01bd")
        buf.write("\5T+\2\u01bd\u01be\7=\2\2\u01be\u01bf\5r:\2\u01bf\u01c0")
        buf.write("\7=\2\2\u01c0\u01c1\5F$\2\u01c1\u01c2\5B\"\2\u01c2S\3")
        buf.write("\2\2\2\u01c3\u01c6\5F$\2\u01c4\u01c6\5\6\4\2\u01c5\u01c3")
        buf.write("\3\2\2\2\u01c5\u01c4\3\2\2\2\u01c6U\3\2\2\2\u01c7\u01c8")
        buf.write("\7\36\2\2\u01c8\u01c9\7\6\2\2\u01c9\u01ca\7\36\2\2\u01ca")
        buf.write("\u01cb\7-\2\2\u01cb\u01cc\7\26\2\2\u01cc\u01cd\5r:\2\u01cd")
        buf.write("\u01ce\5B\"\2\u01ceW\3\2\2\2\u01cf\u01d1\7\30\2\2\u01d0")
        buf.write("\u01d2\7=\2\2\u01d1\u01d0\3\2\2\2\u01d1\u01d2\3\2\2\2")
        buf.write("\u01d2Y\3\2\2\2\u01d3\u01d5\7\31\2\2\u01d4\u01d6\7=\2")
        buf.write("\2\u01d5\u01d4\3\2\2\2\u01d5\u01d6\3\2\2\2\u01d6[\3\2")
        buf.write("\2\2\u01d7\u01d9\7\27\2\2\u01d8\u01da\5r:\2\u01d9\u01d8")
        buf.write("\3\2\2\2\u01d9\u01da\3\2\2\2\u01da\u01dc\3\2\2\2\u01db")
        buf.write("\u01dd\7=\2\2\u01dc\u01db\3\2\2\2\u01dc\u01dd\3\2\2\2")
        buf.write("\u01dd]\3\2\2\2\u01de\u01e1\7\21\2\2\u01df\u01e2\7\66")
        buf.write("\2\2\u01e0\u01e2\5r:\2\u01e1\u01df\3\2\2\2\u01e1\u01e0")
        buf.write("\3\2\2\2\u01e2\u01e3\3\2\2\2\u01e3\u01e5\7\22\2\2\u01e4")
        buf.write("\u01de\3\2\2\2\u01e5\u01e6\3\2\2\2\u01e6\u01e4\3\2\2\2")
        buf.write("\u01e6\u01e7\3\2\2\2\u01e7_\3\2\2\2\u01e8\u01e9\5b\62")
        buf.write("\2\u01e9\u01ea\5^\60\2\u01eaa\3\2\2\2\u01eb\u01ec\7\n")
        buf.write("\2\2\u01ec\u01ed\5r:\2\u01ed\u01ee\7\13\2\2\u01ee\u01fa")
        buf.write("\3\2\2\2\u01ef\u01fa\7\36\2\2\u01f0\u01fa\5d\63\2\u01f1")
        buf.write("\u01f2\7\n\2\2\u01f2\u01f3\5f\64\2\u01f3\u01f4\7\13\2")
        buf.write("\2\u01f4\u01fa\3\2\2\2\u01f5\u01f6\7\n\2\2\u01f6\u01f7")
        buf.write("\5l\67\2\u01f7\u01f8\7\13\2\2\u01f8\u01fa\3\2\2\2\u01f9")
        buf.write("\u01eb\3\2\2\2\u01f9\u01ef\3\2\2\2\u01f9\u01f0\3\2\2\2")
        buf.write("\u01f9\u01f1\3\2\2\2\u01f9\u01f5\3\2\2\2\u01fac\3\2\2")
        buf.write("\2\u01fb\u01fc\7\36\2\2\u01fc\u01ff\5\u0084C\2\u01fd\u0200")
        buf.write("\5\u0088E\2\u01fe\u0200\3\2\2\2\u01ff\u01fd\3\2\2\2\u01ff")
        buf.write("\u01fe\3\2\2\2\u0200\u0201\3\2\2\2\u0201\u0203\5\u0086")
        buf.write("D\2\u0202\u0204\7=\2\2\u0203\u0202\3\2\2\2\u0203\u0204")
        buf.write("\3\2\2\2\u0204e\3\2\2\2\u0205\u0206\5h\65\2\u0206\u0209")
        buf.write("\7\64\2\2\u0207\u020a\7\36\2\2\u0208\u020a\5`\61\2\u0209")
        buf.write("\u0207\3\2\2\2\u0209\u0208\3\2\2\2\u020a\u020c\3\2\2\2")
        buf.write("\u020b\u020d\7=\2\2\u020c\u020b\3\2\2\2\u020c\u020d\3")
        buf.write("\2\2\2\u020dg\3\2\2\2\u020e\u020f\7\n\2\2\u020f\u0210")
        buf.write("\5r:\2\u0210\u0211\7\13\2\2\u0211\u0217\3\2\2\2\u0212")
        buf.write("\u0217\5d\63\2\u0213\u0217\5`\61\2\u0214\u0217\7\36\2")
        buf.write("\2\u0215\u0217\5l\67\2\u0216\u020e\3\2\2\2\u0216\u0212")
        buf.write("\3\2\2\2\u0216\u0213\3\2\2\2\u0216\u0214\3\2\2\2\u0216")
        buf.write("\u0215\3\2\2\2\u0217i\3\2\2\2\u0218\u021a\7 \2\2\u0219")
        buf.write("\u0218\3\2\2\2\u0219\u021a\3\2\2\2\u021a\u021b\3\2\2\2")
        buf.write("\u021b\u0225\7\66\2\2\u021c\u021e\7 \2\2\u021d\u021c\3")
        buf.write("\2\2\2\u021d\u021e\3\2\2\2\u021e\u021f\3\2\2\2\u021f\u0225")
        buf.write("\7\67\2\2\u0220\u0225\7\34\2\2\u0221\u0225\78\2\2\u0222")
        buf.write("\u0225\7\32\2\2\u0223\u0225\7\36\2\2\u0224\u0219\3\2\2")
        buf.write("\2\u0224\u021d\3\2\2\2\u0224\u0220\3\2\2\2\u0224\u0221")
        buf.write("\3\2\2\2\u0224\u0222\3\2\2\2\u0224\u0223\3\2\2\2\u0225")
        buf.write("k\3\2\2\2\u0226\u0227\5\u0080A\2\u0227\u0228\7\64\2\2")
        buf.write("\u0228\u0229\7\36\2\2\u0229\u022c\5\u0084C\2\u022a\u022d")
        buf.write("\5\u0088E\2\u022b\u022d\3\2\2\2\u022c\u022a\3\2\2\2\u022c")
        buf.write("\u022b\3\2\2\2\u022d\u022e\3\2\2\2\u022e\u0230\5\u0086")
        buf.write("D\2\u022f\u0231\7=\2\2\u0230\u022f\3\2\2\2\u0230\u0231")
        buf.write("\3\2\2\2\u0231m\3\2\2\2\u0232\u0233\7\n\2\2\u0233\u0234")
        buf.write("\5r:\2\u0234\u0235\7\13\2\2\u0235\u023a\3\2\2\2\u0236")
        buf.write("\u023a\5d\63\2\u0237\u023a\5`\61\2\u0238\u023a\7\36\2")
        buf.write("\2\u0239\u0232\3\2\2\2\u0239\u0236\3\2\2\2\u0239\u0237")
        buf.write("\3\2\2\2\u0239\u0238\3\2\2\2\u023ao\3\2\2\2\u023b\u023c")
        buf.write("\t\4\2\2\u023cq\3\2\2\2\u023d\u023e\5t;\2\u023es\3\2\2")
        buf.write("\2\u023f\u0240\b;\1\2\u0240\u0241\5v<\2\u0241\u0247\3")
        buf.write("\2\2\2\u0242\u0243\f\4\2\2\u0243\u0244\7+\2\2\u0244\u0246")
        buf.write("\5v<\2\u0245\u0242\3\2\2\2\u0246\u0249\3\2\2\2\u0247\u0245")
        buf.write("\3\2\2\2\u0247\u0248\3\2\2\2\u0248u\3\2\2\2\u0249\u0247")
        buf.write("\3\2\2\2\u024a\u024b\b<\1\2\u024b\u024c\5x=\2\u024c\u0252")
        buf.write("\3\2\2\2\u024d\u024e\f\4\2\2\u024e\u024f\7*\2\2\u024f")
        buf.write("\u0251\5x=\2\u0250\u024d\3\2\2\2\u0251\u0254\3\2\2\2\u0252")
        buf.write("\u0250\3\2\2\2\u0252\u0253\3\2\2\2\u0253w\3\2\2\2\u0254")
        buf.write("\u0252\3\2\2\2\u0255\u0256\b=\1\2\u0256\u0257\5z>\2\u0257")
        buf.write("\u025e\3\2\2\2\u0258\u0259\f\4\2\2\u0259\u025a\5p9\2\u025a")
        buf.write("\u025b\5z>\2\u025b\u025d\3\2\2\2\u025c\u0258\3\2\2\2\u025d")
        buf.write("\u0260\3\2\2\2\u025e\u025c\3\2\2\2\u025e\u025f\3\2\2\2")
        buf.write("\u025fy\3\2\2\2\u0260\u025e\3\2\2\2\u0261\u0262\b>\1\2")
        buf.write("\u0262\u0263\5|?\2\u0263\u0269\3\2\2\2\u0264\u0265\f\4")
        buf.write("\2\2\u0265\u0266\t\5\2\2\u0266\u0268\5|?\2\u0267\u0264")
        buf.write("\3\2\2\2\u0268\u026b\3\2\2\2\u0269\u0267\3\2\2\2\u0269")
        buf.write("\u026a\3\2\2\2\u026a{\3\2\2\2\u026b\u0269\3\2\2\2\u026c")
        buf.write("\u026d\b?\1\2\u026d\u026e\5~@\2\u026e\u0274\3\2\2\2\u026f")
        buf.write("\u0270\f\4\2\2\u0270\u0271\t\6\2\2\u0271\u0273\5~@\2\u0272")
        buf.write("\u026f\3\2\2\2\u0273\u0276\3\2\2\2\u0274\u0272\3\2\2\2")
        buf.write("\u0274\u0275\3\2\2\2\u0275}\3\2\2\2\u0276\u0274\3\2\2")
        buf.write("\2\u0277\u0278\t\7\2\2\u0278\u027b\5~@\2\u0279\u027b\5")
        buf.write("\u0080A\2\u027a\u0277\3\2\2\2\u027a\u0279\3\2\2\2\u027b")
        buf.write("\177\3\2\2\2\u027c\u027d\bA\1\2\u027d\u027e\5\u0082B\2")
        buf.write("\u027e\u0293\3\2\2\2\u027f\u0280\f\6\2\2\u0280\u0281\7")
        buf.write("\21\2\2\u0281\u0282\5r:\2\u0282\u0283\7\22\2\2\u0283\u0292")
        buf.write("\3\2\2\2\u0284\u0285\f\5\2\2\u0285\u0286\7\64\2\2\u0286")
        buf.write("\u0292\7\36\2\2\u0287\u0288\f\4\2\2\u0288\u0289\7\64\2")
        buf.write("\2\u0289\u028a\7\36\2\2\u028a\u028d\5\u0084C\2\u028b\u028e")
        buf.write("\5\u0088E\2\u028c\u028e\3\2\2\2\u028d\u028b\3\2\2\2\u028d")
        buf.write("\u028c\3\2\2\2\u028e\u028f\3\2\2\2\u028f\u0290\5\u0086")
        buf.write("D\2\u0290\u0292\3\2\2\2\u0291\u027f\3\2\2\2\u0291\u0284")
        buf.write("\3\2\2\2\u0291\u0287\3\2\2\2\u0292\u0295\3\2\2\2\u0293")
        buf.write("\u0291\3\2\2\2\u0293\u0294\3\2\2\2\u0294\u0081\3\2\2\2")
        buf.write("\u0295\u0293\3\2\2\2\u0296\u02a7\5j\66\2\u0297\u02a7\5")
        buf.write("\22\n\2\u0298\u02a7\5> \2\u0299\u02a7\7\36\2\2\u029a\u029b")
        buf.write("\5\u0084C\2\u029b\u029c\5r:\2\u029c\u029d\5\u0086D\2\u029d")
        buf.write("\u02a7\3\2\2\2\u029e\u029f\7\36\2\2\u029f\u02a2\5\u0084")
        buf.write("C\2\u02a0\u02a3\5\u0088E\2\u02a1\u02a3\3\2\2\2\u02a2\u02a0")
        buf.write("\3\2\2\2\u02a2\u02a1\3\2\2\2\u02a3\u02a4\3\2\2\2\u02a4")
        buf.write("\u02a5\5\u0086D\2\u02a5\u02a7\3\2\2\2\u02a6\u0296\3\2")
        buf.write("\2\2\u02a6\u0297\3\2\2\2\u02a6\u0298\3\2\2\2\u02a6\u0299")
        buf.write("\3\2\2\2\u02a6\u029a\3\2\2\2\u02a6\u029e\3\2\2\2\u02a7")
        buf.write("\u0083\3\2\2\2\u02a8\u02a9\7\n\2\2\u02a9\u0085\3\2\2\2")
        buf.write("\u02aa\u02ab\7\13\2\2\u02ab\u0087\3\2\2\2\u02ac\u02b1")
        buf.write("\5r:\2\u02ad\u02ae\7\6\2\2\u02ae\u02b0\5r:\2\u02af\u02ad")
        buf.write("\3\2\2\2\u02b0\u02b3\3\2\2\2\u02b1\u02af\3\2\2\2\u02b1")
        buf.write("\u02b2\3\2\2\2\u02b2\u0089\3\2\2\2\u02b3\u02b1\3\2\2\2")
        buf.write("J\u008d\u0097\u009b\u009e\u00a5\u00af\u00b4\u00c0\u00cc")
        buf.write("\u00d1\u00d5\u00de\u00e4\u00e9\u00ee\u00f2\u00fb\u0100")
        buf.write("\u0105\u0109\u010c\u0118\u011c\u0128\u012c\u0135\u0140")
        buf.write("\u014a\u015e\u0168\u0173\u017c\u017f\u0187\u018c\u0198")
        buf.write("\u019e\u01a3\u01ac\u01b4\u01b7\u01c5\u01d1\u01d5\u01d9")
        buf.write("\u01dc\u01e1\u01e6\u01f9\u01ff\u0203\u0209\u020c\u0216")
        buf.write("\u0219\u021d\u0224\u022c\u0230\u0239\u0247\u0252\u025e")
        buf.write("\u0269\u0274\u027a\u028d\u0291\u0293\u02a2\u02a6\u02b1")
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
                      "<INVALID>", "RETURN", "BREAK", "CONTINUE", "NILIT", 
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
    RULE_arrayLiteral = 30
    RULE_multidimarray = 31
    RULE_block = 32
    RULE_stmt = 33
    RULE_assignStmt = 34
    RULE_lval = 35
    RULE_ifStmt = 36
    RULE_then = 37
    RULE_forStmt = 38
    RULE_forBasic = 39
    RULE_forStep = 40
    RULE_forStepInitialization = 41
    RULE_forEach = 42
    RULE_breakStmt = 43
    RULE_continueStmt = 44
    RULE_returnStmt = 45
    RULE_arrayAccess = 46
    RULE_arrayCell = 47
    RULE_arrayCellArr = 48
    RULE_funcCall = 49
    RULE_fieldAccess = 50
    RULE_fieldAccessRecv = 51
    RULE_literal = 52
    RULE_methCall = 53
    RULE_methCallRecv = 54
    RULE_compare_op = 55
    RULE_expr = 56
    RULE_exprOr = 57
    RULE_exprAnd = 58
    RULE_exprCmp = 59
    RULE_exprAdd = 60
    RULE_exprMul = 61
    RULE_exprUnary = 62
    RULE_exprPostfix = 63
    RULE_exprPostfixTail = 64
    RULE_left_paren = 65
    RULE_right_paren = 66
    RULE_arglist = 67

    ruleNames =  [ "program", "decl", "vardecl", "vardecl_nor", "vardecl_init", 
                   "constdecl", "funcVar", "arrayVar", "structLiteral", 
                   "structType", "element", "method", "interfaceType", "prototype", 
                   "funcname", "reciver", "recType", "funcdecl", "methoddecl", 
                   "paramlist", "paramdecl", "ids", "datatype", "intType", 
                   "floatType", "boolType", "stringType", "voidType", "dimenstype", 
                   "arrayType", "arrayLiteral", "multidimarray", "block", 
                   "stmt", "assignStmt", "lval", "ifStmt", "then", "forStmt", 
                   "forBasic", "forStep", "forStepInitialization", "forEach", 
                   "breakStmt", "continueStmt", "returnStmt", "arrayAccess", 
                   "arrayCell", "arrayCellArr", "funcCall", "fieldAccess", 
                   "fieldAccessRecv", "literal", "methCall", "methCallRecv", 
                   "compare_op", "expr", "exprOr", "exprAnd", "exprCmp", 
                   "exprAdd", "exprMul", "exprUnary", "exprPostfix", "exprPostfixTail", 
                   "left_paren", "right_paren", "arglist" ]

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
    NILIT=24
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
            self.state = 137 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 136
                self.decl()
                self.state = 139 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__0) | (1 << MiniGoParser.T__1) | (1 << MiniGoParser.T__4) | (1 << MiniGoParser.T__9))) != 0)):
                    break

            self.state = 141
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
            self.state = 149
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,1,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 143
                self.vardecl()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 144
                self.constdecl()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 145
                self.structType()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 146
                self.interfaceType()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 147
                self.funcdecl()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 148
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
            self.state = 153
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,2,self._ctx)
            if la_ == 1:
                self.state = 151
                self.vardecl_nor()
                pass

            elif la_ == 2:
                self.state = 152
                self.vardecl_init()
                pass


            self.state = 156
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,3,self._ctx)
            if la_ == 1:
                self.state = 155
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
            self.state = 158
            self.match(MiniGoParser.T__0)
            self.state = 159
            self.match(MiniGoParser.ID)
            self.state = 160
            self.datatype()
            self.state = 163
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.INIT_OP:
                self.state = 161
                self.match(MiniGoParser.INIT_OP)
                self.state = 162
                self.expr()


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
            self.state = 165
            self.match(MiniGoParser.T__0)
            self.state = 166
            self.match(MiniGoParser.ID)
            self.state = 167
            self.match(MiniGoParser.INIT_OP)
            self.state = 168
            self.expr()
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
            self.state = 170
            self.match(MiniGoParser.T__1)
            self.state = 171
            self.match(MiniGoParser.ID)
            self.state = 173
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__10) | (1 << MiniGoParser.T__11) | (1 << MiniGoParser.T__12) | (1 << MiniGoParser.T__13) | (1 << MiniGoParser.T__14) | (1 << MiniGoParser.BOOLEAN) | (1 << MiniGoParser.ID))) != 0):
                self.state = 172
                self.datatype()


            self.state = 175
            self.match(MiniGoParser.INIT_OP)
            self.state = 176
            self.expr()
            self.state = 178
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 177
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
            self.state = 180
            self.match(MiniGoParser.ID)
            self.state = 181
            self.match(MiniGoParser.T__2)
            self.state = 182
            self.expr()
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
            self.state = 184
            self.match(MiniGoParser.LBRACE)
            self.state = 185
            self.expr()
            self.state = 190
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==MiniGoParser.T__3:
                self.state = 186
                self.match(MiniGoParser.T__3)
                self.state = 187
                self.expr()
                self.state = 192
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 193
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

        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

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
            self.state = 195
            self.match(MiniGoParser.ID)
            self.state = 196
            self.match(MiniGoParser.LBRACE)
            self.state = 207
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [MiniGoParser.ID]:
                self.state = 202
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,8,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 197
                        self.funcVar()
                        self.state = 198
                        self.match(MiniGoParser.T__3) 
                    self.state = 204
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,8,self._ctx)

                self.state = 205
                self.funcVar()
                pass
            elif token in [MiniGoParser.RBRACE]:
                pass
            else:
                raise NoViableAltException(self)

            self.state = 209
            self.match(MiniGoParser.RBRACE)
            self.state = 211
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,10,self._ctx)
            if la_ == 1:
                self.state = 210
                self.match(MiniGoParser.SEMI)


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
            self.state = 213
            self.match(MiniGoParser.T__4)
            self.state = 214
            self.match(MiniGoParser.ID)
            self.state = 215
            self.match(MiniGoParser.T__5)
            self.state = 216
            self.match(MiniGoParser.LBRACE)
            self.state = 220
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==MiniGoParser.ID:
                self.state = 217
                self.element()
                self.state = 222
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 226
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==MiniGoParser.T__9:
                self.state = 223
                self.method()
                self.state = 228
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 229
            self.match(MiniGoParser.RBRACE)
            self.state = 231
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 230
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
            self.state = 233
            self.match(MiniGoParser.ID)
            self.state = 234
            self.datatype()
            self.state = 236
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 235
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
            self.state = 238
            self.methoddecl()
            self.state = 240
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 239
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
            self.state = 242
            self.match(MiniGoParser.T__4)
            self.state = 243
            self.match(MiniGoParser.ID)
            self.state = 244
            self.match(MiniGoParser.T__6)
            self.state = 245
            self.match(MiniGoParser.LBRACE)
            self.state = 249
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==MiniGoParser.ID:
                self.state = 246
                self.prototype()
                self.state = 251
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 252
            self.match(MiniGoParser.RBRACE)
            self.state = 254
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 253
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
            self.state = 256
            self.match(MiniGoParser.ID)
            self.state = 257
            self.match(MiniGoParser.T__7)
            self.state = 259
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.ID:
                self.state = 258
                self.paramlist()


            self.state = 261
            self.match(MiniGoParser.T__8)
            self.state = 263
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,19,self._ctx)
            if la_ == 1:
                self.state = 262
                self.datatype()


            self.state = 266
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 265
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
            self.state = 268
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
            self.state = 270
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
            self.state = 272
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
            self.state = 274
            self.match(MiniGoParser.T__9)
            self.state = 275
            self.funcname()
            self.state = 276
            self.match(MiniGoParser.T__7)
            self.state = 278
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.ID:
                self.state = 277
                self.paramlist()


            self.state = 280
            self.match(MiniGoParser.T__8)
            self.state = 282
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__10) | (1 << MiniGoParser.T__11) | (1 << MiniGoParser.T__12) | (1 << MiniGoParser.T__13) | (1 << MiniGoParser.T__14) | (1 << MiniGoParser.BOOLEAN) | (1 << MiniGoParser.ID))) != 0):
                self.state = 281
                self.datatype()


            self.state = 284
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
            self.state = 286
            self.match(MiniGoParser.T__9)
            self.state = 287
            self.match(MiniGoParser.T__7)
            self.state = 288
            self.reciver()
            self.state = 289
            self.recType()
            self.state = 290
            self.match(MiniGoParser.T__8)
            self.state = 291
            self.funcname()
            self.state = 292
            self.match(MiniGoParser.T__7)
            self.state = 294
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.ID:
                self.state = 293
                self.paramlist()


            self.state = 296
            self.match(MiniGoParser.T__8)
            self.state = 298
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__10) | (1 << MiniGoParser.T__11) | (1 << MiniGoParser.T__12) | (1 << MiniGoParser.T__13) | (1 << MiniGoParser.T__14) | (1 << MiniGoParser.BOOLEAN) | (1 << MiniGoParser.ID))) != 0):
                self.state = 297
                self.datatype()


            self.state = 300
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
            self.state = 302
            self.paramdecl()
            self.state = 307
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==MiniGoParser.T__3:
                self.state = 303
                self.match(MiniGoParser.T__3)
                self.state = 304
                self.paramdecl()
                self.state = 309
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
            self.state = 310
            self.ids()
            self.state = 311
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
            self.state = 313
            self.match(MiniGoParser.ID)
            self.state = 318
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==MiniGoParser.T__3:
                self.state = 314
                self.match(MiniGoParser.T__3)
                self.state = 315
                self.match(MiniGoParser.ID)
                self.state = 320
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
            self.state = 328
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [MiniGoParser.T__10]:
                self.enterOuterAlt(localctx, 1)
                self.state = 321
                self.intType()
                pass
            elif token in [MiniGoParser.T__11]:
                self.enterOuterAlt(localctx, 2)
                self.state = 322
                self.floatType()
                pass
            elif token in [MiniGoParser.BOOLEAN]:
                self.enterOuterAlt(localctx, 3)
                self.state = 323
                self.boolType()
                pass
            elif token in [MiniGoParser.T__12]:
                self.enterOuterAlt(localctx, 4)
                self.state = 324
                self.stringType()
                pass
            elif token in [MiniGoParser.T__13]:
                self.enterOuterAlt(localctx, 5)
                self.state = 325
                self.voidType()
                pass
            elif token in [MiniGoParser.T__14]:
                self.enterOuterAlt(localctx, 6)
                self.state = 326
                self.arrayType()
                pass
            elif token in [MiniGoParser.ID]:
                self.enterOuterAlt(localctx, 7)
                self.state = 327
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
            self.state = 330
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
            self.state = 332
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
            self.state = 334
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
            self.state = 336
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
            self.state = 338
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
            self.state = 340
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
            self.state = 346 
            self._errHandler.sync(self)
            _alt = 1
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt == 1:
                    self.state = 342
                    self.match(MiniGoParser.T__14)
                    self.state = 343
                    self.dimenstype()
                    self.state = 344
                    self.match(MiniGoParser.T__15)

                else:
                    raise NoViableAltException(self)
                self.state = 348 
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,28,self._ctx)

            self.state = 350
            self.datatype()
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
        self.enterRule(localctx, 60, self.RULE_arrayLiteral)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 356 
            self._errHandler.sync(self)
            _alt = 1
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt == 1:
                    self.state = 352
                    self.match(MiniGoParser.T__14)
                    self.state = 353
                    self.dimenstype()
                    self.state = 354
                    self.match(MiniGoParser.T__15)

                else:
                    raise NoViableAltException(self)
                self.state = 358 
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,29,self._ctx)

            self.state = 360
            self.datatype()
            self.state = 361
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
        self.enterRule(localctx, 62, self.RULE_multidimarray)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 363
            self.match(MiniGoParser.LBRACE)
            self.state = 381
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [MiniGoParser.LBRACE]:
                self.state = 369
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,30,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 364
                        self.multidimarray()
                        self.state = 365
                        self.match(MiniGoParser.T__3) 
                    self.state = 371
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,30,self._ctx)

                self.state = 372
                self.multidimarray()
                pass
            elif token in [MiniGoParser.T__7, MiniGoParser.T__14, MiniGoParser.NILIT, MiniGoParser.BOOLLIT, MiniGoParser.ID, MiniGoParser.SUB_OP, MiniGoParser.NOT_OP, MiniGoParser.INTLIT, MiniGoParser.FLOATLIT, MiniGoParser.STRINGLIT]:
                self.state = 373
                self.expr()
                self.state = 378
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==MiniGoParser.T__3:
                    self.state = 374
                    self.match(MiniGoParser.T__3)
                    self.state = 375
                    self.expr()
                    self.state = 380
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass
            else:
                raise NoViableAltException(self)

            self.state = 383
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
        self.enterRule(localctx, 64, self.RULE_block)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 385
            self.match(MiniGoParser.LBRACE)
            self.state = 389
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__0) | (1 << MiniGoParser.T__1) | (1 << MiniGoParser.T__4) | (1 << MiniGoParser.T__7) | (1 << MiniGoParser.T__9) | (1 << MiniGoParser.T__14) | (1 << MiniGoParser.T__16) | (1 << MiniGoParser.T__18) | (1 << MiniGoParser.RETURN) | (1 << MiniGoParser.BREAK) | (1 << MiniGoParser.CONTINUE) | (1 << MiniGoParser.NILIT) | (1 << MiniGoParser.BOOLLIT) | (1 << MiniGoParser.ID) | (1 << MiniGoParser.SUB_OP) | (1 << MiniGoParser.INTLIT) | (1 << MiniGoParser.FLOATLIT) | (1 << MiniGoParser.STRINGLIT) | (1 << MiniGoParser.LBRACE))) != 0):
                self.state = 386
                self.stmt()
                self.state = 391
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 392
            self.match(MiniGoParser.RBRACE)
            self.state = 394
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,34,self._ctx)
            if la_ == 1:
                self.state = 393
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
        self.enterRule(localctx, 66, self.RULE_stmt)
        try:
            self.state = 406
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,35,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 396
                self.block()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 397
                self.decl()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 398
                self.assignStmt()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 399
                self.ifStmt()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 400
                self.forStmt()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 401
                self.breakStmt()
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 402
                self.continueStmt()
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 403
                self.returnStmt()
                pass

            elif la_ == 9:
                self.enterOuterAlt(localctx, 9)
                self.state = 404
                self.methCall()
                pass

            elif la_ == 10:
                self.enterOuterAlt(localctx, 10)
                self.state = 405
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
        self.enterRule(localctx, 68, self.RULE_assignStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 408
            self.lval()
            self.state = 409
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.ASS_OP) | (1 << MiniGoParser.ADD_ASS_OP) | (1 << MiniGoParser.SUB_ASS_OP) | (1 << MiniGoParser.MUL_ASS_OP) | (1 << MiniGoParser.DIV_ASS_OP) | (1 << MiniGoParser.MOD_ASS_OP))) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 410
            self.expr()
            self.state = 412
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,36,self._ctx)
            if la_ == 1:
                self.state = 411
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
        self.enterRule(localctx, 70, self.RULE_lval)
        try:
            self.state = 417
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,37,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 414
                self.match(MiniGoParser.ID)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 415
                self.arrayCell()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 416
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
        self.enterRule(localctx, 72, self.RULE_ifStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 419
            self.match(MiniGoParser.T__16)
            self.state = 420
            self.match(MiniGoParser.T__7)
            self.state = 421
            self.expr()
            self.state = 422
            self.match(MiniGoParser.T__8)
            self.state = 423
            self.then()
            self.state = 426
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,38,self._ctx)
            if la_ == 1:
                self.state = 424
                self.match(MiniGoParser.T__17)
                self.state = 425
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
        self.enterRule(localctx, 74, self.RULE_then)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 428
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
        self.enterRule(localctx, 76, self.RULE_forStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 430
            self.match(MiniGoParser.T__18)
            self.state = 434
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,39,self._ctx)
            if la_ == 1:
                self.state = 431
                self.forBasic()
                pass

            elif la_ == 2:
                self.state = 432
                self.forStep()
                pass

            elif la_ == 3:
                self.state = 433
                self.forEach()
                pass


            self.state = 437
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 436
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
        self.enterRule(localctx, 78, self.RULE_forBasic)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 439
            self.expr()
            self.state = 440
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
        self.enterRule(localctx, 80, self.RULE_forStep)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 442
            self.forStepInitialization()
            self.state = 443
            self.match(MiniGoParser.SEMI)
            self.state = 444
            self.expr()
            self.state = 445
            self.match(MiniGoParser.SEMI)
            self.state = 446
            self.assignStmt()
            self.state = 447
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
        self.enterRule(localctx, 82, self.RULE_forStepInitialization)
        try:
            self.state = 451
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [MiniGoParser.T__7, MiniGoParser.T__14, MiniGoParser.NILIT, MiniGoParser.BOOLLIT, MiniGoParser.ID, MiniGoParser.SUB_OP, MiniGoParser.INTLIT, MiniGoParser.FLOATLIT, MiniGoParser.STRINGLIT]:
                self.enterOuterAlt(localctx, 1)
                self.state = 449
                self.assignStmt()
                pass
            elif token in [MiniGoParser.T__0]:
                self.enterOuterAlt(localctx, 2)
                self.state = 450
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
        self.enterRule(localctx, 84, self.RULE_forEach)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 453
            self.match(MiniGoParser.ID)
            self.state = 454
            self.match(MiniGoParser.T__3)
            self.state = 455
            self.match(MiniGoParser.ID)
            self.state = 456
            self.match(MiniGoParser.ASS_OP)
            self.state = 457
            self.match(MiniGoParser.T__19)
            self.state = 458
            self.expr()
            self.state = 459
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
        self.enterRule(localctx, 86, self.RULE_breakStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 461
            self.match(MiniGoParser.BREAK)
            self.state = 463
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 462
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
        self.enterRule(localctx, 88, self.RULE_continueStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 465
            self.match(MiniGoParser.CONTINUE)
            self.state = 467
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 466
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
        self.enterRule(localctx, 90, self.RULE_returnStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 469
            self.match(MiniGoParser.RETURN)
            self.state = 471
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,44,self._ctx)
            if la_ == 1:
                self.state = 470
                self.expr()


            self.state = 474
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 473
                self.match(MiniGoParser.SEMI)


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

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ExprContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ExprContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_arrayAccess

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArrayAccess" ):
                return visitor.visitArrayAccess(self)
            else:
                return visitor.visitChildren(self)




    def arrayAccess(self):

        localctx = MiniGoParser.ArrayAccessContext(self, self._ctx, self.state)
        self.enterRule(localctx, 92, self.RULE_arrayAccess)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 482 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 476
                self.match(MiniGoParser.T__14)
                self.state = 479
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,46,self._ctx)
                if la_ == 1:
                    self.state = 477
                    self.match(MiniGoParser.INTLIT)
                    pass

                elif la_ == 2:
                    self.state = 478
                    self.expr()
                    pass


                self.state = 481
                self.match(MiniGoParser.T__15)
                self.state = 484 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==MiniGoParser.T__14):
                    break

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
        self.enterRule(localctx, 94, self.RULE_arrayCell)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 486
            self.arrayCellArr()
            self.state = 487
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
        self.enterRule(localctx, 96, self.RULE_arrayCellArr)
        try:
            self.state = 503
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,48,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 489
                self.match(MiniGoParser.T__7)
                self.state = 490
                self.expr()
                self.state = 491
                self.match(MiniGoParser.T__8)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 493
                self.match(MiniGoParser.ID)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 494
                self.funcCall()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 495
                self.match(MiniGoParser.T__7)
                self.state = 496
                self.fieldAccess()
                self.state = 497
                self.match(MiniGoParser.T__8)
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 499
                self.match(MiniGoParser.T__7)
                self.state = 500
                self.methCall()
                self.state = 501
                self.match(MiniGoParser.T__8)
                pass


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

        def left_paren(self):
            return self.getTypedRuleContext(MiniGoParser.Left_parenContext,0)


        def right_paren(self):
            return self.getTypedRuleContext(MiniGoParser.Right_parenContext,0)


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
            self.state = 505
            self.match(MiniGoParser.ID)
            self.state = 506
            self.left_paren()
            self.state = 509
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [MiniGoParser.T__7, MiniGoParser.T__14, MiniGoParser.NILIT, MiniGoParser.BOOLLIT, MiniGoParser.ID, MiniGoParser.SUB_OP, MiniGoParser.NOT_OP, MiniGoParser.INTLIT, MiniGoParser.FLOATLIT, MiniGoParser.STRINGLIT]:
                self.state = 507
                self.arglist()
                pass
            elif token in [MiniGoParser.T__8]:
                pass
            else:
                raise NoViableAltException(self)

            self.state = 511
            self.right_paren()
            self.state = 513
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 512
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

        def arrayCell(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayCellContext,0)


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
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 515
            self.fieldAccessRecv()
            self.state = 516
            self.match(MiniGoParser.ACCESS_OP)
            self.state = 519
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,51,self._ctx)
            if la_ == 1:
                self.state = 517
                self.match(MiniGoParser.ID)
                pass

            elif la_ == 2:
                self.state = 518
                self.arrayCell()
                pass


            self.state = 522
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 521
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
            self.state = 532
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,53,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 524
                self.match(MiniGoParser.T__7)
                self.state = 525
                self.expr()
                self.state = 526
                self.match(MiniGoParser.T__8)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 528
                self.funcCall()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 529
                self.arrayCell()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 530
                self.match(MiniGoParser.ID)
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 531
                self.methCall()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LiteralContext(ParserRuleContext):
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

        def NILIT(self):
            return self.getToken(MiniGoParser.NILIT, 0)

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_literal

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLiteral" ):
                return visitor.visitLiteral(self)
            else:
                return visitor.visitChildren(self)




    def literal(self):

        localctx = MiniGoParser.LiteralContext(self, self._ctx, self.state)
        self.enterRule(localctx, 104, self.RULE_literal)
        self._la = 0 # Token type
        try:
            self.state = 546
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,56,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 535
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==MiniGoParser.SUB_OP:
                    self.state = 534
                    self.match(MiniGoParser.SUB_OP)


                self.state = 537
                self.match(MiniGoParser.INTLIT)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 539
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==MiniGoParser.SUB_OP:
                    self.state = 538
                    self.match(MiniGoParser.SUB_OP)


                self.state = 541
                self.match(MiniGoParser.FLOATLIT)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 542
                self.match(MiniGoParser.BOOLLIT)
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 543
                self.match(MiniGoParser.STRINGLIT)
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 544
                self.match(MiniGoParser.NILIT)
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 545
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

        def exprPostfix(self):
            return self.getTypedRuleContext(MiniGoParser.ExprPostfixContext,0)


        def ACCESS_OP(self):
            return self.getToken(MiniGoParser.ACCESS_OP, 0)

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def left_paren(self):
            return self.getTypedRuleContext(MiniGoParser.Left_parenContext,0)


        def right_paren(self):
            return self.getTypedRuleContext(MiniGoParser.Right_parenContext,0)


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
            self.state = 548
            self.exprPostfix(0)
            self.state = 549
            self.match(MiniGoParser.ACCESS_OP)
            self.state = 550
            self.match(MiniGoParser.ID)
            self.state = 551
            self.left_paren()
            self.state = 554
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [MiniGoParser.T__7, MiniGoParser.T__14, MiniGoParser.NILIT, MiniGoParser.BOOLLIT, MiniGoParser.ID, MiniGoParser.SUB_OP, MiniGoParser.NOT_OP, MiniGoParser.INTLIT, MiniGoParser.FLOATLIT, MiniGoParser.STRINGLIT]:
                self.state = 552
                self.arglist()
                pass
            elif token in [MiniGoParser.T__8]:
                pass
            else:
                raise NoViableAltException(self)

            self.state = 556
            self.right_paren()
            self.state = 558
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
                self.state = 557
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
            self.state = 567
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,59,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 560
                self.match(MiniGoParser.T__7)
                self.state = 561
                self.expr()
                self.state = 562
                self.match(MiniGoParser.T__8)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 564
                self.funcCall()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 565
                self.arrayCell()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 566
                self.match(MiniGoParser.ID)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Compare_opContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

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

        def getRuleIndex(self):
            return MiniGoParser.RULE_compare_op

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCompare_op" ):
                return visitor.visitCompare_op(self)
            else:
                return visitor.visitChildren(self)




    def compare_op(self):

        localctx = MiniGoParser.Compare_opContext(self, self._ctx, self.state)
        self.enterRule(localctx, 110, self.RULE_compare_op)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 569
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.EQ_OP) | (1 << MiniGoParser.NEQ_OP) | (1 << MiniGoParser.LT_OP) | (1 << MiniGoParser.LTEQ_OP) | (1 << MiniGoParser.GT_OP) | (1 << MiniGoParser.GTEQ_OP))) != 0)):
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

        def exprOr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprOrContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_expr

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpr" ):
                return visitor.visitExpr(self)
            else:
                return visitor.visitChildren(self)




    def expr(self):

        localctx = MiniGoParser.ExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 112, self.RULE_expr)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 571
            self.exprOr(0)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprOrContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def exprAnd(self):
            return self.getTypedRuleContext(MiniGoParser.ExprAndContext,0)


        def exprOr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprOrContext,0)


        def OR_OP(self):
            return self.getToken(MiniGoParser.OR_OP, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_exprOr

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExprOr" ):
                return visitor.visitExprOr(self)
            else:
                return visitor.visitChildren(self)



    def exprOr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = MiniGoParser.ExprOrContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 114
        self.enterRecursionRule(localctx, 114, self.RULE_exprOr, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 574
            self.exprAnd(0)
            self._ctx.stop = self._input.LT(-1)
            self.state = 581
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,60,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = MiniGoParser.ExprOrContext(self, _parentctx, _parentState)
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_exprOr)
                    self.state = 576
                    if not self.precpred(self._ctx, 2):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                    self.state = 577
                    self.match(MiniGoParser.OR_OP)
                    self.state = 578
                    self.exprAnd(0) 
                self.state = 583
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,60,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class ExprAndContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def exprCmp(self):
            return self.getTypedRuleContext(MiniGoParser.ExprCmpContext,0)


        def exprAnd(self):
            return self.getTypedRuleContext(MiniGoParser.ExprAndContext,0)


        def AND_OP(self):
            return self.getToken(MiniGoParser.AND_OP, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_exprAnd

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExprAnd" ):
                return visitor.visitExprAnd(self)
            else:
                return visitor.visitChildren(self)



    def exprAnd(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = MiniGoParser.ExprAndContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 116
        self.enterRecursionRule(localctx, 116, self.RULE_exprAnd, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 585
            self.exprCmp(0)
            self._ctx.stop = self._input.LT(-1)
            self.state = 592
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,61,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = MiniGoParser.ExprAndContext(self, _parentctx, _parentState)
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_exprAnd)
                    self.state = 587
                    if not self.precpred(self._ctx, 2):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                    self.state = 588
                    self.match(MiniGoParser.AND_OP)
                    self.state = 589
                    self.exprCmp(0) 
                self.state = 594
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,61,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class ExprCmpContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def exprAdd(self):
            return self.getTypedRuleContext(MiniGoParser.ExprAddContext,0)


        def exprCmp(self):
            return self.getTypedRuleContext(MiniGoParser.ExprCmpContext,0)


        def compare_op(self):
            return self.getTypedRuleContext(MiniGoParser.Compare_opContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_exprCmp

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExprCmp" ):
                return visitor.visitExprCmp(self)
            else:
                return visitor.visitChildren(self)



    def exprCmp(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = MiniGoParser.ExprCmpContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 118
        self.enterRecursionRule(localctx, 118, self.RULE_exprCmp, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 596
            self.exprAdd(0)
            self._ctx.stop = self._input.LT(-1)
            self.state = 604
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,62,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = MiniGoParser.ExprCmpContext(self, _parentctx, _parentState)
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_exprCmp)
                    self.state = 598
                    if not self.precpred(self._ctx, 2):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                    self.state = 599
                    self.compare_op()
                    self.state = 600
                    self.exprAdd(0) 
                self.state = 606
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,62,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class ExprAddContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def exprMul(self):
            return self.getTypedRuleContext(MiniGoParser.ExprMulContext,0)


        def exprAdd(self):
            return self.getTypedRuleContext(MiniGoParser.ExprAddContext,0)


        def SUB_OP(self):
            return self.getToken(MiniGoParser.SUB_OP, 0)

        def ADD_OP(self):
            return self.getToken(MiniGoParser.ADD_OP, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_exprAdd

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExprAdd" ):
                return visitor.visitExprAdd(self)
            else:
                return visitor.visitChildren(self)



    def exprAdd(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = MiniGoParser.ExprAddContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 120
        self.enterRecursionRule(localctx, 120, self.RULE_exprAdd, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 608
            self.exprMul(0)
            self._ctx.stop = self._input.LT(-1)
            self.state = 615
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,63,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = MiniGoParser.ExprAddContext(self, _parentctx, _parentState)
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_exprAdd)
                    self.state = 610
                    if not self.precpred(self._ctx, 2):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                    self.state = 611
                    _la = self._input.LA(1)
                    if not(_la==MiniGoParser.ADD_OP or _la==MiniGoParser.SUB_OP):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 612
                    self.exprMul(0) 
                self.state = 617
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,63,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class ExprMulContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def exprUnary(self):
            return self.getTypedRuleContext(MiniGoParser.ExprUnaryContext,0)


        def exprMul(self):
            return self.getTypedRuleContext(MiniGoParser.ExprMulContext,0)


        def MUL_OP(self):
            return self.getToken(MiniGoParser.MUL_OP, 0)

        def DIV_OP(self):
            return self.getToken(MiniGoParser.DIV_OP, 0)

        def MOD_OP(self):
            return self.getToken(MiniGoParser.MOD_OP, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_exprMul

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExprMul" ):
                return visitor.visitExprMul(self)
            else:
                return visitor.visitChildren(self)



    def exprMul(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = MiniGoParser.ExprMulContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 122
        self.enterRecursionRule(localctx, 122, self.RULE_exprMul, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 619
            self.exprUnary()
            self._ctx.stop = self._input.LT(-1)
            self.state = 626
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,64,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = MiniGoParser.ExprMulContext(self, _parentctx, _parentState)
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_exprMul)
                    self.state = 621
                    if not self.precpred(self._ctx, 2):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                    self.state = 622
                    _la = self._input.LA(1)
                    if not((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.MUL_OP) | (1 << MiniGoParser.DIV_OP) | (1 << MiniGoParser.MOD_OP))) != 0)):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 623
                    self.exprUnary() 
                self.state = 628
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,64,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class ExprUnaryContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def exprUnary(self):
            return self.getTypedRuleContext(MiniGoParser.ExprUnaryContext,0)


        def NOT_OP(self):
            return self.getToken(MiniGoParser.NOT_OP, 0)

        def SUB_OP(self):
            return self.getToken(MiniGoParser.SUB_OP, 0)

        def exprPostfix(self):
            return self.getTypedRuleContext(MiniGoParser.ExprPostfixContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_exprUnary

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExprUnary" ):
                return visitor.visitExprUnary(self)
            else:
                return visitor.visitChildren(self)




    def exprUnary(self):

        localctx = MiniGoParser.ExprUnaryContext(self, self._ctx, self.state)
        self.enterRule(localctx, 124, self.RULE_exprUnary)
        self._la = 0 # Token type
        try:
            self.state = 632
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,65,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 629
                _la = self._input.LA(1)
                if not(_la==MiniGoParser.SUB_OP or _la==MiniGoParser.NOT_OP):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 630
                self.exprUnary()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 631
                self.exprPostfix(0)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprPostfixContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def exprPostfixTail(self):
            return self.getTypedRuleContext(MiniGoParser.ExprPostfixTailContext,0)


        def exprPostfix(self):
            return self.getTypedRuleContext(MiniGoParser.ExprPostfixContext,0)


        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def ACCESS_OP(self):
            return self.getToken(MiniGoParser.ACCESS_OP, 0)

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def left_paren(self):
            return self.getTypedRuleContext(MiniGoParser.Left_parenContext,0)


        def right_paren(self):
            return self.getTypedRuleContext(MiniGoParser.Right_parenContext,0)


        def arglist(self):
            return self.getTypedRuleContext(MiniGoParser.ArglistContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_exprPostfix

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExprPostfix" ):
                return visitor.visitExprPostfix(self)
            else:
                return visitor.visitChildren(self)



    def exprPostfix(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = MiniGoParser.ExprPostfixContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 126
        self.enterRecursionRule(localctx, 126, self.RULE_exprPostfix, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 635
            self.exprPostfixTail()
            self._ctx.stop = self._input.LT(-1)
            self.state = 657
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,68,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 655
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,67,self._ctx)
                    if la_ == 1:
                        localctx = MiniGoParser.ExprPostfixContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_exprPostfix)
                        self.state = 637
                        if not self.precpred(self._ctx, 4):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 4)")
                        self.state = 638
                        self.match(MiniGoParser.T__14)
                        self.state = 639
                        self.expr()
                        self.state = 640
                        self.match(MiniGoParser.T__15)
                        pass

                    elif la_ == 2:
                        localctx = MiniGoParser.ExprPostfixContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_exprPostfix)
                        self.state = 642
                        if not self.precpred(self._ctx, 3):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                        self.state = 643
                        self.match(MiniGoParser.ACCESS_OP)
                        self.state = 644
                        self.match(MiniGoParser.ID)
                        pass

                    elif la_ == 3:
                        localctx = MiniGoParser.ExprPostfixContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_exprPostfix)
                        self.state = 645
                        if not self.precpred(self._ctx, 2):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                        self.state = 646
                        self.match(MiniGoParser.ACCESS_OP)
                        self.state = 647
                        self.match(MiniGoParser.ID)
                        self.state = 648
                        self.left_paren()
                        self.state = 651
                        self._errHandler.sync(self)
                        token = self._input.LA(1)
                        if token in [MiniGoParser.T__7, MiniGoParser.T__14, MiniGoParser.NILIT, MiniGoParser.BOOLLIT, MiniGoParser.ID, MiniGoParser.SUB_OP, MiniGoParser.NOT_OP, MiniGoParser.INTLIT, MiniGoParser.FLOATLIT, MiniGoParser.STRINGLIT]:
                            self.state = 649
                            self.arglist()
                            pass
                        elif token in [MiniGoParser.T__8]:
                            pass
                        else:
                            raise NoViableAltException(self)

                        self.state = 653
                        self.right_paren()
                        pass

             
                self.state = 659
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,68,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class ExprPostfixTailContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def literal(self):
            return self.getTypedRuleContext(MiniGoParser.LiteralContext,0)


        def structLiteral(self):
            return self.getTypedRuleContext(MiniGoParser.StructLiteralContext,0)


        def arrayLiteral(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayLiteralContext,0)


        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def left_paren(self):
            return self.getTypedRuleContext(MiniGoParser.Left_parenContext,0)


        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def right_paren(self):
            return self.getTypedRuleContext(MiniGoParser.Right_parenContext,0)


        def arglist(self):
            return self.getTypedRuleContext(MiniGoParser.ArglistContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_exprPostfixTail

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExprPostfixTail" ):
                return visitor.visitExprPostfixTail(self)
            else:
                return visitor.visitChildren(self)




    def exprPostfixTail(self):

        localctx = MiniGoParser.ExprPostfixTailContext(self, self._ctx, self.state)
        self.enterRule(localctx, 128, self.RULE_exprPostfixTail)
        try:
            self.state = 676
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,70,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 660
                self.literal()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 661
                self.structLiteral()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 662
                self.arrayLiteral()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 663
                self.match(MiniGoParser.ID)
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 664
                self.left_paren()
                self.state = 665
                self.expr()
                self.state = 666
                self.right_paren()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 668
                self.match(MiniGoParser.ID)
                self.state = 669
                self.left_paren()
                self.state = 672
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [MiniGoParser.T__7, MiniGoParser.T__14, MiniGoParser.NILIT, MiniGoParser.BOOLLIT, MiniGoParser.ID, MiniGoParser.SUB_OP, MiniGoParser.NOT_OP, MiniGoParser.INTLIT, MiniGoParser.FLOATLIT, MiniGoParser.STRINGLIT]:
                    self.state = 670
                    self.arglist()
                    pass
                elif token in [MiniGoParser.T__8]:
                    pass
                else:
                    raise NoViableAltException(self)

                self.state = 674
                self.right_paren()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Left_parenContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return MiniGoParser.RULE_left_paren

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLeft_paren" ):
                return visitor.visitLeft_paren(self)
            else:
                return visitor.visitChildren(self)




    def left_paren(self):

        localctx = MiniGoParser.Left_parenContext(self, self._ctx, self.state)
        self.enterRule(localctx, 130, self.RULE_left_paren)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 678
            self.match(MiniGoParser.T__7)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Right_parenContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return MiniGoParser.RULE_right_paren

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRight_paren" ):
                return visitor.visitRight_paren(self)
            else:
                return visitor.visitChildren(self)




    def right_paren(self):

        localctx = MiniGoParser.Right_parenContext(self, self._ctx, self.state)
        self.enterRule(localctx, 132, self.RULE_right_paren)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 680
            self.match(MiniGoParser.T__8)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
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
        self.enterRule(localctx, 134, self.RULE_arglist)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 682
            self.expr()
            self.state = 687
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==MiniGoParser.T__3:
                self.state = 683
                self.match(MiniGoParser.T__3)
                self.state = 684
                self.expr()
                self.state = 689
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
        self._predicates[57] = self.exprOr_sempred
        self._predicates[58] = self.exprAnd_sempred
        self._predicates[59] = self.exprCmp_sempred
        self._predicates[60] = self.exprAdd_sempred
        self._predicates[61] = self.exprMul_sempred
        self._predicates[63] = self.exprPostfix_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def exprOr_sempred(self, localctx:ExprOrContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 2)
         

    def exprAnd_sempred(self, localctx:ExprAndContext, predIndex:int):
            if predIndex == 1:
                return self.precpred(self._ctx, 2)
         

    def exprCmp_sempred(self, localctx:ExprCmpContext, predIndex:int):
            if predIndex == 2:
                return self.precpred(self._ctx, 2)
         

    def exprAdd_sempred(self, localctx:ExprAddContext, predIndex:int):
            if predIndex == 3:
                return self.precpred(self._ctx, 2)
         

    def exprMul_sempred(self, localctx:ExprMulContext, predIndex:int):
            if predIndex == 4:
                return self.precpred(self._ctx, 2)
         

    def exprPostfix_sempred(self, localctx:ExprPostfixContext, predIndex:int):
            if predIndex == 5:
                return self.precpred(self._ctx, 4)
         

            if predIndex == 6:
                return self.precpred(self._ctx, 3)
         

            if predIndex == 7:
                return self.precpred(self._ctx, 2)
         




